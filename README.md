# STREAMLIT DASHBOARD PROJECT

**Student:** Lafortune  
**Project Initials:** LSVO  
**Project:** Streamlit Dashboard Application  
**Operating System:** Ubuntu Linux

## 1. Introduction

This project involves the development and deployment of a data dashboard application using Python and Streamlit.

The project demonstrates important DevOps concepts, including application development, containerization with Docker, image publishing to Docker Hub, source code management with Git and GitHub, and application deployment using Kubernetes.

The main purpose is to understand how a Python application can be packaged, distributed, and deployed in a containerized environment.

## 2. Project Objectives

The objectives of this project are:

- Develop a dashboard application using Streamlit.
- Use Python and Pandas to display data.
- Create a Dockerfile to containerize the application.
- Build and tag a Docker image.
- Push the image to Docker Hub.
- Manage the source code using Git.
- Publish the project on GitHub.
- Configure Kubernetes to deploy two application replicas.
- Expose the application through a Kubernetes Service.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Dashboard interface |
| Pandas | Data manipulation |
| Docker | Containerization |
| Docker Hub | Image repository |
| Git | Version control |
| GitHub | Source code hosting |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| Ubuntu | Operating system |

## 4. Project Structure

```text
streamlit_dashboard/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── build_and_push.sh
├── k8s-dashboard.yaml
├── README.md
└── .gitignore
```

### File descriptions

- `app.py`: Contains the Streamlit dashboard application.
- `requirements.txt`: Contains the Python dependencies.
- `Dockerfile`: Defines the instructions for building the Docker image.
- `.dockerignore`: Excludes unnecessary files from the Docker build context.
- `build_and_push.sh`: Automates Docker image building and publishing.
- `k8s-dashboard.yaml`: Contains the Kubernetes Deployment and Service configurations.
- `README.md`: Documents the project.
- `.gitignore`: Specifies files that should not be tracked by Git.

## 5. Application Development

The application was developed using Python and Streamlit.

Streamlit was used to create an interactive dashboard that displays information about major software projects.

Pandas was used to organize and manipulate the data.

The application provides a sidebar filter that allows users to filter projects according to their main programming language.

The Streamlit application runs on port 8501.

## 6. Docker Configuration

Docker was used to package the application and its dependencies into a container.

The Dockerfile uses Python 3.9 as its base image.

The main Docker instructions include:

- Selecting the Python base image.
- Setting the working directory.
- Copying the requirements file.
- Installing dependencies.
- Copying the application file.
- Exposing port 8501.
- Starting the Streamlit application.

### Building the Docker image

```bash
docker build -t elonglafortune/data-apps:LSVO .
```

### Running the container

```bash
docker run -d -p 8501:8501 elonglafortune/data-apps:LSVO
```

The dashboard can then be accessed through:

```text
http://localhost:8501
```

## 7. Docker Hub Configuration

Docker Hub was used to store and distribute the Docker image.

**Docker Hub username:** `elonglafortune`

**Repository:** `data-apps`

**Image tag:** `LSVO`

Full image name:

```text
elonglafortune/data-apps:LSVO
```

### Authentication

```bash
docker login
```

### Building and pushing the image

```bash
docker build -t elonglafortune/data-apps:LSVO .
docker push elonglafortune/data-apps:LSVO
```

The image can be downloaded using:

```bash
docker pull elonglafortune/data-apps:LSVO
```

## 8. Automated Docker Build and Push

A shell script named `build_and_push.sh` was created to automate the Docker build and push process.

The script contains:

```bash
#!/bin/bash

DOCKER_USER_PATH="elonglafortune/data-apps"
V_TAG="V1"

docker build -t "$DOCKER_USER_PATH:$V_TAG" .

docker push "$DOCKER_USER_PATH:$V_TAG"
```

The script can be executed using:

```bash
chmod +x build_and_push.sh
./build_and_push.sh
```

## 9. Git and GitHub Configuration

Git was used to track changes in the project.

GitHub was used to host the source code remotely.

Git commands used include:

