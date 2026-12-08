# Generative AI Use and Prompt Log

CM4126 Computer Vision coursework – PatchCamelyon  
Author: Kamil

This document records how I used generative AI throughout this coursework. It was compiled on 8 December 2026 with assistance from Claude, using the project conversation history and files within the project folder. I reviewed the document before submission.

## 1. AI tools used

**Claude (Anthropic)** – https://claude.ai/

I used Claude throughout my CM4126 Computer Vision coursework to assist with research, Python development, troubleshooting, technical understanding and academic writing.

## 2. Use of generative AI

AI assistance included:

- Discussing the coursework requirements and planning the project.
- Searching for relevant literature and exploring suitable research papers and datasets.
- Generating ideas and potential research topics, including the choice of paper and research question.
- Creating a structured outline for the notebook and a project plan.
- Assisting with the generation and review of Python code for data processing, model implementation, training, evaluation and visualisation, including Grad-CAM and the Streamlit demonstration.
- Troubleshooting and debugging errors encountered during development.
- Explaining technical concepts and the behaviour of the code.
- Assisting with drafting, reviewing and improving written explanations.
- Proofreading and improving grammar, wording, phrasing, sentence structure, readability and technical terminology.
- Reviewing and refining my initial literature review, including maintaining the required 500-word limit.
- Checking references and identifying inconsistencies between written content and experimental results.
- Technical verification, including re-running the notebook and checking that saved models and results matched the experimental records.
- Reviewing the completed coursework against the assessment requirements.

Throughout the coursework, Claude was used as a development and research assistance tool, supporting Python implementation, troubleshooting, technical understanding and the refinement of written content. I was responsible for the research direction, experimental design, implementation decisions and reviewing the generated content.

Model training and evaluation were performed locally on my laptop using its GPU. The reported experimental results were obtained from actual training and evaluation runs. Existing model checkpoints and training histories were retained during subsequent coursework reviews.

## 3. Prompt log

The following section provides a representative selection of prompts used throughout the development of this coursework, rather than a complete record of every interaction.

Original prompts are reproduced directly from the conversation, including any typographical errors, with "..." indicating the continuation of a longer message. Summary entries describe interactions where the exact wording has not been reproduced. Where the original interaction date was unavailable, this has been indicated accordingly.

### 3.1 Coursework planning

**Date:** Not recorded (on or before 5 October 2026)

**Original prompt:**  
"Have a look at this word document and tell me if you understand what we are aiming for here."

**Use of generated content:**  
Claude was used to interpret the coursework brief and marking criteria, supporting the initial project planning and organisation of the notebook.

### 3.2 Research and ideas

**Date:** Not recorded (on or before 5 October 2026)

**Original prompt:**  
"Which one of these is the best one to research CVPR, ICML, ICLR, ICCV, MICCAI (focused on medical images)."

**Use of generated content:**  
Claude assisted in comparing academic venues and identifying relevant research papers and datasets. I selected Matsoukas et al. (CVPR 2022), with PatchCamelyon subsequently selected as the project dataset.

### 3.3 Literature review

**Date:** Not recorded

**Prompt summary:**  
Review my existing literature review of the Matsoukas et al. paper and assist with rewriting, restructuring and improving it within the 500-word limit.

**Use of generated content:**  
I supplied Claude with my own initial literature review before requesting assistance. Claude provided feedback and suggested revised wording to improve clarity, structure, critical analysis and academic readability. I reviewed the resulting content, which underwent further revisions throughout the coursework.

### 3.4 Data exploration

**Date:** Not recorded

**Prompt summary:**  
Explore the PatchCamelyon dataset and implement appropriate dataset validation and exploratory analysis.

**Use of generated content:**  
Claude assisted with developing the exploratory analysis code and accompanying explanations, including checksum verification, class distribution, slide separation, image quality and colour analysis. All reported figures and numerical results were obtained by executing the notebook locally on my laptop.

### 3.5 Python development

**Date:** Not recorded

**Prompt summary:**  
Assist with developing and reviewing the notebook implementation, including the baseline CNN, training pipeline, transfer learning, stain augmentation and threshold optimisation.

**Use of generated content:**  
Claude provided development assistance through code suggestions, code generation, debugging and technical explanations. The implementation was reviewed and executed locally in VS Code, where all model training and experimental evaluation took place.

### 3.6 Model training

**Date:** 22 November 2026

**Original prompt (as recorded in the session notes):**  
"I do not want any retraining"

**Use of generated content:**  
Existing trained model checkpoints were retained to preserve experimental results and avoid unnecessary retraining. The final notebook was configured to load these checkpoints.

