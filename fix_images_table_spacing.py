from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复图片、表格和行间距")
print("="*60)

print("\n一、恢复图片")
print("-"*60)
image_files = []
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_files.append(rel.target_ref)
        print(f"  找到图片: {rel.target_ref}")

if len(image_files) >= 2:
    for idx, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if text == "图1大数据专业课程思政育人体系":
            print(f"  在段落{idx+1}后插入图1")
            try:
                new_para = doc.add_paragraph()
                new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = new_para.add_run()
                image_path = os.path.join(os.path.dirname(docx_path), image_files[0].replace('/', '\\'))
                if os.path.exists(image_path):
                    run.add_picture(image_path, width=Inches(4.5))
                else:
                    print(f"    ⚠️ 图片文件不存在: {image_path}")
                
                p_element = new_para._element
                next_para = doc.paragraphs[idx+1]._element
                next_para.addprevious(p_element)
            except Exception as e:
                print(f"    ⚠️ 插入图1失败: {e}")
        
        elif text == "图2“数字强国战略”思政教育效果对比图":
            print(f"  在段落{idx+1}后插入图2")
            try:
                new_para = doc.add_paragraph()
                new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = new_para.add_run()
                image_path = os.path.join(os.path.dirname(docx_path), image_files[1].replace('/', '\\'))
                if os.path.exists(image_path):
                    run.add_picture(image_path, width=Inches(4.5))
                else:
                    print(f"    ⚠️ 图片文件不存在: {image_path}")
                
                p_element = new_para._element
                next_para = doc.paragraphs[idx+1]._element
                next_para.addprevious(p_element)
            except Exception as e:
                print(f"    ⚠️ 插入图2失败: {e}")

print("\n二、修复表格标题格式")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("表1"):
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in para.runs:
            run.font.name = "黑体"
            run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
            run.font.size = Pt(11)
            run.bold = True
        print(f"  ✅ 设置表1标题居中并加粗")
        break

print("\n三、调整表格列宽")
print("-"*60)
if len(doc.tables) > 0:
    table = doc.tables[0]
    
    col_widths = [Cm(1.5), Cm(3.5), Cm(4.0), Cm(2.0)]
    
    for col_idx, col in enumerate(table.columns):
        if col_idx < len(col_widths):
            for cell in col.cells:
                cell.width = col_widths[col_idx]
    
    print(f"  ✅ 调整表格列宽: {col_widths}")

print("\n四、设置标题行间距")
print("-"*60)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        para.paragraph_format.space_before = Pt(24)
        para.paragraph_format.space_after = Pt(12)
        para.paragraph_format.line_spacing = Pt(28)
        print(f"  ✅ 设置论文标题行间距")
    
    elif text.startswith(("1. ", "2. ", "3. ", "4. ")):
        para.paragraph_format.space_before = Pt(20)
        para.paragraph_format.space_after = Pt(6)
        para.paragraph_format.line_spacing = Pt(20)
        print(f"  ✅ 设置一级标题行间距: {text[:20]}...")
    
    elif text.startswith(("1.1", "1.2", "2.1", "2.2", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8")):
        para.paragraph_format.space_before = Pt(12)
        para.paragraph_format.space_after = Pt(4)
        para.paragraph_format.line_spacing = Pt(18)
        print(f"  ✅ 设置二级标题行间距: {text[:20]}...")

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")