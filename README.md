# 🚀 GitHub Actions CI/CD Pipeline

<p align="center">
  <strong>Automated Testing · Docker Containerization · GHCR Publishing · Kubernetes Deployment</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
  <img src="https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="Kubernetes"/>
</p>

<p align="center">
  <a href="https://github.com/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline/actions/workflows/ci.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline/ci.yml?branch=feat/docker-containerization&label=CI%20Pipeline&logo=githubactions" alt="CI Pipeline"/>
  </a>
  <a href="https://github.com/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline/actions/workflows/docker-publish.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline/docker-publish.yml?branch=feat/docker-containerization&label=Docker%20Publishing&logo=docker" alt="Docker Publishing"/>
  </a>
  <img src="https://img.shields.io/badge/Tests-3%20Passed-success?style=flat-square&logo=pytest" alt="Tests"/>
  <img src="https://img.shields.io/badge/Deployment-Kubernetes-326CE5?style=flat-square&logo=kubernetes" alt="Kubernetes"/>
</p>

---

## 🌟 Project Overview

A hands-on **DevOps CI/CD implementation** that demonstrates how to build, test, containerize, publish, and deploy a Python Flask REST API using modern DevOps tools and practices.

The project uses **GitHub Actions** to automate code validation and Docker image publishing to **GitHub Container Registry (GHCR)**. The containerized application is then deployed to a local **Kubernetes cluster powered by KIND**.

It also demonstrates practical Kubernetes operations, including horizontal scaling, self-healing, rolling updates, and rollbacks.

> 🎯 **Project objective:** Understand and implement an end-to-end CI/CD workflow while gaining practical experience with containerization, image registries, Kubernetes deployments, and operational workflows.

## 🏗️ Architecture

<p align="center">
  <img src="https://img.shields.io/badge/Source_Code-GitHub-181717?style=flat-square&logo=github&logoColor=white"/>
  <img src="https://img.shields.io/badge/Automation-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"/>
  <img src="https://img.shields.io/badge/Registry-GHCR-2496ED?style=flat-square&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/Runtime-KIND_Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white"/>
</p>

```mermaid
flowchart TD
    A["👨‍💻 Developer"] --> B["Git Push"]
    B --> C["GitHub Repository"]

    C --> D["GitHub Actions"]
    D --> E["Ruff Code Quality"]
    E --> F["Pytest Automated Tests"]
    F --> G["Docker Build"]
    G --> H["GitHub Container Registry"]

    H --> I["Docker Image Pull"]
    I --> J["KIND Kubernetes Cluster"]

    J --> K["Kubernetes Deployment"]
    K --> L["ReplicaSet"]
    L --> M["Flask API Pods"]
    M --> N["Kubernetes NodePort Service"]
    N --> O["HTTP Client"]

    style A fill:#dbeafe,stroke:#2563eb,color:#172554
    style D fill:#dbeafe,stroke:#2563eb,color:#172554
    style H fill:#cffafe,stroke:#0891b2,color:#164e63
    style J fill:#dbeafe,stroke:#326ce5,color:#172554
    style O fill:#dcfce7,stroke:#16a34a,color:#14532d
```

**Deployment architecture note:** GitHub-hosted Actions runners perform CI validation and publish Docker images to GHCR. The local KIND cluster runs separately on the developer's machine. The published image is pulled and loaded into KIND, and Kubernetes deployment updates are performed from the local development environment.

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.13 |
| Backend Framework | Flask |
| Application Server | Gunicorn |
| Automated Testing | Pytest |
| Code Quality | Ruff |
| Containerization | Docker |
| CI/CD Automation | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Container Orchestration | Kubernetes |
| Local Kubernetes Environment | KIND |
| Kubernetes CLI | kubectl |
| Version Control | Git & GitHub |
| Development Environment | Ubuntu 22.04 on WSL2 |

## ⚙️ CI/CD Pipeline

### 1. Continuous Integration

The CI workflow validates the application when code is pushed to configured branches and when pull requests target `main`.

