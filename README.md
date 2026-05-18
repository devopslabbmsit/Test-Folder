# Test Folder DevOps Lab

This repository is a small DevOps practice project. It includes a minimal Python web app and common DevOps assets for Docker, CI/CD, Kubernetes, Terraform, and Ansible.

## Project Structure

```text
.
├── app/
│   └── main.py
├── tests/
│   └── test_app.py
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── terraform/
│   ├── main.tf
│   ├── outputs.tf
│   └── variables.tf
├── ansible/
│   ├── inventory.ini
│   └── playbook.yml
├── .github/workflows/ci.yml
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── Makefile
└── requirements.txt
```

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app/main.py
```

Open `http://localhost:8000`.

## Test

```bash
pytest
```

## Docker

```bash
docker build -t test-folder-devops .
docker run -p 8000:8000 test-folder-devops
```

Or with Compose:

```bash
docker compose up --build
```

## Kubernetes

```bash
kubectl apply -f k8s/
kubectl get pods
kubectl get svc
```

## Terraform

The `terraform/` folder is intentionally simple so you can extend it for AWS, Azure, GCP, or local providers.

```bash
cd terraform
terraform init
terraform plan
```

## Ansible

```bash
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml
```
