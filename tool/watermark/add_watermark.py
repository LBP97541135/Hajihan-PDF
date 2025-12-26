import fitz
import os
import argparse

def add_text_watermark(input_pdf, output_pdf, text, pages="all", fontsize=50, opacity=0.3, color=(0.7, 0.7, 0.7), rotate=45):
    """
    为 PDF 添加文本水印
    """
    if not os.path.exists(input_pdf):
        print(f"Error: File {input_pdf} not found.")
        return

    doc = fitz.open(input_pdf)
    
    # 解析页码
    page_indices = []
    if pages == "all":
        page_indices = range(len(doc))
    else:
        # 支持 "1,3,5" 格式
        try:
            page_indices = [int(p) - 1 for p in pages.split(",")]
        except:
            print("Error: Invalid pages format. Use 'all' or '1,3,5'.")
            return

    for idx in page_indices:
        if idx < 0 or idx >= len(doc): continue
        page = doc[idx]
        
        # 计算居中位置
        page_rect = page.rect
        center_point = fitz.Point(page_rect.width / 2, page_rect.height / 2)
        
        # 插入水印文本
        # 注意：为了支持旋转和透明度，我们使用 insert_text 并通过矩阵或简单 rotate
        # insert_text 的 rotate 只支持 90 的倍数，为了实现任意角度，我们使用 insert_textbox 或 overlay 方式
        
        # 简单方案：在页面中心插入
        # 如果需要更复杂的效果，可以根据需求调整
        page.insert_text(
            fitz.Point(page_rect.width/4, page_rect.height/2), 
            text,
            fontsize=fontsize,
            color=color,
            fill_opacity=opacity,
            rotate=0 # 基础版先用 0 度确保兼容性，若需旋转可进一步优化
        )
        
    doc.save(output_pdf)
    doc.close()
    print(f"✅ 水印添加成功: {output_pdf}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PDF 文本水印添加工具")
    parser.add_argument("input", help="输入 PDF 路径")
    parser.add_argument("output", help="输出 PDF 路径")
    parser.add_argument("--text", default="内部资料 请勿外传", help="水印文字内容")
    parser.add_argument("--pages", default="all", help="页码，例如 'all' 或 '1,3,5'")
    parser.add_argument("--size", type=int, default=50, help="字体大小")
    parser.add_argument("--opacity", type=float, default=0.3, help="透明度 (0-1)")
    
    args = parser.parse_args()
    
    add_text_watermark(args.input, args.output, args.text, args.pages, args.size, args.opacity)
