from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复关键问题")
print("="*60)

fixed_count = 0

print("\n一、修复[摘要]/[关键词]加粗范围（只加粗标签）")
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
                content_run.font.size = Pt(12)
                content_run.bold = False
            
            fixed_count += 1
            print(f"  ✅ 修复: '{label}...'")
            break

print("\n二、修复段落格式（确保正文使用宋体）")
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
    
    if not is_title:
        for run in para.runs:
            if run.font.bold and run.text not in special_labels:
                run.font.bold = False
            
            if run.font.name == "黑体" or run.font.name == "SimHei":
                run.font.name = "宋体"
                run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")

print("\n三、彻底删除页码段落")
print("-"*60)

pages_to_remove = ["2", "3", "4", "5", "6", "7", "8"]
for para in doc.paragraphs:
    text = para.text.strip()
    if text in pages_to_remove:
        p_element = para._element
        p_element.getparent().remove(p_element)
        fixed_count += 1
        print(f"  ✅ 删除页码段落: '{text}'")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")