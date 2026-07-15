from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("重新应用正确的学术论文格式")
print("="*60)

fixed_count = 0

title_styles = {
    "title": {"font": "黑体", "size": 18, "bold": True, "align": WD_ALIGN_PARAGRAPH.CENTER},
    "level1": {"font": "黑体", "size": 14, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
    "level2": {"font": "黑体", "size": 12, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
}

print("\n一、设置标题格式")
print("-"*60)

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    title_type = None
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        title_type = "title"
    elif re.match(r'^\d+\.\d+', text):
        title_type = "level2"
    elif re.match(r'^\d+\.', text):
        title_type = "level1"
    
    if title_type:
        style = title_styles[title_type]
        for run in para.runs:
            run.font.name = style["font"]
            run._element.rPr.rFonts.set(qn('w:eastAsia'), style["font"])
            run.font.size = Pt(style["size"])
            run.bold = style["bold"]
        para.alignment = style["align"]
        fixed_count += 1
        print(f"  ✅ [{title_type}] '{text[:50]}'")

print("\n二、设置[摘要]/[关键词]/作者简介格式（标签加粗）")
print("-"*60)

special_labels = ["[摘要]", "[关键词]", "作者简介"]
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    for label in special_labels:
        if text.startswith(label):
            content = text[len(label):]
            
            para.clear()
            
            label_run = para.add_run(label)
            label_run.font.name = "黑体"
            label_run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
            label_run.font.size = Pt(12)
            label_run.bold = True
            
            if content.strip():
                content_run = para.add_run(content)
                content_run.font.name = "宋体"
                content_run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
                content_run.font.size = Pt(10.5)
                content_run.bold = False
            
            fixed_count += 1
            print(f"  ✅ [{label}]")
            break

print("\n三、设置正文格式（宋体10.5pt）")
print("-"*60)

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    is_title = False
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        is_title = True
    elif re.match(r'^\d+\.\d+', text):
        is_title = True
    elif re.match(r'^\d+\.', text):
        is_title = True
    elif any(label in text for label in special_labels):
        is_title = True
    
    if not is_title:
        for run in para.runs:
            if run.font.name == "黑体" or run.font.name == "SimHei":
                run.font.name = "宋体"
                run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
            if run.font.size and run.font.size.pt != 10.5 and run.font.size.pt != 9:
                run.font.size = Pt(10.5)

doc.save(docx_path)
print(f"\n格式应用完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")