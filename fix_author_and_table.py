from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复作者信息和表格问题")
print("="*60)

fixed_count = 0

print("\n一、修复标题和作者信息")
print("-"*60)

for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if "新工科背景下大数据专业核心课程思政建设创新探索" in text:
        para.clear()
        
        title_run = para.add_run("新工科背景下大数据专业核心课程思政建设创新探索")
        title_run.font.name = "黑体"
        title_run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
        title_run.font.size = Pt(18)
        title_run.bold = True
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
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
        
        fixed_count += 1
        print("  ✅ 修复标题和作者信息")
        break

print("\n二、合并拆分的表格")
print("-"*60)

if len(doc.tables) >= 4:
    main_table = doc.tables[0]
    
    for table_idx in range(1, len(doc.tables)):
        other_table = doc.tables[table_idx]
        for row in other_table.rows:
            new_row = main_table.add_row()
            for i, cell in enumerate(row.cells):
                if i < len(new_row.cells):
                    new_row.cells[i].text = cell.text
    
    for table_idx in range(len(doc.tables)-1, 0, -1):
        table = doc.tables[table_idx]
        table._element.getparent().remove(table._element)
    
    fixed_count += 1
    print("  ✅ 合并表格完成")

print("\n三、修复表格内容")
print("-"*60)

if len(doc.tables) > 0:
    table = doc.tables[0]
    
    if len(table.rows) >= 2:
        if table.cell(0, 1).text == "《大数据平台部" and table.cell(1, 1).text == "署与运维》课程":
            table.cell(0, 1).text = "《大数据平台部署与运维》课程"
            table.cell(1, 1).text = ""
            print("  ✅ 修复课程名称")
    
    if len(table.rows) >= 6:
        if table.cell(4, 1).text == "完全分布式ZooKeeper 集":
            table.cell(4, 1).text = "完全分布式ZooKeeper 集群"
            print("  ✅ 修复ZooKeeper内容")

print("\n四、设置表格格式")
print("-"*60)

if len(doc.tables) > 0:
    table = doc.tables[0]
    
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.name = "宋体"
                    run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
                    run.font.size = Pt(10.5)
    
    print("  ✅ 设置表格字体")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")