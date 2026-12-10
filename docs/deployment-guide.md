# 🚀 Application Deployment Guide

## 1. Overview

This guide explains how to set up the development environment, run the Flask application, build Docker images, publish images to GHCR, and deploy the application to a local KIND Kubernetes cluster.

## 2. Prerequisites

Install the following tools:

| Tool | Purpose |
|---|---|
| Git | Source code management |
| Python 3.13 | Application runtime |
| Docker | Container build and execution |
| kubectl | Kubernetes management |
| KIND | Local Kubernetes cluster |
| GitHub account | Repository and Actions |
| GHCR access | Container image publishing |

This guide uses Ubuntu 22.04 under WSL2 as the reference development environment.

## 3. Clone the Repository

```bash
git clone https://github.com/dhlakshitha-001/GitHub-Actions-CI-CD-pipeline.git

cd GitHub-Actions-CI-CD-pipeline
```

## 4. Configure Python Environment

Create a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install dependencies:

```bash
pip install -r requirements-dev.txt
```

## 5. Validate the Application

Run Ruff:

```bash
ruff check .
```

Run automated tests:

```bash
python -m pytest -v
```

The expected result is three passing endpoint tests.

## 6. Run the Flask API Locally

```bash
flask --app app:create_app run --host 0.0.0.0 --port 5000
```

Test the endpoints from another terminal:

```bash
curl -i http://localhost:5000/

curl -i http://localhost:5000/health

curl -i http://localhost:5000/api/v1/info
```

Expected HTTP status:

```text
HTTP/1.1 200 OK
```

## 7. Build and Run Docker Image

Build:

```bash
docker build -t ci-cd-demo-api:1.0.0 .
```

Run:

```bash
docker run -d \
  --name ci-cd-demo-api \
  -p 5000:5000 \
  ci-cd-demo-api:1.0.0
```

Check container status:

```bash
docker ps
```

Check application health:

```bash
curl http://localhost:5000/health
```

## 8. GitHub Actions and GHCR

The repository includes:

```text
.github/
└── workflows/
    ├── ci.yml
    └── docker-publish.yml
```

### CI workflow

The CI workflow performs:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Ruff validation.
5. Pytest execution.

### Docker publishing workflow

The publishing workflow:

1. Validates the application.
2. Configures Docker Buildx.
3. Authenticates to GHCR.
4. Generates Docker image tags.
5. Builds the Docker image.
6. Pushes the image to GHCR.

The workflow uses `GITHUB_TOKEN` and job-level package permissions.

### GHCR image repository

```text
ghcr.io/dhlakshitha-001/ci-cd-demo-api
```

Example image pull:

```bash
docker pull ghcr.io/dhlakshitha-001/ci-cd-demo-api:sha-ef391d3
```

Use an existing published tag from the GHCR package. The example SHA tag refers to the image published for the corresponding project commit.

## 9. Create the KIND Cluster

The project includes a KIND configuration:

```text
kind-cluster.yaml
```

Create the cluster:

```bash
kind create cluster \
  --config kind-cluster.yaml \
  --name ci-cd-lab
```

Verify:

```bash
kind get clusters

kubectl get nodes -o wide
```

The demonstrated environment uses three nodes:

- One control-plane node.
- Two worker nodes.

## 10. Load the Container Image into KIND

Pull the desired image:

```bash
docker pull ghcr.io/dhlakshitha-001/ci-cd-demo-api:sha-ef391d3
```

Load it into the cluster:

```bash
kind load docker-image \
  ghcr.io/dhlakshitha-001/ci-cd-demo-api:sha-ef391d3 \
  --name ci-cd-lab
```

The image must be loaded into KIND before deploying it with `imagePullPolicy: IfNotPresent`.

## 11. Deploy the Application

Apply the Deployment:

```bash
kubectl apply -f k8s/deployment.yaml
```

Apply the Service:

```bash
kubectl apply -f k8s/service.yaml
```

Check resources:

```bash
kubectl get deployments

kubectl get pods -o wide

kubectl get services
```

Wait for rollout:

```bash
kubectl rollout status deployment/ci-cd-demo-api
```

## 12. Access the Application

The NodePort Service exposes the application on host port `30080`.

Home endpoint:

```bash
curl -i http://localhost:30080/
```

Health endpoint:

```bash
curl -i http://localhost:30080/health
```

Application information:

```bash
curl -i http://localhost:30080/api/v1/info
```

## 13. Troubleshooting

### Check Pod status

```bash
kubectl get pods -o wide
```

### Inspect a Pod

```bash
kubectl describe pod <POD_NAME>
```

### View container logs

```bash
kubectl logs <POD_NAME>
```

### Inspect Deployment

```bash
kubectl describe deployment ci-cd-demo-api
```

### Check Service endpoints

```bash
kubectl get endpointslices \
  -l kubernetes.io/service-name=ci-cd-demo-api-service
```

### Check rollout status

```bash
kubectl rollout status deployment/ci-cd-demo-api
```

## 14. Cleanup

To remove the Kubernetes application resources:

```bash
kubectl delete -f k8s/service.yaml

kubectl delete -f k8s/deployment.yaml
```

To delete the KIND cluster:

```bash
kind delete cluster --name ci-cd-lab
```

To stop and remove the local Docker container:

```bash
docker stop ci-cd-demo-api

docker rm ci-cd-demo-api
```

Only run cleanup commands when you no longer need the corresponding resources.

## 15. Important Notes

- Use an image tag that actually exists in GHCR.
- Ensure the correct KIND cluster context is active before deploying.
- The Kubernetes manifests use `IfNotPresent` image pull policy.
- GHCR package access may require authentication if the package is private.
- The current deployment workflow is initiated manually from the local environment.
- The Kubernetes Deployment manifest defines two initial replicas; the practical scaling exercise increased the live deployment to three replicas.

---

**End of Deployment Guide**