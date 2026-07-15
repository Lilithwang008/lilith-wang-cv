from docx import Document
from docx.shared import Pt

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("最终检查")
print("="*70)

print("\n一、图片检查")
print("-"*70)
image_count = 0
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_count += 1
        print(f"  图片: {rel.target_ref}")
print(f"  总图片数: {image_count}")

print("\n二、文档结构")
print("-"*70)
print("  段落总数:", len(doc.paragraphs))
print("  表格总数:", len(doc.tables))

print("\n三、标题格式")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        print(f"论文标题: 黑体{para.runs[0].font.size}, 加粗={para.runs[0].bold}")
    
    elif text.startswith(("1. ", "2. ", "3. ", "4. ")):
        print(f"一级标题: '{text[:30]}...'")
        print(f"  字体={para.runs[0].font.name}, 字号={para.runs[0].font.size}, 加粗={para.runs[0].bold}")
    
    elif text.startswith(("1.1", "1.2", "2.1", "2.2", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8")):
        print(f"二级标题: '{text[:30]}...'")
        print(f"  字体={para.runs[0].font.name}, 字号={para.runs[0].font.size}, 加粗={para.runs[0].bold}")

print("\n四、表格格式")
print("-"*70)
if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"  表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    print("\n  表头:")
    for cell in table.rows[0].cells:
        for para in cell.paragraphs:
            for run in para.runs:
                print(f"    '{cell.text.strip()}' - 字体={run.font.name}, 加粗={run.bold}")

print("\n五、特殊标签格式")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("[摘要]") or text.startswith("[关键词]") or text.startswith("作者简介："):
        print(f"\n'{text[:40]}...'")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 文本='{run.text}', 字体={run.font.name}, 加粗={run.bold}")

print("\n六、作者信息")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "余姜德" or text == "（中山职业技术学院,广东中山430074）":
        print(f"段落{idx+1}: '{text}'")
        if para.runs:
            run = para.runs[0]
            print(f"  字体={run.font.name}, 字号={run.font.size}, 对齐={para.alignment}")

print("\n七、图1和图2")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "图1" in text or "图2" in text:
        print(f"段落{idx+1}: '{text}'")

print("\n" + "="*70)
print("检查完成！")
print("="*70)