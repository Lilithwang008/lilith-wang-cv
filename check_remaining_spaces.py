from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

remaining_issues = []

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    has_space = False
    if re.match(r'^\d+\.\d+\.\d+\s', text):
        has_space = True
    elif re.match(r'^\d+\.\d+\s', text):
        has_space = True
    elif re.match(r'^\d+\.\s', text):
        has_space = True
    elif re.match(r'^[一二三四五六七八九十]+、\s', text):
        has_space = True
    elif re.match(r'^[（一二三四五六七八九十）]+\s', text):
        has_space = True
    
    if not has_space:
        if re.match(r'^\d+\.\d+\.\d+', text):
            remaining_issues.append(f"[数字三级标题] '{text[:60]}'")
        elif re.match(r'^\d+\.\d+', text):
            remaining_issues.append(f"[数字二级标题] '{text[:60]}'")
        elif re.match(r'^\d+\.', text):
            remaining_issues.append(f"[数字一级标题] '{text[:60]}'")
        elif re.match(r'^[一二三四五六七八九十]+、', text):
            remaining_issues.append(f"[中文一级标题] '{text[:60]}'")
        elif re.match(r'^[（一二三四五六七八九十）]+', text):
            remaining_issues.append(f"[中文二级标题] '{text[:60]}'")

if remaining_issues:
    print("发现以下标题仍存在空格问题：")
    for issue in remaining_issues:
        print(f"  {issue}")
else:
    print("所有标题空格问题已修复完毕！")