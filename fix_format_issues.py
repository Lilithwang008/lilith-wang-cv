from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复格式问题")
print("="*60)

print("\n一、修复标题3.8格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text == "3.8 大数据专业“数字强国战略”思政育人实践":
        para.clear()
        run = para.add_run(text)
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
        run.font.size = Pt(12)
        run.bold = True
        print(f"  ✅ 修复标题3.8格式")
        break

print("\n二、修复[摘要]格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("[摘要]"):
        content = text[4:]
        para.clear()
        
        label_run = para.add_run("[摘要]")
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
        
        print(f"  ✅ 修复[摘要]格式")
        break

print("\n三、修复[关键词]格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("[关键词]"):
        content = text[5:]
        para.clear()
        
        label_run = para.add_run("[关键词]")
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
        
        print(f"  ✅ 修复[关键词]格式")
        break

print("\n四、修复作者简介格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("作者简介："):
        content = text[5:]
        para.clear()
        
        label_run = para.add_run("作者简介：")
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
        
        print(f"  ✅ 修复作者简介格式")
        break

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")