**Pipeline stages:**

- Checkout source code.
- Set up Python 3.13.
- Install project and development dependencies.
- Run Ruff code-quality checks.
- Execute automated tests using Pytest.

### 2. Docker Image Publishing

The Docker publishing workflow runs after pushes to configured branches.

**Pipeline stages:**

- Validate the application.
- Configure Docker Buildx.
- Authenticate to GHCR using `GITHUB_TOKEN`.
- Generate Docker image metadata and tags.
- Build the Docker image.
- Publish the image to GHCR.

**Published image repository:**

```text
ghcr.io/dhlakshitha-001/ci-cd-demo-api
```

Example commit-based image tag:

```text
ghcr.io/dhlakshitha-001/ci-cd-demo-api:sha-ef391d3
```

## ☸️ Kubernetes Implementation

The application is deployed using Kubernetes Deployment and Service resources.

| Kubernetes Resource | Purpose |
|---|---|
| Deployment | Maintains the desired application replicas |
| ReplicaSet | Ensures the required number of Pods |
| Pods | Run the Flask API containers |
| NodePort Service | Exposes the application on port `30080` |
| Readiness Probe | Checks whether a Pod can receive traffic |
| Liveness Probe | Monitors container health |
| Resource Requests & Limits | Defines CPU and memory requirements |

### Implemented Kubernetes Operations

| Operation | Practical demonstration |
|---|---|
| Deployment | Deploy Flask API to KIND |
| Scaling | Scale application from 2 to 3 replicas |
| Self-Healing | Delete a Pod and observe automatic replacement |
| Rolling Update | Update application from v1.0.0 to v1.1.0 |
| Rollback | Restore the previous v1.0.0 deployment |

## 📸 Project Screenshots

The following screenshots document the implementation and validation stages.

### Phase 02 – Flask REST API

<details>
<summary>📂 View Flask API screenshots</summary>

| Screenshot | Evidence |
|---|---|
| API implementation and endpoint validation | [View screenshots](docs/screenshots/phase-02-flask-api/) |

</details>

### Phase 03 – Docker Containerization

<details>
<summary>🐳 View Docker screenshots</summary>

| Screenshot | Evidence |
|---|---|
| Docker image build and container validation | [View screenshots](docs/screenshots/phase-03-docker/) |

</details>

### Phase 04 – GitHub Actions CI

<details>
<summary>⚙️ View CI workflow screenshots</summary>

| Screenshot | Evidence |
|---|---|
| Workflow execution and test results | [View screenshots](docs/screenshots/phase-04-github-actions/) |

</details>

### Phase 05 – GHCR Publishing

<details>
<summary>📦 View GHCR screenshots</summary>

| Screenshot | Evidence |
|---|---|
| Image publishing and package validation | [View screenshots](docs/screenshots/phase-05-ghcr-publishing/) |

</details>

### Phase 06 – Kubernetes Deployment

<details>
<summary>☸️ View Kubernetes deployment screenshots</summary>

| Screenshot | Evidence |
|---|---|
| Nodes, Pods, Deployment, Service and API validation | [View screenshots](docs/screenshots/phase-06-kubernetes/) |

</details>

### Phase 07 – Kubernetes Operations

<details>
<summary>🚀 View scaling, self-healing, rolling update and rollback screenshots</summary>

| Operation | Evidence |
|---|---|
| Horizontal Scaling | [View screenshots](docs/screenshots/phase-07-kubernetes-operations/01-before-scaling.png) |
| Self-Healing | [View screenshots](docs/screenshots/phase-07-kubernetes-operations/07-self-healing-pod-deletion.png) |
| Rolling Update | [View screenshots](docs/screenshots/phase-07-kubernetes-operations/12-rolling-update-command.png) |
| Rollback | [View screenshots](docs/screenshots/phase-07-kubernetes-operations/18-rollback-command.png) |
| Full evidence collection | [Open Phase 07 folder](docs/screenshots/phase-07-kubernetes-operations/) |

