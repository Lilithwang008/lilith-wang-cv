from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查标题和作者信息")
print("="*70)

print("\n前15个段落内容：")
print("-"*70)
for idx in range(min(15, len(doc.paragraphs))):
    para = doc.paragraphs[idx]
    text = para.text
    if text.strip():
        print(f"段落{idx+1}: '{text}'")

print("\n检查论文标题段落：")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if "新工科背景下大数据专业核心课程思政建设创新探索" in text:
        print(f"段落{idx+1}: '{text}'")
        print(f"段落样式: {para.style.name}")
        print(f"对齐方式: {para.alignment}")
        print(f"Run数量: {len(para.runs)}")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 文本='{run.text}', 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")

print("\n检查表格：")
print("-"*70)
for table_idx, table in enumerate(doc.tables):
    print(f"\n表格{table_idx+1}: {len(table.rows)}行 x {len(table.columns)}列")
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cell_text = cell.text.strip()
            cells.append(cell_text)
        print(f"  行{row_idx+1}: {cells}")