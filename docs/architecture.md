# 🏗️ CI/CD System Architecture

## 1. Introduction

This document describes the architecture of the GitHub Actions CI/CD Pipeline project.

The solution demonstrates an automated application validation and container image publishing workflow, followed by a Kubernetes deployment process using a local KIND cluster.

## 2. High-Level Architecture

```mermaid
flowchart TB
    subgraph DEV["👨‍💻 Development"]
        A["Developer"]
        B["Python Flask Application"]
        C["Pytest + Ruff"]
        A --> B
        B --> C
    end

    subgraph GITHUB["☁️ GitHub Platform"]
        D["GitHub Repository"]
        E["GitHub Actions"]
        F["CI Validation"]
        G["Docker Build"]
        H["GHCR"]
        D --> E
        E --> F
        F --> G
        G --> H
    end

    subgraph LOCAL["💻 Local WSL2 Environment"]
        I["Docker Image Pull"]
        J["KIND Cluster"]
        K["Kubernetes Deployment"]
        L["ReplicaSet"]
        M["Flask API Pods"]
        N["NodePort Service"]
        I --> J
        J --> K
        K --> L
        L --> M
        M --> N
    end

    C --> D
    H --> I

    style GITHUB fill:#eff6ff,stroke:#2563eb,color:#172554
    style LOCAL fill:#ecfeff,stroke:#0891b2,color:#164e63
    style DEV fill:#f0fdf4,stroke:#16a34a,color:#14532d
```

## 3. Architecture Components

### 3.1 Application Layer

**Technology:** Python, Flask and Gunicorn.

The Flask application exposes three REST API endpoints:

| Endpoint | Purpose |
|---|---|
| `/` | Returns the API welcome message |
| `/health` | Returns application health status |
| `/api/v1/info` | Returns application metadata and version |

The application uses a Flask application factory and a Blueprint for route organization.

### 3.2 Testing and Code Quality

**Technologies:** Pytest and Ruff.

- Pytest validates application endpoint behavior.
- Ruff checks code quality and formatting-related lint rules.
- The test suite contains three endpoint tests.

### 3.3 CI/CD Automation

**Technology:** GitHub Actions.

Two workflows are configured:

| Workflow | Responsibility |
|---|---|
| `ci.yml` | Code quality and automated testing |
| `docker-publish.yml` | Application validation, Docker build and GHCR publishing |

The Docker publishing workflow contains two jobs:

1. `test` – validates the application.
2. `publish` – builds and publishes the Docker image after the test job succeeds.

The publishing job uses the minimum required package permission to publish to GHCR.

### 3.4 Container Registry

**Technology:** GitHub Container Registry.

The Docker image is published to:

```text
ghcr.io/dhlakshitha-001/ci-cd-demo-api
```

Image tags include branch-based and commit-SHA-based tags.

Example:

```text
ghcr.io/dhlakshitha-001/ci-cd-demo-api:sha-ef391d3
```

### 3.5 Kubernetes Layer

**Technology:** Kubernetes and KIND.

The local KIND cluster contains:

- 1 control-plane node
- 2 worker nodes

The application is managed through:

- Deployment
- ReplicaSet
- Pods
- NodePort Service
- Readiness probe
- Liveness probe

The deployment was practically validated with three replicas.

## 4. CI Workflow

```mermaid
flowchart TD
    A["Git Push / Pull Request"] --> B["Checkout"]
    B --> C["Set up Python"]
    C --> D["Install Dependencies"]
    D --> E["Ruff Check"]
    E --> F["Pytest"]
    F --> G["CI Validation Complete"]

    style G fill:#dcfce7,stroke:#16a34a,color:#14532d
```

## 5. Docker Publishing Workflow

```mermaid
flowchart TD
    A["Push to configured branch"] --> B["Test Application"]
    B --> C{"Tests Passed?"}
    C -->|No| D["Stop Publishing"]
    C -->|Yes| E["Configure Docker Buildx"]
    E --> F["Authenticate to GHCR"]
    F --> G["Generate Image Tags"]
    G --> H["Build Docker Image"]
    H --> I["Push Image to GHCR"]

    style D fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    style I fill:#dcfce7,stroke:#16a34a,color:#14532d
```

## 6. Application Deployment Flow

```mermaid
flowchart TD
    A["Published GHCR Image"] --> B["Pull Image"]
    B --> C["Load Image into KIND"]
    C --> D["Update Kubernetes Deployment"]
    D --> E["Create New ReplicaSet"]
    E --> F["Start New Pods"]
    F --> G["Readiness Probe"]
    G --> H["Pods Become Ready"]
    H --> I["Service Routes Traffic"]

    style I fill:#dcfce7,stroke:#16a34a,color:#14532d
```

## 7. Network Architecture

| Component | Port |
|---|---:|
| Flask application container | 5000 |
| Kubernetes Service | 80 |
| Kubernetes NodePort | 30080 |
| Local host access | 30080 |

The KIND configuration maps host port `30080` to the control-plane container port `30080`.

The Kubernetes Service selects application Pods using the label:

```yaml
app: ci-cd-demo-api
```

## 8. Deployment Strategy

The Kubernetes Deployment uses the `RollingUpdate` strategy.

Configured settings:

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 25%
    maxUnavailable: 25%
```

This allows Kubernetes to progressively replace old Pods with new Pods during an application update.

## 9. Deployment Boundary

This project separates cloud-hosted CI/CD execution from local Kubernetes deployment:

- GitHub-hosted runners perform testing and image publishing.
- GHCR stores the published container image.
- The local WSL2 environment pulls the image and loads it into KIND.
- Kubernetes updates are initiated from the local environment.

The current implementation does not configure a GitHub-hosted runner to directly access the local KIND cluster.

## 10. Summary

The architecture demonstrates a practical CI/CD implementation using GitHub Actions, Docker, GHCR and Kubernetes.

It provides a foundation for future improvements such as GitOps, Helm-based deployments, container security scanning and monitoring.