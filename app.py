# Streamlit demo for the PatchCamelyon models. Start with:  streamlit run app.py
# Run streamlit by pasting this into terminal : .venv\Scripts\python.exe -m streamlit run app.py
import json
from pathlib import Path

import h5py
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import torch
from matplotlib.patches import Rectangle
from PIL import Image
from torch import nn
from torchvision.models import densenet121, resnet50

OUTPUT_DIR = Path("outputs")
TEST_X = Path("data/pcam/camelyonpatch_level_2_split_test_x.h5")
TEST_Y = Path("data/pcam/camelyonpatch_level_2_split_test_y.h5")
CONFIG = json.loads((OUTPUT_DIR / "demo_config.json").read_text())
STATS = json.loads((OUTPUT_DIR / "normalisation_stats.json").read_text())
MEAN = torch.tensor(STATS["mean"]).view(1, 3, 1, 1)
STD = torch.tensor(STATS["std"]).view(1, 3, 1, 1)


# The same model definitions as in the notebook (Sections 3.2 and 4.1).
def conv_block(in_channels, out_channels):
    return nn.Sequential(
        nn.Conv2d(in_channels, out_channels, 3, padding=1, bias=False), nn.BatchNorm2d(out_channels), nn.ReLU(inplace=True),
        nn.Conv2d(out_channels, out_channels, 3, padding=1, bias=False), nn.BatchNorm2d(out_channels), nn.ReLU(inplace=True),
        nn.MaxPool2d(2))


class BaselineCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(conv_block(3, 32), conv_block(32, 64), conv_block(64, 128), conv_block(128, 256))
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.dropout = nn.Dropout(0.3)
        self.classifier = nn.Linear(256, 1)

    def forward(self, x):
        return self.classifier(self.dropout(self.pool(self.features(x)).flatten(1))).squeeze(1)


class ImageNetModel(nn.Module):
    def __init__(self, net):
        super().__init__()
        self.net = net
        self.register_buffer("my_mean", MEAN.clone())
        self.register_buffer("my_std", STD.clone())
        self.register_buffer("imagenet_mean", torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1))
        self.register_buffer("imagenet_std", torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1))

    def forward(self, x):
        x = x * self.my_std + self.my_mean
        return self.net((x - self.imagenet_mean) / self.imagenet_std).squeeze(1)


@st.cache_resource
def load_model():
    # returns the model and the layer used for Grad-CAM
    if CONFIG["arch"] == "baseline":
        model = BaselineCNN()
        layer = model.features[3]
    elif CONFIG["arch"] == "resnet50":
        net = resnet50(weights=None)
        net.fc = nn.Linear(net.fc.in_features, 1)
        model = ImageNetModel(net)
        layer = net.layer3
    else:
        net = densenet121(weights=None)
        net.classifier = nn.Linear(net.classifier.in_features, 1)
        model = ImageNetModel(net)
        layer = net.features.denseblock3
    state = torch.load(CONFIG["checkpoint"], map_location="cpu")
    if CONFIG["stain_wrapper"]: # stain layer is off at test time
        state = {k[len("model."):]: v for k, v in state.items() if k.startswith("model.")}
    model.load_state_dict(state)
    return model.eval(), layer


@st.cache_resource
def load_test_set():
    return h5py.File(TEST_X, "r")["x"], h5py.File(TEST_Y, "r")["y"][:].reshape(-1)


def grad_cam(model, layer, x):
    store = {}

    def hook(module, inputs, output):
        store["activation"] = output
        output.register_hook(lambda grad: store.__setitem__("gradient", grad))

    handle = layer.register_forward_hook(hook)
    model.zero_grad()
    logit = model(x)
    logit.sum().backward()
    handle.remove()
    weights = store["gradient"].mean(dim=(2, 3), keepdim=True)
    cam = torch.relu((weights * store["activation"]).sum(dim=1, keepdim=True))
    cam = nn.functional.interpolate(cam, size=(96, 96), mode="bilinear", align_corners=False)[0, 0]
    cam = cam / cam.max().clamp(min=1e-8)
    return torch.sigmoid(logit).item(), cam.detach().numpy()


st.title("Lymph node metastasis detector")
st.caption(f"Model: {CONFIG['label']}. Threshold {CONFIG['threshold']:.3f}, chosen on the validation set. "
           "The score is the model's raw output and has not been checked for calibration. "
           "A coursework demonstration on PatchCamelyon patches, not a clinical tool.")

model, layer = load_model()
test_x, test_y = load_test_set()
source = st.radio("Patch", ["Random test patch", "Upload an image"], horizontal=True)
true_label = None
if source == "Random test patch":
    if st.button("New random patch") or "index" not in st.session_state:
        st.session_state.index = int(np.random.randint(len(test_y)))
    image = test_x[st.session_state.index]
    true_label = int(test_y[st.session_state.index])
else:
    upload = st.file_uploader("PNG or JPG; it is resized to 96 x 96", type=["png", "jpg", "jpeg"])
    if upload is None:
        st.stop()
    image = np.array(Image.open(upload).convert("RGB").resize((96, 96)))

x = torch.from_numpy(image).permute(2, 0, 1).float().unsqueeze(0) / 255.0
probability, cam = grad_cam(model, layer, (x - MEAN) / STD)
prediction = "Tumour" if probability >= CONFIG["threshold"] else "No tumour"

col1, col2 = st.columns(2)
col1.metric("Tumour score", f"{probability:.1%}")
col1.metric("Prediction", prediction)
if true_label is not None:
    col1.write(f"True label: **{'Tumour' if true_label else 'No tumour'}**")

fig, axes = plt.subplots(1, 2, figsize=(6, 3))
axes[0].imshow(image)
axes[0].set_title("Patch", fontsize=9)
axes[1].imshow(image)
axes[1].imshow(cam, cmap="jet", alpha=0.45)
axes[1].set_title("Grad-CAM", fontsize=9)
for ax in axes:
    ax.add_patch(Rectangle((31.5, 31.5), 32, 32, fill=False, edgecolor="white", linestyle="--", linewidth=1))
    ax.axis("off")
col2.pyplot(fig)
