# DevSecOpsLab

A hands-on lab project for learning DevSecOps practices.

## Overview
This repository demonstrates CI/CD pipelines, security scanning, and monitoring integration.

## Getting Started
```bash
python app.py
```

## Monitoring Stack
This project includes a Prometheus + Node Exporter setup for infrastructure monitoring.

```bash
# Deploy on an EC2 instance
chmod +x setup_prometheus.sh
sudo ./setup_prometheus.sh
```

- **Prometheus UI**: `http://<EC2_IP>:9090`
- **Node Exporter**: `http://<EC2_IP>:9100/metrics`
- **Targets Page**: `http://<EC2_IP>:9090/targets`

## Project Structure
```
DevSecOpsLab/
├── app.py                 # Main application with health check
├── README.md              # Project documentation
└── setup_prometheus.sh    # Prometheus & Node Exporter installer
```

## Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "feat: Add my feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request
