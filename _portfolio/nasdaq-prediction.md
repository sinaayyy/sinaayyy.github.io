---
title: "NASDAQ Closing Price Prediction"
excerpt: "Optiver Kaggle competition, silver medal (top 4%). Time-series model for NASDAQ closing prices."
collection: portfolio
theme: "Challenges"
featured: true
order: 2
kind: "Kaggle silver medal"
medal: true
image: "portfolio/nasdaq.svg"
image_alt: "Pipeline: order book, features, purged cross-validation, one LightGBM per fold, averaging and zero-sum post-processing"
---

![Pipeline: order book, features, purged cross-validation, one LightGBM per fold, averaging and zero-sum post-processing](/images/portfolio/nasdaq.svg)

Optiver Kaggle competition: **silver medal (top 4%)**.

Time-series model predicting NASDAQ closing prices.

**Approach:** team entry with feature engineering, hyperparameter tuning and ensembling on top of a public baseline.

**Stack:** LightGBM, Numba, purged time-series cross-validation

[View on GitHub](https://github.com/sinaayyy/Nasdaq-price-cloture-regression-)
