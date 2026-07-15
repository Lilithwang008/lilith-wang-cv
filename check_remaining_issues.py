from docx import Document
from docx.shared import Pt
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查剩余问题")
print("="*70)

print("\n一、检查论文标题")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "新工科背景下大数据专业核心课程思政建设创新探索":
        print(f"段落{idx+1}: '{text}'")
        print(f"  字符数: {len(text)}")
        print(f"  Run数量: {len(para.runs)}")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 文本='{run.text}', 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")
        break

print("\n二、检查文档末尾作者简介部分")
print("-"*70)
for idx in range(max(0, len(doc.paragraphs)-20), len(doc.paragraphs)):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    print(f"段落{idx+1}: '{text}'")

print("\n三、检查表格格式")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"表格: {len(table.rows)}行 x {len(table.columns)}列")
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cells.append(cell.text.strip())
        print(f"  行{row_idx+1}: {cells}")
    
    print("\n表格单元格格式:")
    for row_idx, row in enumerate(table.rows):
        for col_idx, cell in enumerate(row.cells):
            for para in cell.paragraphs:
                for run in para.runs:
                    print(f"  单元格({row_idx+1},{col_idx+1}): 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")

print("\n四、检查第7页附近的标题")
print("-"*70)
for idx in range(max(0, len(doc.paragraphs)-30), len(doc.paragraphs)):
    para = doc.paragraphs[idx]
    text = para.text.strip()
    if re.match(r'^\d+\.', text) or re.match(r'^\d+\.\d+', text):
        print(f"段落{idx+1}: '{text}'")
        if para.runs:
            run = para.runs[0]
            print(f"  字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")