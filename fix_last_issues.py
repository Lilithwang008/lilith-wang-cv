from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复最后问题")
print("="*60)

print("\n一、修复单位信息位置（放到作者后面）")
print("-"*60)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "（中山职业技术学院,广东中山430074）":
        p_element = para._element
        p_element.getparent().remove(p_element)
        print(f"  ✅ 删除末尾重复的单位信息")
        break

author_idx = None
for idx, para in enumerate(doc.paragraphs):
    if para.text.strip() == "余姜德":
        author_idx = idx
        break

if author_idx is not None:
    new_para = doc.add_paragraph()
    new_para.alignment = 1
    run = new_para.add_run("（中山职业技术学院,广东中山430074）")
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
    run.font.size = Pt(12)
    run.bold = False
    
    p_element = new_para._element
    target_idx = author_idx + 2
    if target_idx < len(doc.paragraphs):
        ref_para = doc.paragraphs[target_idx]._element
        ref_para.addprevious(p_element)
    print(f"  ✅ 在作者后面添加单位信息")

print("\n二、修复[摘要]和[关键词]格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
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
    
    elif text.startswith("[关键词]"):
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

print("\n三、修复标题3.8空格")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("3.8"):
        for run in para.runs:
            if run.text.startswith("3.8"):
                run.text = re.sub(r'^3\.8\s+', '3.8 ', run.text)
                break
        print(f"  ✅ 修复3.8标题空格")
        break

print("\n四、合并作者简介段落")
print("-"*60)
for idx in range(len(doc.paragraphs)-1):
    para1 = doc.paragraphs[idx]
    para2 = doc.paragraphs[idx+1]
    text1 = para1.text.strip()
    text2 = para2.text.strip()
    
    if text1.startswith("作者简介：") and "信息安全" not in text1 and "信息安全" in text2:
        para1.text = text1 + text2
        p_element = para2._element
        p_element.getparent().remove(p_element)
        print(f"  ✅ 合并作者简介段落")
        break

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")