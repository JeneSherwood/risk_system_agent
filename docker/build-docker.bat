@echo off
REM Docker 镜像构建脚本 (Windows)

setlocal enabledelayedexpansion

echo ==========================================
echo 构建银行风控智能体系统 Docker 镜像
echo ==========================================

REM 镜像名称和标签
set IMAGE_NAME=risk-system-agent
set TAG=%1
if "%TAG%"=="" set TAG=latest

echo 镜像名称: %IMAGE_NAME%:%TAG%
echo.

REM 构建镜像
echo 开始构建镜像...
docker build -t %IMAGE_NAME%:%TAG% .

echo.
echo ==========================================
echo 构建完成！
echo ==========================================
echo.
echo 运行镜像:
echo   docker run -d -p 8000:8000 --name risk-system-agent %IMAGE_NAME%:%TAG%
echo.
echo 或使用 Docker Compose:
echo   docker-compose up -d
echo.

