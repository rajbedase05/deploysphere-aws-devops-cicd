# DeploySphere - AWS CI/CD & DevSecOps Project

DeploySphere is an end-to-end CI/CD and DevSecOps project that automates application testing, Docker image building, security scanning, deployment to AWS EC2, and infrastructure monitoring.

## Project Overview

This project demonstrates automated software delivery using Jenkins, Docker, Trivy, AWS EC2, and Amazon CloudWatch.

The main goal is to build a reliable and automated CI/CD pipeline that tests, scans, builds, and deploys a Python Flask application to AWS EC2.


## Architecture

```mermaid
flowchart TD
    %% Source Code
    A["Developer"] --> B["GitHub Repository"]
    B -->|Code Push| C["Jenkins CI/CD Pipeline"]

    %% CI/CD Pipeline
    subgraph CI["Continuous Integration"]
        C --> D["Checkout Source Code"]
        D --> E["Python Build"]
        E --> F["Install Dependencies"]
        F --> G["Pytest - Automated Tests"]
        G --> H["Docker Image Build"]
        H --> I["Trivy Vulnerability Scan"]
    end

    %% Container Registry
    I -->|Push Docker Image| J["Docker Hub"]

    %% Deployment
    subgraph CD["Continuous Deployment"]
        J -->|Pull Image| K["AWS EC2 Instance"]
        K --> L["Candidate Container"]
        L --> M["Candidate Health Check"]
        M -->|Healthy| N["Deploy New Application"]
        M -->|Unhealthy| O["Keep Previous Application Running"]

        N --> P["Production Container"]
        P --> Q["Final Health Check"]

        Q -->|Success| R["Application Running"]
        Q -->|Failure| S["Rollback to Previous Image"]
        S --> T["Restore Previous Application"]
    end

    %% Monitoring
    subgraph MON["Monitoring and Alerting"]
        K -.-> U["Amazon CloudWatch"]
        U --> V["CPU Metrics"]
        U --> W["Memory Metrics"]
        U --> X["Disk Metrics"]

        V --> Y["CloudWatch Alarms"]
        W --> Y
        X --> Y

        Y --> Z["Amazon SNS"]
        Z --> AA["Email Notifications"]
    end

    %% Styling
    classDef source fill:#e1f5fe,stroke:#0288d1,color:#000
    classDef pipeline fill:#fff3e0,stroke:#ef6c00,color:#000
    classDef security fill:#fce4ec,stroke:#c2185b,color:#000
    classDef deploy fill:#e8f5e9,stroke:#2e7d32,color:#000
    classDef monitor fill:#ede7f6,stroke:#673ab7,color:#000

    class A,B source
    class C,D,E,F,G,H pipeline
    class I security
    class J,K,L,M,N,O,P,Q,R,S,T deploy
    class U,V,W,X,Y,Z,AA monitor
```

### Architecture Overview

1. **Source Code:** Developer pushes code to GitHub.
2. **Jenkins:** Automatically checks out the source code and runs the CI/CD pipeline.
3. **Build and Test:** Python dependencies are installed and Pytest runs automated tests.
4. **Docker:** Jenkins builds the application Docker image.
5. **Security:** Trivy scans the image for HIGH and CRITICAL vulnerabilities.
6. **Docker Hub:** Jenkins pushes the image to Docker Hub.
7. **AWS Deployment:** EC2 pulls the new image and deploys the application.
8. **Health Check:** The pipeline checks application health before and after deployment.
9. **Rollback:** If the final deployment health check fails, the previous image is restored.
10. **Monitoring:** CloudWatch collects CPU, memory and disk metrics.
11. **Alerting:** CloudWatch alarms send notifications through Amazon SNS.


## Technologies Used

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Compute | Amazon EC2 |
| CI/CD | Jenkins |
| Containerization | Docker |
| Security Scanning | Trivy |
| Programming | Python |
| Framework | Flask |
| Production Server | Gunicorn |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Container Registry | Docker Hub |
| Monitoring | Amazon CloudWatch |
| Notifications | Amazon SNS |
| Operating System | Ubuntu Linux |

