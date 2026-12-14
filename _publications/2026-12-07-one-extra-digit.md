---
title: "Zero has the most representations: fixed-length expansions with one extra digit in the bases −n+i"
collection: publications
category: maths
permalink: /publication/2026-one-extra-digit
excerpt: 'With one digit too many, points of the plane get several representations. Zero always has the most, for all bases −n+i and more generally every quadratic base x² + tx + N with 2 ≤ t ≤ N. Proved in Lean 4.'
date: 2026-12-07
badge: 'Preprint'
authors: 'Y. Bardes'
links:
  - label: 'Visual explanation'
    url: 'https://sinaayyy.github.io/redundant-gaussian-expansions/'
  - label: 'DOI (Zenodo)'
    url: 'https://doi.org/10.5281/zenodo.25186964'
  - label: 'PDF'
    url: 'https://github.com/sinaayyy/redundant-gaussian-expansions/blob/main/paper/main.pdf'
  - label: 'Code and Lean proof'
    url: 'https://github.com/sinaayyy/redundant-gaussian-expansions'
venue: 'Preprint'
image: 'pubs/one-extra-digit.png'
image_alt: 'Number of representations of length 5 of each Gaussian integer in base −1+i with digits 0, 1, 2; zero is outlined with 5 representations and no cell has more'
---

![Number of representations of length 5 of each Gaussian integer in base −1+i with digits 0, 1, 2; zero is outlined with 5 representations and no cell has more](/images/pubs/one-extra-digit.png)

*Base −1+i, digits 0, 1, 2, length 5. Each cell is a Gaussian integer and the number in it counts its representations of length 5. The outlined cell is 0: it has 5 representations, and no cell has more.*

**Author:** Y. Bardes. Independent work in mathematics.

In base 2 with the digits 0 and 1, every nonnegative integer has one representation. Add the digit 2 and some numbers get several: 4 is `100`, `020` or `012`. The same happens for the Gaussian integers written in the complex bases −n+i with one extra digit, n²+1. The paper answers a simple question: among all digit strings of a fixed length k, which Gaussian integer has the most representations, and how many?

Findings: zero always wins, and the number of its representations equals the number of ordered sums of 1s, 3s and 5s equal to k when n = 1, and of 1s and 3s for every n ≥ 2 (independent of n). The same proof extends to every non-integer root of x² + tx + N with integers 2 ≤ t ≤ N and digits 0, ..., N. Both the Gaussian theorem and the general quadratic theorem are checked in Lean 4 without `sorry`.

[Visual explanation](https://sinaayyy.github.io/redundant-gaussian-expansions/), [preprint (DOI: 10.5281/zenodo.25186964)](https://doi.org/10.5281/zenodo.25186964), [paper (PDF)](https://github.com/sinaayyy/redundant-gaussian-expansions/blob/main/paper/main.pdf), [code and Lean proof](https://github.com/sinaayyy/redundant-gaussian-expansions).
