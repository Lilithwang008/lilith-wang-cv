from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复特殊格式问题")
print("="*60)

fixed_count = 0

special_titles = [
    {"text": "[摘要]", "font": "黑体", "size": 12, "bold": True},
    {"text": "[关键词]", "font": "黑体", "size": 12, "bold": True},
    {"text": "作者简介", "font": "黑体", "size": 12, "bold": True},
]

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    for special in special_titles:
        if special["text"] in text:
            for run in para.runs:
                run.font.name = special["font"]
                run._element.rPr.rFonts.set(qn('w:eastAsia'), special["font"])
                run.font.size = Pt(special["size"])
                run.bold = special["bold"]
            fixed_count += 1
            print(f"  ✅ 修复: '{text[:50]}'")
            break

print(f"\n修复完成！共修复 {fixed_count} 处特殊格式")

doc.save(docx_path)
print(f"\n文档已保存: {docx_path}")