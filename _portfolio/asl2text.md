---
title: "ASL to Text Video Translation"
excerpt: "Google Kaggle competition, silver medal (top 4%). Sign language video to text."
collection: portfolio
theme: "Challenges"
featured: true
order: 3
kind: "Kaggle silver medal"
medal: true
image: "portfolio/asl2text.svg"
image_alt: "Pipeline: hand landmarks per frame, a Conformer, then CTC decoding of per-frame letters into text"
---

![Pipeline: hand landmarks per frame, a Conformer, then CTC decoding of per-frame letters into text](/images/portfolio/asl2text.svg)

Google Kaggle competition: **silver medal (top 4%)**.

Transcribes American Sign Language videos to text: hand detection with MediaPipe, then a Conformer model (convolution + attention).

**Stack:** TensorFlow, TFLite, OpenCV, MediaPipe, Transformers, Conformers, CNN, CTCLoss, AdamW

[View on GitHub](https://github.com/sinaayyy/ASL2TEXT)
