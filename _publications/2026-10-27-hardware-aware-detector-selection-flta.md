---
title: "Hardware-Aware Detector Selection for Federated UAV Waste Monitoring"
collection: publications
category: conferences
permalink: /publication/2026-flta-hardware-aware-detector-selection
excerpt: 'We profile 17 detectors on a Jetson Orin NX, then adapt the selected ones with federated learning across flight altitudes. Adapting the neck beats head-only tuning.'
date: 2026-10-27
badge: 'IEEE FLTA 2026'
highlight: 'Oral'
authors: 'Y. Bardes, O. El Alaoui El Ismaili, H. Soubra, Z. Noumir, A. Ramdane-Chérif'
links:
  - label: 'Conference'
    url: 'https://flta-conference.org/flta-2026/index.php'
venue: 'IEEE International Conference on Federated Learning Technologies and Applications (FLTA 2026), Paris'
citation: 'Y. Bardes, O. El Alaoui El Ismaili, H. Soubra, Z. Noumir, A. Ramdane-Chérif. &quot;Hardware-Aware Detector Selection for Federated UAV Waste Monitoring.&quot; <i>IEEE FLTA 2026</i>, Paris.'
image: 'pubs/flta.png'
image_alt: 'Embeddability index against detection accuracy for 17 detectors, with one Pareto front per family'
---

![Embeddability index against detection accuracy for 17 detectors, with one Pareto front per family](/images/pubs/flta.png)

*Embeddability index against detection accuracy on the source data, with one Pareto front per detector family.*

**Authors:** Y. Bardes, O. El Alaoui El Ismaili, H. Soubra, Z. Noumir, A. Ramdane-Chérif.

We measure the on-device training cost of 17 detectors on a Jetson Orin NX (time, peak VRAM, power). We then adapt the selected ones with federated learning on seven clients flying at different altitudes, comparing head-only, head-and-neck and LoRA adaptation.

Findings: the ranking before federated learning does not predict the ranking after, and adapting the neck beats head-only tuning. LoRA sends far less data, at some cost in accuracy.

Long paper, oral presentation. [Conference website](https://flta-conference.org/flta-2026/index.php).
