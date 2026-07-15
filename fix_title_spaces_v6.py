from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
output_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"

print(f"正在打开文档: {docx_path}")
doc = Document(docx_path)

fixed_count = 0

for para in doc.paragraphs:
    text = para.text
    if not text.strip():
        continue
    
    if re.match(r'^\d+\.\d+\.\d+\s+', text):
        continue
    if re.match(r'^\d+\.\d+\s+', text):
        continue
    if re.match(r'^\d+\.\s+', text):
        continue
    if re.match(r'^[一二三四五六七八九十]+、\s+', text):
        continue
    if re.match(r'^[（一二三四五六七八九十）]+\s+', text):
        continue
    
    pattern = re.match(r'^(\d+\.\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.)(?!\d)(\S)', text)
    if not pattern:
        pattern = re.match(r'^([一二三四五六七八九十]+、)(\S)', text)
    if not pattern:
        pattern = re.match(r'^([（一二三四五六七八九十）]+)(\S)', text)
    
    if pattern:
        number_part = pattern.group(1)
        after_number = pattern.group(2)
        modified_text = text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
        para.clear()
        para.add_run(modified_text)
        fixed_count += 1
        print(f"  修复: '{text[:50]}' -> '{modified_text[:50]}'")

doc.save(output_path)
print(f"\n修复完成！共修复 {fixed_count} 处标题空格")