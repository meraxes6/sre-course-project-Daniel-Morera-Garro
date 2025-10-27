#!/usr/bin/env bash
set -euo pipefail

# Prometheus
kubectl -n monitoring port-forward svc/monitoring-kube-prometheus-prometheus 9090:9090 >/dev/null 2>&1 &
PROM_PID=$!
# Grafana
kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80 >/dev/null 2>&1 &
GRAF_PID=$!
# Alertmanager
kubectl -n monitoring port-forward svc/monitoring-kube-prometheus-alertmanager 9093:9093 >/dev/null 2>&1 &
ALERT_PID=$!

echo "Forwarding: Prometheus :9090 (pid=$PROM_PID), Grafana :3000 (pid=$GRAF_PID), Alertmanager :9093 (pid=$ALERT_PID)"
echo "Grafana login: admin / prom-operator"

