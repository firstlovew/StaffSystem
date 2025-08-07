#!/bin/bash

# AWTK 安装脚本
# 适用于 Ubuntu/Debian 系统

echo "开始安装 AWTK..."

# 检查系统
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "检测到 Linux 系统"
else
    echo "警告：此脚本主要针对 Linux 系统"
fi

# 安装系统依赖
echo "安装系统依赖..."
sudo apt update
sudo apt install -y \
    build-essential \
    cmake \
    git \
    python3-dev \
    python3-pip \
    python3-venv \
    libsdl2-dev \
    libsdl2-image-dev \
    libsdl2-ttf-dev \
    libsdl2-mixer-dev \
    libfreetype6-dev \
    libpng-dev \
    libjpeg-dev \
    libgif-dev \
    libwebp-dev

# 克隆 AWTK 仓库
echo "克隆 AWTK 仓库..."
if [ ! -d "awtk" ]; then
    git clone https://github.com/zlgopen/awtk.git
fi

cd awtk

# 编译 AWTK
echo "编译 AWTK..."
if command -v scons &> /dev/null; then
    scons
else
    echo "安装 SCons..."
    pip3 install scons
    scons
fi

# 安装 AWTK
echo "安装 AWTK..."
sudo scons install

# 安装 Python 绑定
echo "安装 Python 绑定..."
cd bindings/python
python3 setup.py install

echo "AWTK 安装完成！"
echo ""
echo "验证安装："
echo "python3 -c 'import awtk; print(\"AWTK 安装成功\")'"
echo ""
echo "运行演示程序："
echo "cd ../../awtk_demo"
echo "python3 main.py"