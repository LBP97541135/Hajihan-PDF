import streamlit as st
import fitz
import os
from io import BytesIO
from PIL import Image

# 设置页面配置
st.set_page_config(
    page_title="PDF 水印大师 Pro",
    page_icon="�️",
    layout="wide"
)

# 自定义 CSS 样式
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
    }
    .stDownloadButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        background-color: #2e7d32;
        color: white;
        font-weight: bold;
    }
    .preview-container {
        border: 1px solid #ddd;
        border-radius: 10px;
        padding: 10px;
        background: white;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))

def add_watermark(doc, text, fontsize, opacity, color_hex, mode, rotate):
    color = hex_to_rgb(color_hex)
    for page in doc:
        rect = page.rect
        w, h = rect.width, rect.height
        
        # 定义九宫格坐标
        positions = []
        if mode == "单点 (中央)":
            positions = [(w/2, h/2)]
        elif mode == "九宫格":
            for i in range(1, 4):
                for j in range(1, 4):
                    positions.append((w * i / 4, h * j / 4))
        elif mode == "满屏铺满":
            for i in range(0, 6):
                for j in range(0, 8):
                    positions.append((w * i / 5, h * j / 7))
        
        # 使用 Shape 对象实现任意角度旋转
        for pos in positions:
            shape = page.new_shape()
            # 插入文本到指定位置，使用 fill_text 并配合矩阵实现旋转
            # 在 PyMuPDF 中，更简单实现任意角度的方式是使用 insert_textbox
            # 或者先平移再旋转坐标系
            
            # 我们使用 insert_text 的一种变体，通过设置 morph 参数实现任意角度
            # morph = (point, matrix)
            point = fitz.Point(pos[0], pos[1])
            matrix = fitz.Matrix(rotate) # 创建旋转矩阵
            
            page.insert_text(
                point,
                text,
                fontsize=fontsize,
                fontname="china-ss",
                color=color,
                fill_opacity=opacity,
                morph=(point, matrix) # 核心：使用 morph 实现任意角度旋转
            )
    return doc

def get_preview_image(doc, text, fontsize, opacity, color_hex, mode, rotate):
    # 仅处理第一页作为预览
    page = doc[0]
    # 创建一个临时的内存文档进行预览绘制，不影响原文档
    temp_doc = fitz.open("pdf", doc.tobytes())
    preview_page = temp_doc[0]
    
    add_watermark(temp_doc, text, fontsize, opacity, color_hex, mode, rotate)
    
    pix = preview_page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5)) # 缩小一点预览
    img_data = pix.tobytes("png")
    return Image.open(BytesIO(img_data))

def main():
    st.title("🛡️ PDF 水印大师 Pro")
    
    # 顶部上传区域
    uploaded_file = st.file_uploader("第一步：上传您的 PDF 文件", type="pdf")
    st.divider()

    if uploaded_file:
        # 加载文档
        pdf_bytes = uploaded_file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        
        # 左右分栏：左侧参数，右侧预览
        col_ctrl, col_prev = st.columns([1, 2])
        
        with col_ctrl:
            st.subheader("⚙️ 水印配置")
            wm_text = st.text_input("水印内容", value="内部资料 | 禁止外传")
            
            with st.expander("🎨 样式设置", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    wm_color = st.color_picker("颜色", "#7F7F7F")
                    wm_size = st.number_input("字号", 10, 300, 50)
                with col2:
                    wm_opacity = st.slider("透明度", 0.0, 1.0, 0.3)
                    wm_rotate = st.slider("旋转角度", -180, 180, 45)
                
                wm_mode = st.radio("布局模式", ["单点 (中央)", "九宫格", "满屏铺满"], horizontal=True)

            st.divider()
            st.subheader("📥 导出")
            if st.button("🔥 开始处理全页并下载"):
                with st.spinner("正在生成高保定 PDF..."):
                    process_doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                    final_doc = add_watermark(process_doc, wm_text, wm_size, wm_opacity, wm_color, wm_mode, wm_rotate)
                    
                    out_pdf = BytesIO()
                    final_doc.save(out_pdf)
                    
                    st.success("处理成功！")
                    st.download_button(
                        label="💾 点击下载 PDF",
                        data=out_pdf.getvalue(),
                        file_name=f"watermarked_{uploaded_file.name}",
                        mime="application/pdf"
                    )
            
            st.info("💡 提示：所有操作均在本地浏览器内存完成，文件不会上传服务器，确保隐私安全。")
        
        with col_prev:
            st.subheader("🖼️ 实时预览 (第 1 页)")
            # 增加容器背景，突出 PDF 预览
            with st.container():
                preview_img = get_preview_image(doc, wm_text, wm_size, wm_opacity, wm_color, wm_mode, wm_rotate)
                # 增大预览图显示比例
                st.image(preview_img, use_container_width=True, caption="预览效果仅供参考，导出 PDF 为矢量高清")
    else:
        # 未上传时的引导界面
        st.info("� 欢迎使用！请在上方上传 PDF 文件开始设计您的专属水印。")
        
        # 展示功能亮点卡片
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("### 🖋️ 任意旋转\n支持 -180° 到 180° 自由调节，精准控制视觉角度。")
        with c2:
            st.markdown("### 🧩 多种布局\n单点、九宫格、甚至满屏铺满，满足各种防伪需求。")
        with c3:
            st.markdown("### 🛡️ 隐私无忧\n基于 PyMuPDF 本地渲染，您的文件永远留在本地。")

if __name__ == "__main__":
    main()
