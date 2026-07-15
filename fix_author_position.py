from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复作者位置")
print("="*60)

title_found = False
title_idx = -1

for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "新工科背景下大数据专业核心课程思政建设创新探索":
        title_found = True
        title_idx = idx
        break

if title_found and title_idx >= 0:
    body_element = doc.element.body
    
    author_para = doc.add_paragraph()
    author_run = author_para.add_run("余姜德")
    author_run.font.name = "宋体"
    author_run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
    author_run.font.size = Pt(12)
    author_run.bold = False
    author_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    dept_para = doc.add_paragraph()
    dept_run = dept_para.add_run("（中山职业技术学院,广东中山430074）")
    dept_run.font.name = "宋体"
    dept_run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
    dept_run.font.size = Pt(12)
    dept_run.bold = False
    dept_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    title_element = doc.paragraphs[title_idx]._element
    
    author_element = author_para._element
    dept_element = dept_para._element
    
    title_element.addnext(author_element)
    author_element.addnext(dept_element)
    
    print("  ✅ 在标题下方添加作者和单位信息")

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")