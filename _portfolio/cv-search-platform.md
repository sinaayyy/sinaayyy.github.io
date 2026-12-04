---
title: "Real-time CV Search Platform"
excerpt: "Search engine over CVs: continuous ingestion, hybrid search in a vector database, in production."
collection: portfolio
theme: "Software"
order: 20
image: "portfolio/cv-search.svg"
image_alt: "Architecture: CVs go from S3 storage through ingestion into Weaviate, and a FastAPI service answers searches"
---

![Architecture: CVs go from S3 storage through ingestion into Weaviate, and a FastAPI service answers searches](/images/portfolio/cv-search.svg)

Search engine over CVs, deployed in production.

**Approach:** a continuous ingestion pipeline parses the CVs (Unstructured) and loads them into Weaviate. A FastAPI service runs a hybrid search, keywords plus embeddings, and returns the matching PDF from S3 storage.

**Stack:** Weaviate, Unstructured, FastAPI, MinIO (S3), Redis, Docker, Kubernetes, Grafana

The code is not public.
