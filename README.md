# Hajihan-PDF 工具箱

一个功能强大的 PDF 处理工具箱，支持水印添加、元数据查询、文档体检及电子签名。

## 🚀 项目概览

本项目采用前后端分离架构，旨在提供高效、安全且易于使用的 PDF 处理方案。

- **前端**: Next.js 15 + Tailwind CSS + Framer Motion
- **后端**: FastAPI + PyMuPDF (fitz)
- **部署**: 适配 Sealos / Docker / Linux 环境

## ✨ 功能特性

- **🔍 文档体检中心 (PDF Info Query)**: 
  - 深度解析 PDF 元数据（页数、大小、版本、加密状态）。
  - 资源统计（图片、字体、链接、注释）。
  - 详细权限检测（打印、修改、复制等）。
  - 内容分析（识别原生 PDF vs 扫描件）。
  - 数字签名检测。
- **✍️ 智能加水印 (Add Watermark)**: 
  - 支持文本水印自定义。
  - 实时预览，支持调整颜色、透明度、角度及缩放。
- **🖊️ 电子签名 (PDF Sign)**: 
  - 支持在文档中添加可视化电子签名。
- **⚙️ 更多工具**: 水印去除、文档加解密等功能持续更新中。

## 🛠️ 快速开始

### 1. 环境准备
确保已安装 Python 3.8+ 和 Node.js 18+。

### 2. 启动项目
根目录下提供了一键启动脚本：
```bash
bash entrypoint.sh
```

或者手动启动：

**后端 (Port 8000):**
```bash
cd tool/watermark/v2/backend
pip install -r requirements.txt
python main.py
```

**前端 (Port 8080):**
```bash
cd tool/watermark/v2/frontend
npm install
npm run dev
```

## 📦 项目结构

```text
.
├── tool/watermark/v2/
│   ├── backend/          # FastAPI 后端代码
│   └── frontend/         # Next.js 前端代码
├── entrypoint.sh         # 一键启动脚本
└── README.md             # 项目说明
```

---
Developed by Hajihan.
