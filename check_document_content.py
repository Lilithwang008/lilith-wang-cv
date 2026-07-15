from docx import Document
import os

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("文档内容检查")
print("="*70)

print("\n一、文件信息")
print("-"*70)
print(f"当前文件名: {os.path.basename(docx_path)}")

pdf_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）.pdf"
if os.path.exists(pdf_path):
    print(f"原始PDF文件名: {os.path.basename(pdf_path)}")

print("\n二、全文段落内容（含加粗标记）")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if not text.strip():
        continue
    
    bold_status = ""
    if para.runs:
        bolds = [run.bold for run in para.runs if run.bold is not None]
        if any(bolds):
            bold_status = " [BOLD]"
    
    print(f"{idx+1:3d}. {text[:80]}{bold_status}")

print("\n三、查找'振兴'相关内容")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if "振兴" in text:
        print(f"段落{idx+1}: {text}")

print("\n四、表格内容")
print("-"*70)
for table_idx, table in enumerate(doc.tables):
    print(f"\n表格{table_idx+1}:")
    for row_idx, row in enumerate(table.rows):
        cells = [cell.text.strip() for cell in row.cells]
        print(f"  行{row_idx+1}: {cells}")