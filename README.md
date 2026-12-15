$readme = @"
# DeploySphere - AWS CI/CD & DevSecOps Project

DeploySphere is an end-to-end CI/CD and DevSecOps project that automates application testing, Docker image building, security scanning, deployment to AWS EC2, and infrastructure monitoring.

## Project Overview

This project demonstrates automated software delivery using Jenkins, Docker, Trivy, AWS EC2, and CloudWatch.

## Architecture

GitHub -> Jenkins -> Build -> Pytest -> Docker Build -> Trivy Scan -> Docker Hub -> AWS EC2 -> Health Check -> CloudWatch

## Technologies Used

- AWS EC2 and IAM
- Jenkins CI/CD
- Docker
- Trivy Security Scanner
- Python and Flask
- Gunicorn
- Pytest
- Git and GitHub
- Docker Hub
- Amazon CloudWatch and SNS
- Ubuntu Linux

## CI/CD Pipeline

1. Checkout source code from GitHub.
2. Install Python dependencies.
3. Run automated tests using Pytest.
4. Build Docker image.
5. Scan Docker image using Trivy.
6. Push image to Docker Hub.
7. Deploy application to AWS EC2.
8. Verify application health and perform rollback if final health check fails.

Note: The current Trivy scan reports HIGH and CRITICAL vulnerabilities but does not block deployment.

## Application

- Framework: Python Flask
- Production server: Gunicorn
- Port: 5000
- Home endpoint: /
- Health endpoint: /health

## AWS Monitoring

CloudWatch namespace: DeploySphere

Metrics:
- mem_used_percent
- disk_used_percent
- CPUUtilization

Monitoring resources:
- Dashboard: DeploySphere-Monitoring
- Memory alarm: DeploySphere-High-Memory-Alarm
- CPU alarm: DeploySphere-High-CPU-Alarm
- Disk alarm: DeploySphere-High-Disk-Alarm
- SNS topic: DeploySphere-Alerts

## Security

- Jenkins Credentials for Docker Hub authentication.
- Trivy container image vulnerability scanning.
- IAM role-based CloudWatch access.
- Deployment health checks and rollback logic.

## Repository Structure

```text
DeploySphere-AWS-DevSecOps/
|-- app/
|-- docker/
|-- jenkins/
|-- security/
|-- terraform/
|-- tests/
|-- requirements.txt
|-- .gitignore
|-- README.md
## Author

**Rajwardhan Bedase**

- GitHub: https://github.com/rajbedase05
- LinkedIn: https://www.linkedin.com/in/rajwardhan-bedase-9204aa28a/
- Portfolio: https://rajwardhan05.netlify.app

