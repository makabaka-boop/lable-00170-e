# 使用跨平台的 Python 基础镜像（支持 ARM 和 X86）
FROM --platform=$BUILDPLATFORM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制 requirements.txt
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建 instance 和 uploads 目录
RUN mkdir -p instance uploads

# 暴露端口
EXPOSE 5001

# 启动应用
CMD ["python", "app.py"]
