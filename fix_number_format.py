from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

fixed_count = 0

for para in doc.paragraphs:
    text = para.text
    if not text.strip():
        continue
    
    new_text = re.sub(r'^(\d+)\.\s+', r'\1. ', text)
    new_text = re.sub(r'^(\d+\.\d+)\s+', r'\1 ', new_text)
    
    if new_text != text:
        para.clear()
        para.add_run(new_text)
        fixed_count += 1
        print(f"  修复: '{text[:40]}' -> '{new_text[:40]}'")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处编号格式")