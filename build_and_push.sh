#!/bin/bash

DOCKER_USER_PATH="elonglafortune/data-apps"
V_TAG="V1"

docker build -t "$DOCKER_USER_PATH:$V_TAG" .

docker push "$DOCKER_USER_PATH:$V_TAG"
