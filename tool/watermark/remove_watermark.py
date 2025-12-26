import fitz
import os
import argparse

def remove_watermark(input_pdf, output_pdf, watermark_text=None):
    """
    尝试从 PDF 中移除水印
    注意：这取决于水印是如何被添加的。
    1. 如果是作为文本对象添加的，我们会根据文本内容匹配并删除。
    2. 如果是作为图像或绘图命令添加的，需要更复杂的逻辑。
    """
    if not os.path.exists(input_pdf):
        print(f"Error: File {input_pdf} not found.")
        return

    doc = fitz.open(input_pdf)
    
    for page in doc:
        # 策略 A: 移除匹配特定文字的文本块
        if watermark_text:
            # 查找所有包含水印文字的实例
            text_instances = page.search_for(watermark_text)
            for inst in text_instances:
                # 使用 clean_contents 配合 redact 移除
                page.add_redact_annot(inst, fill=(1,1,1)) # 用白色覆盖
            page.apply_redactions()
            
        # 策略 B: 移除透明度较低的“悬浮”对象 (通常是水印的特征)
        # 这种方式比较危险，可能会误删，暂不作为默认开启
        
    doc.save(output_pdf)
    doc.close()
    print(f"✅ 尝试移除水印完成: {output_pdf}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PDF 水印去除工具 (基础版)")
    parser.add_argument("input", help="输入 PDF 路径")
    parser.add_argument("output", help="输出 PDF 路径")
    parser.add_argument("--text", required=True, help="要搜索并移除的水印文字")
    
    args = parser.parse_args()
    
    remove_watermark(args.input, args.output, args.text)