</details>

## 🚀 Getting Started

### Prerequisites

Install the following tools before starting:

- Git
- Python 3.13
- Docker Engine or Docker Desktop with WSL integration
- kubectl
- KIND
- GitHub account

### 1. Clone the repository

```bash
git clone https://github.com/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline.git

cd GitHub-Actions-CI-CD-pipeline
```

### 2. Create a Python virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements-dev.txt
```

### 4. Run code-quality checks and tests

```bash
ruff check .

python -m pytest -v
```

### 5. Run the Flask application

```bash
flask --app app:create_app run --host 0.0.0.0 --port 5000
```

Test the endpoints:

```bash
curl http://localhost:5000/

curl http://localhost:5000/health

curl http://localhost:5000/api/v1/info
```

### 6. Build and run the Docker image

```bash
docker build -t ci-cd-demo-api:1.0.0 .
```

```bash
docker run -d \
  --name ci-cd-demo-api \
  -p 5000:5000 \
  ci-cd-demo-api:1.0.0
```

Test:

```bash
curl http://localhost:5000/health
```

### 7. Create the KIND cluster

```bash
kind create cluster \
  --config kind-cluster.yaml \
  --name ci-cd-lab
```

Check cluster nodes:

```bash
kubectl get nodes
```

### 8. Deploy to Kubernetes

Load the image into the KIND cluster:

```bash
kind load docker-image ci-cd-demo-api:1.0.0 \
  --name ci-cd-lab
```

Apply the Kubernetes manifests:

```bash
kubectl apply -f k8s/deployment.yaml

kubectl apply -f k8s/service.yaml
```

Check the deployment:

```bash
kubectl get deployments

kubectl get pods -o wide

kubectl get services
```

Access the API:

```bash
curl http://localhost:30080/health
```

> For the GHCR deployment used in this project, pull the published image and load that exact image tag into KIND before applying or updating the Deployment.

## 📚 Additional Documentation

Explore the detailed project documentation:

| Document | Description |
|---|---|
| [Architecture](docs/architecture.md) | System architecture, workflow and component interactions |
| [Deployment Guide](docs/deployment-guide.md) | Local setup, Docker, GHCR and Kubernetes deployment |
| [Kubernetes Operations](docs/kubernetes-operations.md) | Scaling, self-healing, rolling updates and rollback |

## 🎓 Key Learning Outcomes

Through this implementation, the project demonstrates practical experience in:

- Building and testing REST APIs using Python Flask.
- Writing automated tests with Pytest.
- Applying code-quality standards using Ruff.
- Containerizing applications using Docker.
- Creating CI workflows with GitHub Actions.
- Publishing versioned container images to GHCR.
- Deploying containerized applications to Kubernetes.
- Managing Pods, Deployments, ReplicaSets and Services.
- Understanding readiness and liveness probes.
- Performing scaling, self-healing, rolling updates and rollbacks.
- Troubleshooting real deployment and CI/CD issues.

## 🔮 Future Improvements

Potential next steps to extend this project:

- Introduce automated deployment through a self-hosted runner or GitOps workflow.
- Add Kubernetes configuration management using Helm.
- Introduce environment-specific deployment configurations.
- Add security scanning for dependencies and container images.
- Integrate monitoring using Prometheus and Grafana.
- Add automated deployment verification and smoke tests.
- Introduce secrets management for production-like environments.

## 👨‍💻 Author

**D H Lakshitha**

BSc (Hons) Information Technology – Computer Systems & Network Engineering

Interested in Cloud Engineering, DevOps, Linux, Networking and Infrastructure Automation.

<p>
  <a href="https://github.com/dhlakshitha-001">
    <img src="https://img.shields.io/badge/GitHub-dhlakshitha--001-181717?style=for-the-badge&logo=github" alt="GitHub Profile"/>
  </a>
</p>

---

<p align="center">
  <strong>⚡ Engineering reliable delivery through automation, containers and Kubernetes.</strong>
</p>

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>