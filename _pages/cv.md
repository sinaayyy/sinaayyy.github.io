---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

**Research interests:** semi-supervised learning (pseudo-labeling, teacher-student), federated learning under heterogeneity, on-device training, computer vision, data curation and benchmarks.

Education
======
* **PhD in Mathematics and Computer Science**, Université Paris-Saclay, LISV Laboratory, 2024-2027 (expected)
  * CIFRE industrial doctorate with Alten Labs
  * Supervisors: Amar Ramdane-Chérif (LISV), Hassan Soubra (LyRIDS, ECE Paris), Zineb Noumir (Alten Labs)

* **Graduate coursework, MVA, ENS Paris-Saclay**
  * Convex optimization for machine learning; foundations of distributed and large-scale optimization; detection theory; large language models

* **Master's degree in Mathematics and Applications**, track Mathematics, Computer Science and Data Science (MIDS), Université Paris Cité, 2021-2023
  * Dual-degree programme (average above 14/20)

* **Master's degree in Fundamental and Applied Computer Science** (Informatique fondamentale et appliquée), Université Paris Cité, 2021-2023
  * Obtained through the same MIDS dual-degree programme

* **Bachelor's degree in Mathematics** (with honours), Université Paris-Est Créteil, 2018-2021

Publications
======
First author on all listed papers.

**Accepted**
* **Y. Bardes**, O. El Alaoui El Ismaili, H. Soubra, Z. Noumir, A. Ramdane-Chérif. *Hardware-Aware Detector Selection for Federated UAV Waste Monitoring.* [IEEE International Conference on Federated Learning Technologies and Applications (FLTA 2026)](https://flta-conference.org/flta-2026/index.php), Paris. Long paper, oral presentation.
* **Y. Bardes**, H. Soubra, Z. Noumir, A. Ramdane-Chérif. *From Waste Items to Cleanup Units: Harmonizing Instance Granularity with Geometry and Visual Context.* British Machine Vision Conference (BMVC 2026), Workshop on Machine Vision for Earth Observation, Environmental Monitoring and Climate Change (MVEO), Lancaster.

**Under review**
* **Y. Bardes** et al. Paper on federated semi-supervised object detection. Title withheld during anonymous review.
* **Y. Bardes**, H. Soubra, Z. Noumir, A. Ramdane-Chérif. *Autonomous UAV Perception with Federated Learning: A Survey on Collaborative Intelligence in Vehicle Environments.* IEEE Transactions on Intelligent Vehicles (T-IV). Earlier version on [TechRxiv](https://www.techrxiv.org/users/925495/articles/1300160-federated-learning-for-uav-perception-task-a-survey).
* **Y. Bardes**, A. Tounsi, H. Soubra, Z. Noumir, A. Ramdane-Chérif. *UAV-DiverseWaste: Harmonized Multisource Data and an Audited Benchmark for Aerial Waste Detection.* Neural Computing and Applications (NCA, Springer).

Research Experience
======
* **PhD Researcher**, LISV, Université Paris-Saclay & Alten Labs, since April 2024
  * Semi-supervised federated learning for object detection on UAVs, applied to real-time waste detection.
  * **Semi-supervised federated detection (main research problem):** the server holds a few labels; clients start from a pretrained model and train on their own unlabeled images, pseudo-labeled by a teacher. A paper on this work is under review. Hundreds of paired, multi-seed training runs on several Grid'5000 GPU sites, with an experiment registry and reproducible evaluation.
  * **Hardware-aware federated detection:** profiled the training cost of 17 detectors on a Jetson Orin NX (time, peak VRAM, power), then adapted the selected ones with federated learning on seven clients at different altitudes (head-only, head-and-neck, LoRA). The ranking before federated learning does not predict the ranking after, and adapting the neck beats head-only tuning.
  * **Aerial waste data:** built UAV-DiverseWaste (30,387 images from 24 third-party datasets and an Unreal Engine 5 simulation) and D²EW, a 2,442-image audited benchmark. Pooling the sources nearly doubled accuracy on an unseen test campaign.
  * **Annotation harmonization:** annotated 1,891 images from 15 ground, UAV and CCTV sources and developed a geometry-first method with visual correction that turns waste-item boxes into cleanup units, raising mAP@0.5 from 0.434 to 0.563 (manual labels: 0.610).

Peer Review
======
* **Journals:** IEEE Transactions on Intelligent Vehicles (T-IV), IEEE Internet of Things Journal (IoT-J), Neural Computing and Applications (NCA, Springer)
* **Conferences:** IEEE FLTA 2026

Teaching
======
* **Lecturer**, ESIEE Paris, since September 2026
  * Big Data: final-year engineering students (ING5)
  * Full-stack data applications: master's level, international track, taught in English
* **Lecturer**, ECE Paris, since September 2025
  * Artificial Intelligence: master's level
  * MLOps: MSc in AI, international track, taught in English
  * Mathematics: preparatory cycle
* **Mathematics Tutor**, Université Paris Cité, 2022-2023
  * Undergraduate mathematics, first to third year

Industry Experience
======
* **Data Core Team Member**, AtlasIA (remote), March 2024 to September 2025
  * Open-source community for Moroccan Arabic (Darija) AI ([huggingface.co/atlasia](https://huggingface.co/atlasia)).
  * Preprocessed Terjman translation data (language identification, filtering), took part in the first LLM fine-tuning trials of Atlas-Chat (Darija LLM later released by MBZUAI Paris and AtlasIA, [paper](https://arxiv.org/abs/2409.17912)), and contributed to the [TerjamaBench](https://huggingface.co/blog/imomayiz/terjama-bench) English-Darija translation benchmark.

* **Deep Learning Engineer**, Lincoln, Boulogne-Billancourt, October 2023 to April 2024
  * **Generative AI:** built a patented multi-modal RAG pipeline (LLM, embedding model, vector database, inference engine), generated synthetic question-answer data, developed a full-stack demonstrator and presented the platform to clients.
  * **Engineering:** OCR and LLM document structuring; Docker, CI/CD and monitoring on Azure DevOps.

Competitions and Projects
======
* **ASL video-to-text translation, Google Kaggle competition. Silver medal (top 4%).** Hand-motion detection with MediaPipe and a Conformer translation model. *TensorFlow, TFLite, OpenCV, CTC loss.*
* **NASDAQ closing-price prediction, Optiver Kaggle competition. Silver medal (top 4%).** Team entry: feature engineering, hyperparameter tuning and ensembling on top of a public baseline. *LightGBM, Optuna, purged time-series cross-validation.*

See the [Portfolio](/portfolio/) page for code.

Skills
======
* **Mathematics:** optimization (convex, distributed), probability and statistics (Bachelor's and Master's in mathematics); teaches undergraduate mathematics
* **Programming:** Python, PySpark, Java, C, C++, R, TypeScript, JavaScript, LaTeX, Bash
* **ML and data:** PyTorch, TensorFlow, Keras, Ultralytics, Hugging Face, Scikit-Learn, FiftyOne, Spark, MLflow, LangChain, LlamaIndex, Ollama
* **Infrastructure:** Grid'5000, Jetson Orin NX, Docker, Kubernetes, Linux, GitHub, Azure
* **AI coding tools:** Codex, Claude Code, Cline
* **Languages:** French (native), English (B2, teaches master's-level courses in English), Spanish (B1), Arabic (A2)
