---
title: "MLOps Course Project: Drone Waste Detection App"
excerpt: "Final project of my MLOps course: students build the full MLOps stack around a drone waste detection model."
collection: portfolio
theme: "Software"
order: 21
kind: "Course project"
image: "portfolio/mlops.svg"
image_alt: "Drone patrol data goes through Airflow into the app database; FastAPI serves models from an MLflow registry to a map app; monitoring and CI/CD around it"
---

![Drone patrol data goes through Airflow into the app database; FastAPI serves models from an MLflow registry to a map app; monitoring and CI/CD around it](/images/portfolio/mlops.svg)

Final project I designed for my MLOps course (MSc, ECE Paris). A waste detection model is already trained and drones patrol the city. Students build everything around it, from the model registry to production monitoring.

**What students build:** a FastAPI service serving eight detection models from an MLflow registry, a Streamlit app with a Folium map of the detections, an Airflow pipeline that syncs the drone patrol data, tests and CI/CD with GitHub Actions, and monitoring with Prometheus, Grafana and Alertmanager. The whole stack starts with one Docker Compose command.

**Stack:** FastAPI, MLflow, Airflow, Streamlit, Folium, Docker Compose, GitHub Actions, Prometheus, Grafana

[Starter repository on GitHub](https://github.com/sinaayyy/project_mlops)
