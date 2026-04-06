![CI](https://github.com/TON-USERNAME/devops-ai-monitor/actions/workflows/ci.yml/badge.svg)

# DevOps AI Monitor

Real-time monitoring system for AI models in production.
Detects performance degradation and sends automated alerts.

## Stack

* **FastAPI** — Model serving API
* **Prometheus** — Metrics collection
* **Grafana** — Real-time dashboard
* **Alertmanager** — Automated alerts
* **Docker Compose** — Container orchestration
* **GitHub Actions** — CI/CD pipeline

## Architecture

Request → FastAPI (/predict)
↓
Prometheus (scrape metrics every 15s)
↓
Grafana (visualize) + Alertmanager (alert)

## Getting started

```bash
git clone https://github.com/ton-username/devops-ai-monitor
cd devops-ai-monitor
docker-compose up --build
```

## Metrics monitored

* Request latency (p50, p95, p99)
* Error rate
* Model prediction confidence
* Requests per second
