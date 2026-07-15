from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("文档结构检查")
print("="*70)

print("\n全文段落列表（含段落属性）")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    style_name = para.style.name if para.style else "None"
    alignment = para.alignment if para.alignment else "None"
    
    font_info = ""
    if para.runs:
        run = para.runs[0]
        font_info = f"字体:{run.font.name}, 字号:{run.font.size.pt if run.font.size else 'None'}, 加粗:{run.bold}"
    
    print(f"{idx+1:3d}. 样式:{style_name[:15]:<15} 对齐:{str(alignment)[:10]:<10} {font_info}")
    print(f"     内容: '{text[:80]}'")
    print()

print("\n检查标题位置")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if "新工科背景下大数据专业核心课程思政建设创新探索" in text:
        print(f"标题位于段落 {idx+1}: '{text[:100]}'")

print("\n检查分页符")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    for run in para.runs:
        if 'w:br' in run._element.xml and 'type="page"' in run._element.xml:
            print(f"段落 {idx+1} 包含分页符")