from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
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
    
    pattern = re.match(r'^(\d+\.\d+)(\S)', text)
    if pattern:
        number_part = pattern.group(1)
        after_number = pattern.group(2)
        if after_number != ' ':
            new_text = text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            for run in para.runs:
                run.text = run.text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            fixed_count += 1
            print(f"  修复: '{text[:50]}' -> '{new_text[:50]}'")
    
    pattern_chinese = re.match(r'^([一二三四五六七八九十]+、)(\S)', text)
    if pattern_chinese:
        number_part = pattern_chinese.group(1)
        after_number = pattern_chinese.group(2)
        if after_number != ' ':
            new_text = text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            for run in para.runs:
                run.text = run.text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            fixed_count += 1
            print(f"  修复(中文): '{text[:50]}' -> '{new_text[:50]}'")
    
    pattern_chinese2 = re.match(r'^([（一二三四五六七八九十）]+)(\S)', text)
    if pattern_chinese2:
        number_part = pattern_chinese2.group(1)
        after_number = pattern_chinese2.group(2)
        if after_number != ' ':
            new_text = text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            for run in para.runs:
                run.text = run.text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
            fixed_count += 1
            print(f"  修复(中文二级): '{text[:50]}' -> '{new_text[:50]}'")

doc.save(output_path)
print(f"\n修复完成！共修复 {fixed_count} 处标题空格")