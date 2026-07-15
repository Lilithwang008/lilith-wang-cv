from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查标题的Run结构")
print("="*70)

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if re.match(r'^\d+\.\d+', text) or re.match(r'^\d+\.', text):
        print(f"\n标题: '{text[:60]}'")
        print(f"Run数量: {len(para.runs)}")
        for i, run in enumerate(para.runs):
            run_text = repr(run.text)
            font_name = run.font.name
            font_size = run.font.size
            font_bold = run.bold
            print(f"  Run{i}: 文本={run_text}, 字体={font_name}, 字号={font_size}, 加粗={font_bold}")