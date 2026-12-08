# Detecting Lymph Node Metastases in PatchCamelyon

CM4126 Computer Vision coursework, Robert Gordon University. Author: Kamil P Szynklewski
Student Number : 2409931

**Research question:** does ImageNet pre-training matter when labelled data is scarce? I train a small baseline CNN and ResNet50 (from random weights and from ImageNet weights) on 1%, 10% and 100% of the PatchCamelyon training set, and DenseNet121 on the full training set. I add stain augmentation and decision thresholds chosen on validation, look at Grad-CAM maps, and compare the results with Matsoukas et al. (CVPR 2022). Everything is in one notebook, `CM4126_PCam_Coursework.ipynb`, saved with all outputs.

## The dataset

PatchCamelyon (Veeling et al., 2018) has 327,680 colour patches of 96 x 96 pixels, cut from scans of lymph node sections in the Camelyon16 challenge. A patch is labelled tumour if its centre 32 x 32 region contains at least one tumour pixel. The official split is 262,144 training, 32,768 validation and 32,768 test patches, and no slide appears in more than one split. The notebook downloads the data from Zenodo (about 8 GB) and checks the six image and label archives against their MD5 checksums before unzipping them.

**Dataset source:** https://zenodo.org/records/2546921 (PatchCamelyon, Zenodo record 2546921). I downloaded it on 8 November 2026.

## What is in the repository

| File or folder                     | What it is                                                                          |
| ---------------------------------- | ----------------------------------------------------------------------------------- |
| `CM4126_PCam_Coursework.ipynb`     | The coursework notebook, saved with all outputs                                     |
| `app.py`                           | Streamlit demo (written by Section 4.8 of the notebook)                             |
| `requirements.txt`                 | Pinned package versions                                                             |
| `outputs/history_*.json`           | Training history of each of the 11 models (loss, accuracy and AUC per epoch)        |
| `outputs/normalisation_stats.json` | Per-channel mean and standard deviation from the training set                       |
| `outputs/all_results.csv`          | Results table for all models, plus the paper's figures                              |
| `outputs/demo_config.json`         | Model and threshold used by the Streamlit demo                                      |
| `outputs/fig*.png`                 | All figures in the notebook                                                         |
| `outputs/training_run_22nov.ipynb` | The notebook run in which the Section 4 models were trained, with every epoch's log |
| `outputs/archive_22nov/`           | Results and figures as first saved on 22 November, kept as a record                 |
| `GENAI_DISCLOSURE.md`              | Record of how generative AI was used across the project                             |

**Not in the repository:** the dataset (downloaded by the notebook), the trained model weights (see below) and the `outputs/background_share_*.npy` cache files (the notebook rebuilds them if they are missing).

## Requirements

Tested on Windows 11 with Python 3.12.10 and an NVIDIA RTX 3070 Ti Laptop GPU (8 GB). `requirements.txt` pins the exact versions used, including the CUDA 12.8 builds of PyTorch 2.11.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`. Without an NVIDIA GPU, remove the `--extra-index-url` line and the `+cu128` suffixes from `requirements.txt` to get the CPU builds; the notebook still runs with the saved checkpoints, but retraining becomes very slow.

## Trained model checkpoints

The 11 trained models (about 700 MB) are too large for normal Git, so they are attached to the GitHub Release:

**https://github.com/KPSProjects/Computer-Vision-CM4126/releases/tag/v1.0** (file `checkpoints.zip`)

Download `checkpoints.zip` into the project folder (the folder that contains this README) and extract it there. The archive already contains the `outputs/checkpoints/` folders, so the 11 `.pt` files end up in `outputs/checkpoints/` without moving anything by hand.

## Running the notebook without retraining

1. Install the requirements and extract the checkpoints as above.
2. Open the notebook in VS Code (or Jupyter) from the project folder and select the `.venv` kernel.
3. Run all cells. Section 2.3 downloads the dataset the first time.

`RETRAIN = False` is the default (Section 3.3). The notebook then only loads the saved models, checks each one against its training history, and stops with an error if a checkpoint is missing. It never starts training on its own. With the checkpoints in place, every model loads and gives the same numbers as the saved notebook.

## Retraining the models on purpose

Set `RETRAIN = True` in Section 3.3 and run all cells. This trains all 11 models from scratch, which took about 2.5 to 3 hours on my RTX 3070 Ti laptop GPU (much longer without a GPU). Seeds are fixed, but retrained models can differ slightly from mine because mixed precision and some GPU operations are not exactly repeatable (Section 2.2).

## Streamlit demo

After the notebook has run (it writes `outputs/demo_config.json`) and with the checkpoints in place:

```
.venv\Scripts\python.exe -m streamlit run app.py
```

It shows a random test patch or an uploaded image, the model's tumour score, the decision at the threshold chosen on the validation set, and a Grad-CAM heatmap. The model is the one with the highest validation AUC (ResNet50 from ImageNet weights). The score has not been checked for calibration. It is a coursework demonstration, not a clinical tool.

## Known limitations

- One training run per experiment, so there are no error bars and small differences may be chance.
- The scratch and pre-trained runs use different learning rates, and the epoch budget changes with data size.
- Patch-level results only, from two hospitals, with slide-level (not confirmed patient-level) separation.
- Section 4 was planned after I had seen the baseline's test results, and the Grad-CAM measurement was revised after an earlier version on the test set. No model, checkpoint or threshold was chosen on test performance.
- Thresholds use Youden's J, which weights both errors equally, and the model scores were not checked for calibration.
- Grad-CAM conclusions apply to the 512 patches and the layers measured.

Section 5 of the notebook discusses these in full.

## Use of generative AI

I used generative AI (Claude, by Anthropic) throughout this coursework as an AI coding agent and writing assistant: for planning and research, writing and debugging the notebook code and the Streamlit app, drafting and editing the notebook's text, checking references, and preparing presentation notes. The experiments ran on my own laptop, and I reviewed and approved the work in stages. `GENAI_DISCLOSURE.md` records how AI was used. My formal declaration is submitted using the RGU GenAI declaration form.

## Main references

- Matsoukas, C. et al. (2022). What Makes Transfer Learning Work for Medical Images: Feature Reuse and Other Factors. _CVPR_.
- Veeling, B.S. et al. (2018). Rotation Equivariant CNNs for Digital Pathology. _MICCAI_. (PatchCamelyon)

The full reference list is at the end of the notebook.
