# PDF 水印大师 Pro - 部署指南

本项目是一个基于 Streamlit 和 PyMuPDF 的轻量化 PDF 水印处理工具。支持中文字体、任意角度旋转、九宫格/满屏布局以及实时预览。

## 📂 目录结构
- `app.py`: Streamlit Web 应用主程序。
- `requirements.txt`: 项目依赖列表。
- `README.md`: 部署与使用说明。

## 🚀 部署方式

### 方式一：Streamlit Cloud (推荐，最简单)
1. 将 `tools/watermark/deploy/` 文件夹下的内容上传到 GitHub 仓库。
2. 登录 [Streamlit Cloud](https://share.streamlit.io/)。
3. 连接您的 GitHub 仓库并选择 `app.py` 进行部署。

### 方式二：云服务器 (Ubuntu/CentOS)
1. 安装 Python 3.9+。
2. 克隆代码到服务器。
3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
4. 运行应用：
   ```bash
   streamlit run app.py --server.port 80 --server.address 0.0.0.0
   ```

### 方式三：Docker 部署
您可以编写一个简单的 `Dockerfile`：
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## ✨ 功能特性
- **纯本地处理**：文件在用户浏览器内存中处理，不上传到服务器，极高安全性。
- **中文字体支持**：内置 `china-ss` 字体，完美显示中文水印。
- **任意旋转**：支持 -180° 到 180° 旋转。
- **多种布局**：单点、九宫格、满屏铺满。
- **高清导出**：预览图虽经压缩，但导出的 PDF 保持原始矢量清晰度。

## 🛠️ 依赖库
- `streamlit`: Web 框架。
- `pymupdf`: PDF 核心处理引擎。
- `pillow`: 预览图处理。
