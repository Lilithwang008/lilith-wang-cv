from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查图片和表格")
print("="*70)

print("\n一、检查文档中的图片")
print("-"*70)
image_count = 0
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_count += 1
        print(f"  图片{image_count}: {rel.target_ref}")
print(f"  总图片数: {image_count}")

print("\n二、检查段落中的图片引用")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "图1" in text or "图2" in text or "Figure" in text or "figure" in text:
        print(f"  段落{idx+1}: '{text}'")

print("\n三、检查表格标题")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "表1" in text or "表格" in text or "Table" in text:
        print(f"  段落{idx+1}: '{text}'")
        print(f"    对齐: {para.alignment}")
        if para.runs:
            run = para.runs[0]
            print(f"    字体: {run.font.name}, 字号: {run.font.size}, 加粗: {run.bold}")

print("\n四、检查表格结构")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"  表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    print("\n  列宽:")
    for col_idx, col in enumerate(table.columns):
        width = col.width
        print(f"    列{col_idx+1}: {width}")

print("\n五、检查标题行间距")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("新工科背景下") or text.startswith("1. ") or text.startswith("1.1") or text.startswith("2. ") or text.startswith("2.1") or text.startswith("3. ") or text.startswith("3.1") or text.startswith("4. "):
        spacing_before = para.paragraph_format.space_before
        spacing_after = para.paragraph_format.space_after
        line_spacing = para.paragraph_format.line_spacing
        print(f"  段落{idx+1}: '{text[:30]}...'")
        print(f"    段前间距: {spacing_before}, 段后间距: {spacing_after}, 行距: {line_spacing}")