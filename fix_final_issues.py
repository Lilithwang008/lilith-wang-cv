from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复剩余问题")
print("="*60)

fixed_count = 0

print("\n一、删除多余的空段落")
print("-"*60)
for para in list(doc.paragraphs):
    if not para.text.strip():
        p_element = para._element
        p_element.getparent().remove(p_element)
        fixed_count += 1
print(f"  ✅ 删除空段落: {fixed_count} 处")

print("\n二、修复作者简介部分")
print("-"*60)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "（中山职业技术学院,广东中山430074）":
        prev_para = doc.paragraphs[idx-1]
        if "作者简介" not in prev_para.text:
            p_element = para._element
            p_element.getparent().remove(p_element)
            print(f"  ✅ 删除重复的单位信息")
            fixed_count += 1
            break

print("\n三、修复作者简介格式（标签加粗）")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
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
        fixed_count += 1

print("\n四、设置表格表头加粗")
print("-"*60)
if len(doc.tables) > 0:
    table = doc.tables[0]
    for cell in table.rows[0].cells:
        for para in cell.paragraphs:
            for run in para.runs:
                run.bold = True
                run.font.name = "黑体"
                run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
    
    print("  ✅ 设置表格表头加粗")
    fixed_count += 1

print("\n五、检查并修复3.8标题格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("3.8"):
        if not text.startswith("3.8 "):
            new_text = re.sub(r'^3\.8\s+', '3.8 ', text)
            for run in para.runs:
                if run.text.startswith("3.8"):
                    run.text = re.sub(r'^3\.8\s+', '3.8 ', run.text)
                    break
            print(f"  ✅ 修复3.8标题空格")
            fixed_count += 1
        break

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")