## CI/CD Pipeline

The Jenkins pipeline automates the following stages:

1. **Checkout:** Pulls source code from the GitHub repository.
2. **Build:** Creates a Python virtual environment and installs dependencies.
3. **Test:** Runs automated application tests using Pytest.
4. **Docker Build:** Builds the application Docker image.
5. **Security Scan:** Scans the Docker image using Trivy.
6. **Push Image:** Pushes the Docker image to Docker Hub.
7. **Deploy:** Deploys the new image to AWS EC2.
8. **Health Check:** Verifies that the deployed application is healthy.
9. **Rollback:** Restores the previous image if the final deployment health check fails.

### Security Scan Note

Trivy scans the Docker image for HIGH and CRITICAL vulnerabilities.

Currently, the scan is configured in report-only mode. Vulnerability findings do not block deployment.

## Application Details

- Application: DeploySphere
- Framework: Python Flask
- Production Server: Gunicorn
- Container Port: 5000

### Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Main application page |
| `/health` | Application health check |

Health check example:

```bash
curl http://localhost:5000/health
```

Expected response:

```text
DeploySphere Healthy
```

## AWS Infrastructure and Monitoring

DeploySphere uses AWS EC2 to host Jenkins and the application deployment environment.

### CloudWatch Metrics

- `CPUUtilization`
- `mem_used_percent`
- `disk_used_percent`

### Monitoring Resources

| Resource | Name |
|---|---|
| CloudWatch Namespace | DeploySphere |
| Dashboard | DeploySphere-Monitoring |
| Memory Alarm | DeploySphere-High-Memory-Alarm |
| CPU Alarm | DeploySphere-High-CPU-Alarm |
| Disk Alarm | DeploySphere-High-Disk-Alarm |
| SNS Topic | DeploySphere-Alerts |

CloudWatch monitors system resource utilization and generates alarms when configured thresholds are exceeded.

## Security Practices

- Jenkins credentials are used for Docker Hub authentication.
- Trivy scans Docker images for vulnerabilities.
- IAM role-based access is used for CloudWatch monitoring.
- Application health checks validate deployments.
- Rollback logic helps restore the previous application image when the final health check fails.

## Repository Structure

```text
DeploySphere-AWS-DevSecOps/
|
|-- app/
|   |-- app.py
|
|-- docker/
|   |-- Dockerfile
|
|-- jenkins/
|   |-- Jenkinsfile
|
|-- security/
|
|-- terraform/
|
|-- tests/
|   |-- test_app.py
|
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/rajbedase05/deploysphere-aws-devops-cicd.git
```

### 2. Navigate to the project directory

```bash
cd deploysphere-aws-devops-cicd
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run application tests

```bash
python -m pytest -v
```

### 5. Build Docker image

```bash
docker build -t deploysphere:local -f docker/Dockerfile .
```

### 6. Run Docker container

```bash
docker run -d --name deploysphere-app -p 5000:5000 deploysphere:local
```

### 7. Check application health

```bash
curl http://localhost:5000/health
```

## Project Status

- Jenkins CI/CD pipeline implemented.
- Automated Pytest execution integrated.
- Docker image build and Docker Hub push configured.
- Trivy vulnerability scanning integrated.
- AWS EC2 deployment operational.
- CloudWatch monitoring and alarms configured.
- Application health check verified.
- Rollback logic implemented; rollback testing is pending.

## Author

**Rajwardhan Bedase**

- GitHub: [rajbedase05](https://github.com/rajbedase05)
- LinkedIn: [Rajwardhan Bedase](https://www.linkedin.com/in/rajwardhan-bedase-9204aa28a/)
- Portfolio: [rajwardhan05.netlify.app](https://rajwardhan05.netlify.app)

---

