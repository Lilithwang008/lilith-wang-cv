from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os
import re

def fix_title_styles(input_path, output_path=None):
    if output_path is None:
        name, ext = os.path.splitext(input_path)
        output_path = f"{name}_样式修复版{ext}"
    
    print(f"正在打开文档: {input_path}")
    doc = Document(input_path)
    
    title_style = {
        "title": {"font": "黑体", "size": 18, "bold": True, "align": WD_ALIGN_PARAGRAPH.CENTER},
        "level1": {"font": "黑体", "size": 14, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
        "level2": {"font": "黑体", "size": 12, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
        "level3": {"font": "黑体", "size": 12, "bold": False, "align": WD_ALIGN_PARAGRAPH.LEFT},
    }
    
    fixed_count = 0
    
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        
        title_type = None
        
        if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
            title_type = "title"
        elif text.startswith(("一、", "二、", "三、", "四、", "五、")):
            title_type = "level1"
        elif text.startswith(("（一）", "（二）", "（三）", "（四）", "（五）")):
            title_type = "level2"
        elif re.match(r'^\d+\.\d+\.\d+', text):
            title_type = "level3"
        elif re.match(r'^\d+\.\d+', text):
            title_type = "level2"
        elif re.match(r'^\d+\.', text):
            title_type = "level1"
        
        if title_type:
            style = title_style[title_type]
            for run in para.runs:
                run.font.name = style["font"]
                run._element.rPr.rFonts.set(qn('w:eastAsia'), style["font"])
                run.font.size = Pt(style["size"])
                run.bold = style["bold"]
            
            para.alignment = style["align"]
            para.paragraph_format.first_line_indent = 0
            para.paragraph_format.left_indent = 0
            
            fixed_count += 1
            print(f"  修复标题: [{text[:40]}...] -> {title_type}")
    
    doc.save(output_path)
    print(f"\n修复完成！共修复 {fixed_count} 个标题")
    print(f"输出文件: {output_path}")
    return output_path

if __name__ == "__main__":
    input_file = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
    fix_title_styles(input_file)