# ShopMate Kubernetes Project

## Project Overview

ShopMate is a 3-tier full stack application deployed on Kubernetes.

The application allows users to save customer information through a web interface and store it in a MySQL database.

---

## Architecture

User Browser → Frontend (Nginx) → Backend (Flask API) → MySQL Database → Persistent Volume

---

## Technologies Used

* Python Flask
* MySQL
* HTML
* CSS
* JavaScript
* Docker
* Kubernetes
* Minikube
* GitHub

---

## Project Structure

```text
backend/
frontend/
k8s/
screenshots/
README.md
```

---

## Kubernetes Components

### Deployments

* frontend
* backend
* mysql

### Services

* frontend-service
* backend-service
* mysql-service

### Storage

* Persistent Volume Claim (PVC)

---

## Deployment Steps

### Start Minikube

```bash
minikube start --driver=docker
```

### Deploy MySQL

```bash
kubectl apply -f k8s/mysql-secret.yaml
kubectl apply -f k8s/mysql-pvc.yaml
kubectl apply -f k8s/mysql-deployment.yaml
kubectl apply -f k8s/mysql-service.yaml
```

### Deploy Backend

```bash
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
```

### Deploy Frontend

```bash
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
```

---

## Testing

### Health Check

```bash
curl http://localhost:5000/health
```

Expected Output:

```text
OK
```

### Verify Pods

```bash
kubectl get pods
```

### Verify Services

```bash
kubectl get svc
```

---

## Project Flow

1. User enters customer name
2. Frontend sends request to backend
3. Backend inserts record into MySQL
4. MySQL stores customer data
5. Backend retrieves records
6. Frontend displays customer list

---

## Screenshots

### Frontend Working

![Frontend](screenshots/frontend-working.png)

### Customer Added

![Customer](screenshots/customer-added.png)

### Pods Running

![Pods](screenshots/pods-running.png)

### Services Running

![Services](screenshots/services-running.png)

### Database Records

![Database](screenshots/mysql-data.png)

---

## Results

* Successfully deployed a 3-tier application on Kubernetes.
* Implemented Docker containerization.
* Configured MySQL persistent storage using PVC.
* Verified frontend-backend-database communication.
* Successfully stored and retrieved customer records.

---

## Future Enhancements

* ConfigMap
* Secret Management
* Ingress
* Helm
* Horizontal Pod Autoscaler
* AWS EKS Deployment
* CI/CD Integration
L
