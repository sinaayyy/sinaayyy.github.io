---
title: "From Waste Items to Cleanup Units: Harmonizing Instance Granularity with Geometry and Visual Context"
collection: publications
category: conferences
permalink: /publication/2026-mveo-waste-items-to-cleanup-units
excerpt: 'A geometry-first method with visual correction that turns waste-item boxes into cleanup units. Detection mAP@0.5 rises from 0.434 to 0.563 (manual labels: 0.610).'
date: 2026-11-26
badge: 'BMVC 2026 Workshop'
authors: 'Y. Bardes, H. Soubra, Z. Noumir, A. Ramdane-Chérif'
venue: 'British Machine Vision Conference (BMVC 2026), MVEO Workshop, Lancaster'
citation: 'Y. Bardes, H. Soubra, Z. Noumir, A. Ramdane-Chérif. &quot;From Waste Items to Cleanup Units: Harmonizing Instance Granularity with Geometry and Visual Context.&quot; <i>BMVC 2026, MVEO Workshop</i>, Lancaster.'
image: 'pubs/mveo-pipeline.png'
image_alt: 'Harmonization pipeline: raw item boxes, atomic prior, geometric energy test, visual correction, cleanup units'
image_wide: true
---

![Harmonization pipeline: raw item boxes, atomic prior, geometric energy test, visual correction, cleanup units](/images/pubs/mveo-pipeline.png)

*The harmonization pipeline: item boxes are grouped by a geometric energy test, and a visual check settles the unresolved cases.*

**Authors:** Y. Bardes, H. Soubra, Z. Noumir, A. Ramdane-Chérif.

Waste datasets disagree on what one object is: a single bottle, or a whole pile to clean up. We annotate 1,891 images from 15 ground, UAV and CCTV sources, and develop a geometry-first method with visual correction that turns waste-item boxes into cleanup units.

Training on the harmonized labels raises mAP@0.5 from 0.434 to 0.563 (manual labels: 0.610).

![Four waste scenes with item-level boxes in dashed red and cleanup-unit boxes in green](/images/pubs/mveo.jpg)

*The same kind of scene is annotated as single items (dashed red) or as one accumulation (green), depending on the dataset.*
