from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查Run格式详情")
print("="*70)

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("[摘要]") or text.startswith("[关键词]") or text.startswith("作者简介："):
        print(f"\n段落: '{text[:50]}...'")
        print(f"  Run数量: {len(para.runs)}")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 文本='{run.text}', 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")