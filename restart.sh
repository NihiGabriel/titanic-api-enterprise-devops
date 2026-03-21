#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Colors for better readability
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Starting Titanic API DevOps Environment...${NC}"

# 1. Ensure Kind Cluster exists
if ! kind get clusters | grep -q "titanic-api"; then
  echo -e "${YELLOW}⚠️  Kind cluster 'titanic-api' not found. Creating it...${NC}"
  kind create cluster --name titanic-api
else
  echo -e "${GREEN}✅ Kind cluster 'titanic-api' is already running.${NC}"
fi

# 2. Build Docker image
echo -e "${BLUE}🔨 Building optimized Docker image (using cache)...${NC}"
# We add --pull=false so it doesn't crash if Docker Hub is slow
docker build --pull=false -t gabrielnihi/titanic-api:latest -f docker/Dockerfile .

# 3. Load image into Kind
echo -e "${BLUE}📦 Sideloading image into Kind nodes...${NC}"
kind load docker-image gabrielnihi/titanic-api:latest --name titanic-api


# 4. Apply K8s Configurations
echo -e "${BLUE}📡 Applying Kubernetes manifests (Kustomize)...${NC}"
kubectl apply -k k8s/base

# 5. Force Rollout (Ensures new image is used even if tag is 'latest')
echo -e "${BLUE}🔄 Restarting deployment to pick up latest changes...${NC}"
kubectl rollout restart deployment titanic-api

# 6. Wait for pods to be ready
echo -e "${YELLOW}⏳ Waiting for API pods to reach 'Running' state...${NC}"
kubectl rollout status deployment titanic-api --timeout=90s

# 7. Final Status Report
echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}✅ DONE! Titanic API is live in Kubernetes.${NC}"
echo -e "${GREEN}=========================================${NC}"

echo -e "${BLUE}📊 Cluster Status:${NC}"
kubectl get pods
echo ""
kubectl get svc titanic-api

echo -e "${YELLOW}👉 Run the following to access the API:${NC}"
echo -e "${NC}kubectl port-forward svc/titanic-api 8000:80${NC}"
echo -e "${NC}Then visit: http://titanic.local{NC}"
