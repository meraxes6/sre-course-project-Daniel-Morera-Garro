# Kubernetes Metrics App (Colima + Prometheus + Grafana + Alertmanager)

This project deploys a **FastAPI** app exposing **Prometheus metrics** at `/metrics`, integrated into Kubernetes with **Prometheus**, **Grafana**, and **Alertmanager** using the `kube-prometheus-stack` Helm chart. This README is fully adapted for **local environment with Colima on macOS**.

## ✨ Features
- FastAPI app with metrics: **request rate**, **errors**, and **latency histogram**.
- Kubernetes manifests: `Deployment`, `Service`, `ServiceMonitor`.
- PrometheusRule alerts: **HighErrorRate** and **HighLatencyP95**.
- Grafana dashboard ready to import.
- Works on Colima (easily portable to k3d/kind/EKS/AKS/GKE).

## 🧰 Requirements
- macOS with **Colima** (`brew install colima`)
- **kubectl** (`brew install kubectl`)
- **Docker** CLI (runtime provided by Colima)
- **Helm v3** (`brew install helm`)

## 🚀 Quickstart (Colima on macOS)

```bash
# 1) Start Colima with Kubernetes
colima start --kubernetes

# 2) Verify kubectl context
echo "Current context:" && kubectl config current-context
# Should be: colima

# 3) Build the image inside Colima's runtime
docker build -t metrics-app:0.1.0 .

# 4) Create namespaces and deploy the app
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/app-deployment.yaml
kubectl apply -f k8s/app-service.yaml

# 5) Install monitoring stack (Prometheus, Grafana, Alertmanager)
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  -f values/prom-stack-values.yaml

# 6) Create ServiceMonitor and PrometheusRule (after chart CRDs are installed)
kubectl apply -f k8s/servicemonitor.yaml
kubectl apply -f k8s/prometheus-rules.yaml

# 7) Port-forward to UIs (in another terminal)
./scripts/port-forward.sh
# Grafana:     http://localhost:3000 (admin / prom-operator)
# Prometheus:  http://localhost:9090
# Alertmanager: http://localhost:9093

# 8) Generate traffic to the app (NodePort on localhost)
watch -n 0.5 "curl -s http://localhost:30080/work > /dev/null"

