\#!/bin/bash

# Docker Hub username and repository
DOCKER_USER_PATH="elonglafortune/data-apps"

# New image version
V_TAG="V1"

# Build Docker image
docker build -t "$DOCKER_USER_PATH:$V_TAG" .

# Push Docker image to Docker Hub
docker push "$DOCKER_USER_PATH:$V_TAG"
