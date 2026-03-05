#!/bin/bash

# AkShare 快速入门脚本
# 使用 conda base 环境

echo "=================================="
echo "AkShare 金融数据获取工具 - 快速入门"
echo "=================================="
echo ""

# 检查 conda
echo "1. 检查 conda 环境..."
if ! command -v conda &> /dev/null; then
    echo "❌ 未找到 conda，请先安装 Anaconda 或 Miniconda"
    exit 1
fi
echo "✓ conda 已安装"
echo ""

# 激活 base 环境
echo "2. 激活 conda base 环境..."
eval "$(conda shell.bash hook)"
conda activate base
echo "✓ base 环境已激活"
echo ""

# 检查 Python 版本
echo "3. 检查 Python 版本..."
python --version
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
echo "1. 启动 JupyterLab: jupyter lab"
echo "2. 运行完整程序: python akshare_demo.py"
echo "3. 保存数据为CSV: python akshare_demo.py --save"
echo ""
