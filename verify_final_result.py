from docx import Document
from docx.shared import Pt

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("最终验证")
print("="*70)

print("\n一、检查图片")
print("-"*70)
image_count = 0
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_count += 1
print(f"  图片数量: {image_count}")

print("\n二、检查文档结构")
print("-"*70)
for idx in range(min(10, len(doc.paragraphs))):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    if text:
        font_info = ""
        if para.runs:
            run = para.runs[0]
            font_info = f" 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}"
        print(f"段落{idx+1}: '{text}'{font_info}")

print("\n三、检查表格")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"  表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    print("\n  列宽:")
    for col_idx, col in enumerate(table.columns):
        width = col.width
        print(f"    列{col_idx+1}: {width}")
    
    print("\n  单元格内容:")
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cells.append(cell.text.strip()[:30])
        print(f"    行{row_idx+1}: {cells}")

print("\n四、检查标题行间距")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        print(f"论文标题: '{text[:30]}...'")
        print(f"  段前间距: {para.paragraph_format.space_before}")
        print(f"  段后间距: {para.paragraph_format.space_after}")
        print(f"  行距: {para.paragraph_format.line_spacing}")
    
    elif text.startswith(("1. ", "2. ", "3. ", "4. ")):
        print(f"\n一级标题: '{text[:30]}...'")
        print(f"  段前间距: {para.paragraph_format.space_before}")
        print(f"  段后间距: {para.paragraph_format.space_after}")
        print(f"  行距: {para.paragraph_format.line_spacing}")

print("\n五、检查图1和图2位置")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "图1" in text or "图2" in text:
        print(f"段落{idx+1}: '{text}'")