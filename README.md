# SRE Resilient Monitoring Stack

A lightweight, containerized microservice built with **Python (Flask)** and **Redis**, designed with SRE best practices in mind.

## Key Features & SRE Principles Applied

* **Resource Management:** Implemented strict CPU and memory limits in `docker-compose` to prevent "noisy neighbor" issues and ensure system stability.
* **Multi-Stage Docker Builds:** Optimized the Docker image by separating the build environment from the runtime environment, resulting in a significantly smaller and more secure image.
* **Observability & Health Monitoring:** Integrated a dedicated `/health` endpoint and automated Docker healthchecks to facilitate self-healing and service reliability.
* **Persistent Logging:** Uses Redis for fast, in-memory storage of historical system metrics.

## Tech Stack
* **Language:** Python 3.9
* **Infrastructure:** Docker, Docker Compose
* **Database:** Redis (Alpine-based)
* **Monitoring:** psutil

## How to Run
1. Ensure you have Docker and Docker Compose installed.
2. Clone the repository.
3. Run the stack:
   ```bash
   docker-compose up --build