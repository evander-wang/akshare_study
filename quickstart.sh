#!/bin/bash

# AkShare 快速入门脚本
# 用于快速设置和运行 AkShare 项目

echo "=================================="
echo "AkShare 金融数据获取工具 - 快速入门"
echo "=================================="
echo ""

# 检查 Python 版本
echo "1. 检查 Python 版本..."
python3 --version
echo ""

# 创建虚拟环境
echo "2. 创建虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ 虚拟环境已创建"
else
    echo "✓ 虚拟环境已存在"
fi
echo ""

# 激活虚拟环境
echo "3. 激活虚拟环境..."
source venv/bin/activate
echo "✓ 虚拟环境已激活"
echo ""

# 安装依赖
echo "4. 安装依赖包（使用清华镜像加速）..."
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
echo "✓ 依赖安装完成"
echo ""

# 运行示例
echo "5. 运行简单示例..."
echo ""
python simple_demo.py

echo ""
echo "=================================="
echo "✅ 设置完成！"
echo "=================================="
echo ""
echo "接下来你可以："
echo "1. 运行完整程序: python akshare_demo.py"
echo "2. 保存数据为CSV: python akshare_demo.py --save"
echo "3. 查看简单示例: python simple_demo.py"
echo ""
