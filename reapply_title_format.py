from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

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

doc.save(docx_path)
print(f"标题格式重新应用完成！共修复 {fixed_count} 处")