"""银行风控智能体系统安装配置"""
from setuptools import setup, find_packages

setup(
    name="risk-system-agent",
    version="1.0.0",
    description="银行风控智能体系统",
    author="Risk System Team",
    packages=find_packages(),
    install_requires=[
        "fastapi>=0.104.1",
        "uvicorn>=0.24.0",
        "pydantic>=2.5.0",
        "pandas>=2.1.3",
        "numpy>=1.26.2",
        "redis>=5.0.1",
        "sqlalchemy>=2.0.23",
        "loguru>=0.7.2",
    ],
    python_requires=">=3.9",
)