### 3.7 Grad-CAM

**Date:** Not recorded

**Prompt summary:**  
Implement Grad-CAM visualisations and investigate which image regions influence model predictions.

**Use of generated content:**  
Claude assisted with implementing Grad-CAM and subsequently refining its evaluation methodology. The resulting visualisations and analysis are presented in Section 4.7.

### 3.8 Streamlit demonstration

**Date:** Not recorded

**Prompt summary:**  
Develop a Streamlit demonstration using the best-performing model.

**Use of generated content:**  
Claude generated the initial `app.py` implementation. I installed the required dependencies and executed the demonstration locally.

### 3.9 Presentation preparation

**Date:** 23 November 2026

**Prompt summary:**  
Assist with preparing presentation content and accompanying speaker notes.

**Use of generated content:**  
Claude assisted with preparing and organising the presentation material and speaker notes. I delivered the presentation on 23 November 2026.

### 3.10 Final coursework review

**Date:** 7 December 2026

**Original prompt:**  
"Act as a senior computer vision engineer and MSc academic reviewer. Conduct a thorough review of my entire CM4126 PatchCamelyon coursework project."

**Use of generated content:**  
Claude conducted a review of the coursework, identifying technical inaccuracies, wording issues and potential referencing problems. I reviewed the identified issues and the corrections that followed.

### 3.11 Technical explanation

**Date:** 7 December 2026

**Original prompt:**  
"I had to rerun the entire notebook - will it retrain everthing?"

**Use of generated content:**  
Claude explained the notebook's checkpoint-loading behaviour and verified that the existing trained model checkpoints remained unchanged.

### 3.12 Reference verification

**Date:** 7 December 2026

**Original prompt:**  
"Independently verify the remaining references that were previously checked from general knowledge only."

**Use of generated content:**  
Claude was used to cross-check references against their original sources and identify instances where citations did not adequately support the associated claims. Corrections were subsequently made.

### 3.13 Technical verification

**Date:** 7 December 2026

**Original prompt:**  
"Run the entire notebook from a fresh kernel, provided the existing checkpoints are available."

**Use of generated content:**  
Claude assisted with verifying notebook reproducibility through a complete execution from a fresh kernel. All 11 trained models were successfully loaded without retraining, and the previously obtained experimental results remained unchanged.

### 3.14 Literature review length and wording

**Date:** 7 December 2026

**Original prompt:**  
"Conduct a final targeted revision of Section 2.1, the separately graded 500-word literature review." ...

**Use of generated content:**  
Following earlier revisions of my original literature review, Claude assisted with a final review of its wording, factual accuracy, critical discussion and compliance with the word limit. I reviewed the proposed changes and provided additional wording amendments before approving the final version ("I approve the revised literature review, subject to the following minor changes:"). The final literature review contains 455 words.

### 3.15 GitHub preparation

**Date:** 8 December 2026

**Original prompt:**  
"I authorise you to prepare the project for submission, create the GitHub repository, commit and push the required files, and publish the model checkpoints as a GitHub Release."

**Use of generated content:**  
Claude assisted with preparing the repository documentation, `.gitignore`, generative AI usage declaration and publishing script. The publishing process was prepared for execution using my own GitHub account.

## 4. Academic writing assistance

Claude was used to support academic writing throughout the coursework, including reviewing existing written material, suggesting improvements, generating written explanations and assisting with restructuring and refining content.

My initial literature review was supplied to Claude for feedback and subsequent revision. Particular attention was given to:

- British English and grammatical accuracy.
- Clear and straightforward explanations.
- Removing unnecessary repetition.
- Improving wording, phrasing and sentence structure.
- Maintaining consistent technical terminology.
- Improving the structure and critical discussion of the literature review.
- Keeping conclusions supported by experimental evidence.
- Maintaining the literature review within the required word count.

Written content and suggested changes were reviewed throughout the coursework.

## 5. Final coursework checks

Before preparing the coursework for submission, AI assistance was used to check:

- Whether the notebook could run from a fresh kernel.
- Whether all saved models loaded correctly.
- Consistency between reported results and saved experimental records.
- Technical accuracy of the written explanations.
- Reference accuracy and relevance.
- Streamlit functionality.
- Compliance with the coursework requirements.

No additional model training was performed during the final review. The original checkpoints, training histories and experimental results were preserved.

## 6. Additional information

This document summarises the main uses of generative AI throughout the coursework. It does not include every individual prompt, follow-up question or troubleshooting request.

The original conversation on Claude contains a more comprehensive record of the AI assistance received, provided it remains accessible.