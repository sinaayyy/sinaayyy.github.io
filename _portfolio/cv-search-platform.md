---
title: "Real-time CV Search Platform"
excerpt: "Search engine over CVs: continuous ingestion, hybrid search in a vector database, in production."
collection: portfolio
theme: "Software"
order: 20
image: "portfolio/cv-search.svg"
image_alt: "New CVs are chunked, embedded and indexed in Weaviate; a search runs a hybrid query and returns the best matching CV"
---

![New CVs are chunked, embedded and indexed in Weaviate; a search runs a hybrid query and returns the best matching CV](/images/portfolio/cv-search.svg)

Search engine over CVs, deployed in production.

**Approach:** a continuous ingestion pipeline parses the CVs (Unstructured) and loads them into Weaviate. A FastAPI service runs a hybrid search, keywords plus embeddings, and returns the matching PDF from S3 storage.

**Stack:** Weaviate, Unstructured, FastAPI, MinIO (S3), Redis, Docker, Kubernetes, Grafana

The code is not public.
