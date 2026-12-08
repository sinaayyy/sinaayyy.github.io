---
title: "Maximal Matchings in Triangulations of Convex Polygons: the Minimum and the Growth Rate"
collection: publications
category: maths
permalink: /publication/2026-pairing-corners
excerpt: 'Cut a polygon into triangles and pair up corners along the lines until no pair fits. The fan always has the fewest ways, and the best shapes gain a factor of about 1.626 per corner, never more.'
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
image_alt: 'Three ways to cut a polygon with 8 corners into triangles: the fan has 22 complete pairings, the zigzag 28 and a best shape 29'
---

![Three ways to cut a polygon with 8 corners into triangles: the fan has 22 complete pairings, the zigzag 28 and a best shape 29](/images/pubs/pairing-corners.png)

*Three ways to cut a polygon with 8 corners. The fan, with all lines from one corner, has the fewest complete pairings.*

**Author:** Y. Bardes. Independent work in mathematics.

Cut a convex polygon into triangles, then pair up corners along the lines, each corner used at most once, until no pair fits anymore. How many such complete pairings are there? It depends on the cut.

Findings: the fan always has the fewest, and from 6 corners on it is the only cut that does. At the other end, every cut has at most 3 × 1.626^(n−3) complete pairings, and the zigzag grows at this same rate, so the best shapes gain a factor of about 1.626 per corner and never more. Part of the proof is by hand, part is checked by computer in exact arithmetic.

[Interactive visual explanation](https://sinaayyy.github.io/maximal-matchings-triangulations/), [paper (PDF)](https://github.com/sinaayyy/maximal-matchings-triangulations/blob/main/paper/main.pdf), [code and checks](https://github.com/sinaayyy/maximal-matchings-triangulations).
