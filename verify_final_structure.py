from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("最终验证")
print("="*70)

print("\n一、文档开头结构")
print("-"*70)
for idx in range(min(10, len(doc.paragraphs))):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    if text:
        font_info = ""
        if para.runs:
            run = para.runs[0]
            font_info = f" 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}, 对齐={para.alignment}"
        print(f"段落{idx+1}: '{text}'{font_info}")

print("\n二、表格验证")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"表格: {len(table.rows)}行 x {len(table.columns)}列")
    print("表头:", [cell.text.strip() for cell in table.rows[0].cells])
    print("数据行数:", len(table.rows) - 1)

print("\n三、查找作者相关内容")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "余姜德" in text:
        print(f"段落{idx+1}: '{text}'")

print("\n四、检查表格内容完整性")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cells.append(cell.text.strip())
        print(f"  行{row_idx+1}: {cells}")