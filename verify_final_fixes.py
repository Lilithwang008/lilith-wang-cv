from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("验证修复结果")
print("="*70)

print("\n一、文档开头结构")
print("-"*70)
for idx in range(min(8, len(doc.paragraphs))):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    if text:
        font_info = ""
        if para.runs:
            run = para.runs[0]
            font_info = f" 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}"
        print(f"段落{idx+1}: '{text}'{font_info}")

print("\n二、文档末尾结构")
print("-"*70)
for idx in range(max(0, len(doc.paragraphs)-10), len(doc.paragraphs)):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    if text:
        font_info = ""
        if para.runs:
            run = para.runs[0]
            font_info = f" 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}"
        print(f"段落{idx+1}: '{text}'{font_info}")

print("\n三、表格结构")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    print("\n表头格式:")
    for col_idx, cell in enumerate(table.rows[0].cells):
        for para in cell.paragraphs:
            for run in para.runs:
                print(f"  单元格(1,{col_idx+1}): 文本='{cell.text.strip()}', 字体={run.font.name}, 加粗={run.bold}")

print("\n四、检查标题3.8")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("3.8"):
        print(f"标题3.8: '{text}'")
        if para.runs:
            run = para.runs[0]
            print(f"  字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")
        break

print("\n五、检查空段落")
print("-"*70)
empty_count = 0
for para in doc.paragraphs:
    if not para.text.strip():
        empty_count += 1
print(f"剩余空段落: {empty_count}")