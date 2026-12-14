---
title: "The fewest and the most maximal matchings in a triangulated polygon"
collection: publications
category: maths
permalink: /publication/2026-pairing-corners
excerpt: 'Cut a polygon into triangles and pair up corners along the lines until no pair fits. The fan always has the fewest ways, the most grows by ×1.626 per corner, and the maximum is pinned down within 4%.'
date: 2026-12-08
badge: 'Preprint'
authors: 'Y. Bardes'
links:
  - label: 'Visual explanation'
    url: 'https://sinaayyy.github.io/maximal-matchings-triangulations/'
  - label: 'PDF'
    url: 'https://github.com/sinaayyy/maximal-matchings-triangulations/blob/main/paper/main.pdf'
  - label: 'Code and checks'
    url: 'https://github.com/sinaayyy/maximal-matchings-triangulations'
venue: 'Preprint'
image: 'pubs/pairing-corners.png'
image_alt: 'Three ways to cut a polygon with 8 corners into triangles: the fan has 22 complete pairings, the zigzag 28 and a best cut 29'
---

![Three ways to cut a polygon with 8 corners into triangles: the fan has 22 complete pairings, the zigzag 28 and a best cut 29](/images/pubs/pairing-corners.png)

*With 8 corners there are 132 cuts. The fan, with all lines from one corner, has the fewest complete pairings (22), the zigzag has 28, and the best cuts have 29.*

**Author:** Y. Bardes. Independent work in mathematics.

Cut a convex polygon into triangles, then pair up corners along the lines, each corner used at most once, until no pair can be added. How many such complete pairings are there? It depends on the cut.

Findings: the fan always has the fewest, and from 6 corners on it is the only cut that does. At the other end, every cut with n corners has at most 3 × 1.626^(n−3) complete pairings, and the zigzag grows at this exact rate ρ ≈ 1.626. For large n, the maximum is pinned down within 4% (between 0.5792 × ρ^n and 0.5999 × ρ^n). Part of the proof is by hand, part is checked by computer in exact arithmetic.

[Visual explanation](https://sinaayyy.github.io/maximal-matchings-triangulations/), [paper (PDF)](https://github.com/sinaayyy/maximal-matchings-triangulations/blob/main/paper/main.pdf), [code and checks](https://github.com/sinaayyy/maximal-matchings-triangulations).
