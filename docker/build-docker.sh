#!/bin/bash

# Docker 镜像构建脚本

set -e

echo "=========================================="
echo "构建银行风控智能体系统 Docker 镜像"
echo "=========================================="

# 镜像名称和标签
IMAGE_NAME="risk-system-agent"
TAG="${1:-latest}"

echo "镜像名称: ${IMAGE_NAME}:${TAG}"
echo ""

# 构建镜像
echo "开始构建镜像..."
docker build -t ${IMAGE_NAME}:${TAG} .

echo ""
echo "=========================================="
echo "构建完成！"
echo "=========================================="
echo ""
echo "运行镜像:"
echo "  docker run -d -p 8000:8000 --name risk-system-agent ${IMAGE_NAME}:${TAG}"
echo ""
echo "或使用 Docker Compose:"
echo "  docker-compose up -d"
echo ""