```bash
git init
git add .
git commit -m "Initial commit: Streamlit dashboard project"
git branch -M main
git remote add origin https://github.com/lafortune214-a11y/Streamlit_dashboard.git
git push -u origin main
```

### Creating a Git release tag

```bash
git tag -a v1.0.0 -m "LSVO first release"
git push origin v1.0.0
```

The tag identifies a particular project release.

## 10. Kubernetes Configuration

Kubernetes was used to deploy and manage the application.

Minikube was used to create a local Kubernetes environment.

The Kubernetes configuration file is named `k8s-dashboard.yaml`.

The Deployment maintains two replicas of the dashboard application.

The Service exposes the application using NodePort.

### Kubernetes Deployment

The Deployment configuration includes:

- Application name: `dashboard`
- Deployment name: `dashboard-deployment`
- Number of replicas: 2
- Container port: 8501
- Docker image: `elonglafortune/data-apps:LSVO`

### Kubernetes Service

The Service configuration includes:

- Service name: `dashboard-service`
- Service type: NodePort
- Service port: 80
- Target port: 8501

### Applying the configuration

```bash
kubectl apply -f k8s-dashboard.yaml
```

### Checking the Deployment

```bash
kubectl get deployments
```

### Checking the Pods

```bash
kubectl get pods
```

### Checking the Service

```bash
kubectl get services
```

### Accessing the application

```bash
minikube service dashboard-service
```

## 11. Testing and Verification

The following commands were used to verify the project components.

### Docker verification

```bash
docker images
docker ps -a
```

### Git verification

```bash
git status
git log --oneline
git tag
```

### Kubernetes verification

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get services
```

A successful Kubernetes deployment should show two ready application replicas.

## 12. Problems Encountered and Solutions

During the practical work, different technical problems were encountered.

### Problem 1: Shell script creation errors

While creating the Docker build and push script, shell syntax errors occurred.

**Solution:** The script was recreated with the correct Bash structure and checked before execution.

### Problem 2: Docker image naming

The Docker image needed to use the correct Docker Hub username and repository.

**Solution:** The image was tagged using the appropriate personal Docker Hub namespace.

### Problem 3: Docker Hub permission error

An image push to the teacher's Docker Hub namespace returned an insufficient permission error.

**Solution:** The image was configured under the personal Docker Hub account. Publishing to another account requires the appropriate repository permissions.

### Problem 4: GitHub authentication failure

GitHub rejected the normal account password during Git push.

**Solution:** GitHub CLI authentication or a personal access token must be used instead of an ordinary account password.

### Problem 5: Kubernetes image pulling

The local Minikube environment uses containerd rather than the host Docker daemon for its container runtime.

**Solution:** The image was pulled into Minikube using:

```bash
minikube ssh -- sudo crictl pull docker.io/elonglafortune/data-apps:LSVO
```

### Problem 6: Kubernetes deployment configuration

The Deployment and Service needed to use the correct application ports and image name.

**Solution:** The Kubernetes YAML file was configured with two replicas, container port 8501, and a NodePort Service.

## 13. Clean-up Commands

The following commands can be used to stop and remove a running application container:

```bash
docker stop <container_id>
docker rm <container_id>
```

To remove the local Docker image:

```bash
docker rmi elonglafortune/data-apps:LSVO
```

These commands should only be executed when the resources are no longer required.

## 14. Skills Acquired

This practical project helped develop the following skills:

- Python application development.
- Streamlit dashboard development.
- Docker image building and management.
- Docker Hub image publishing.
- Bash scripting.
- Git version control.
- GitHub repository management.
- Kubernetes Deployment configuration.
- Kubernetes Service configuration.
- Minikube cluster management.
- Linux command-line troubleshooting.

## 15. Conclusion

This project provided practical experience in developing, containerizing, and deploying a Python dashboard application.

It demonstrated how Docker packages applications and their dependencies, how Git and GitHub manage source code, and how Kubernetes deploys and manages multiple application replicas.

The different technical challenges encountered during the practical work also improved problem-solving skills and understanding of DevOps tools.

Overall, the project provided a useful introduction to modern application deployment and container orchestration.
