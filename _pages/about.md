---
permalink: /
title: "Yanis Bardes"
seo_title: "Yanis Bardes - PhD Researcher in AI, Semi-Supervised & Federated Learning"
description: "Yanis Bardes, PhD researcher in AI at Université Paris-Saclay (LISV) and Alten Labs. Semi-supervised federated learning for object detection on UAVs."
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

I am a PhD candidate in AI at [Université Paris-Saclay](https://www.universite-paris-saclay.fr/) (LISV) and **Alten Labs** (CIFRE). I work on **semi-supervised federated learning for object detection**: training detectors with few labels and data that stays on the devices. The application is waste detection by drone.

My supervisors are Amar Ramdane-Chérif (LISV), Hassan Soubra (LyRIDS, ECE Paris) and Zineb Noumir (Alten Labs). I also took courses in the [MVA Master](https://www.master-mva.com/) at ENS Paris-Saclay.

I teach at [ECE Paris](https://www.ece.fr/) (AI, MLOps, Mathematics) and [ESIEE Paris](https://www.esiee.fr/) (Big Data, Full-Stack Data Applications).

**Research interests:** semi-supervised learning (pseudo-labeling, teacher-student), federated learning under heterogeneity, on-device training, computer vision, data curation and benchmarks.

## Research

Drones collect more images than anyone can annotate, and the images often cannot leave the device.

- **Semi-supervised federated detection.** The server holds a few labels. Clients start from a pretrained model and train on their own unlabeled images, pseudo-labeled by a teacher. A paper on this work is under review.
- **Training on the device.** Which detectors can be trained on a Jetson Orin NX, and which parts to adapt ([IEEE FLTA 2026](/publication/2026-flta-hardware-aware-detector-selection)).
- **Data and labels.** Building aerial waste datasets and harmonizing annotations across sources ([BMVC 2026, MVEO Workshop](/publication/2026-mveo-waste-items-to-cleanup-units)).

## News

- **26 November 2026:** *From Waste Items to Cleanup Units* presented at BMVC 2026 (MVEO Workshop), Lancaster.
- **28 October 2026:** oral presentation of *Hardware-Aware Detector Selection for Federated UAV Waste Monitoring* at IEEE FLTA 2026, Paris.

## Publications

First author on all papers. Details on the [Publications](/publications/) page.

**Accepted**
- *Hardware-Aware Detector Selection for Federated UAV Waste Monitoring.* IEEE FLTA 2026, Paris. Long paper, oral presentation.
- *From Waste Items to Cleanup Units: Harmonizing Instance Granularity with Geometry and Visual Context.* BMVC 2026, MVEO Workshop, Lancaster.

**Under review**
- A paper on federated semi-supervised object detection. Title withheld during anonymous review.
- *Autonomous UAV Perception with Federated Learning: A Survey on Collaborative Intelligence in Vehicle Environments.* IEEE Transactions on Intelligent Vehicles (T-IV). Earlier version on [TechRxiv](https://www.techrxiv.org/users/925495/articles/1300160-federated-learning-for-uav-perception-task-a-survey).
- *UAV-DiverseWaste: Harmonized Multisource Data and an Audited Benchmark for Aerial Waste Detection.* Neural Computing and Applications (NCA).

## Peer Review

- **Journals:** IEEE T-IV, IEEE IoT-J, Neural Computing and Applications (NCA).
- **Conferences:** IEEE FLTA 2026.

## Background

Before my PhD, I was a **Deep Learning Engineer at Lincoln**, where I built a patented multi-modal RAG system. I was also in the **data core team of AtlasIA**, the open-source community for Moroccan Arabic AI: Terjman translation data, first fine-tuning trials of [Atlas-Chat](https://arxiv.org/abs/2409.17912) and the [TerjamaBench](https://huggingface.co/blog/imomayiz/terjama-bench) benchmark. Two Kaggle silver medals (top 4%).

I hold two Master's degrees from Université Paris Cité, obtained through the MIDS dual-degree programme: **Mathematics and Applications** and **Fundamental and Applied Computer Science**. I also hold a **Bachelor's degree in Mathematics** (with honours) from Université Paris-Est Créteil.
