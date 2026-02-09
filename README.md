# Kubernetes-Native ML Model Serving Platform

Production-grade model serving on Kubernetes with canary deployments and autoscaling.

![Kubernetes](https://img.shields.io/badge/Kubernetes-1.28+-blue.svg)
![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)

## 🎯 Overview

Cloud-native ML serving platform using Kubernetes, featuring:

- **Model Serving**: FastAPI with gRPC
- **Canary Deployments**: Progressive rollouts
- **Autoscaling**: HPA based on request latency
- **Monitoring**: Prometheus + Grafana
- **A/B Testing**: Traffic splitting

## 📁 Structure

```
mlops-k8s-model-serving/
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   └── ingress.yaml
├── src/
│   └── serving/
├── helm/
│   └── model-serving/
└── tests/
```

## 🚀 Quick Start

```bash
# Build and push image
docker build -t model-server:v1 .
docker push registry/model-server:v1

# Deploy to Kubernetes
kubectl apply -f k8s/

# Check deployment
kubectl get pods -l app=model-server
```

## ⚙️ Configuration

```yaml
# k8s/deployment.yaml
replicas: 3
resources:
  requests:
    memory: "256Mi"
    cpu: "200m"
  limits:
    memory: "512Mi"
    cpu: "500m"
```

## 📄 License

MIT License

---

**Built with ❤️ by Ram Chandra Chintala**
