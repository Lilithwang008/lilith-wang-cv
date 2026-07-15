from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("详细检查拆分问题（段落45-60）")
print("="*70)

for idx in range(44, 65):
    if idx < len(doc.paragraphs):
        text = doc.paragraphs[idx].text
        if text.strip():
            print(f"段落{idx+1}: '{text}'")