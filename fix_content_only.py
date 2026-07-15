from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复内容问题（不改变格式）")
print("="*60)

fixed_count = 0

print("\n一、修复标题空格（1.1实现 → 1.1 实现）")
print("-"*60)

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
    
    pattern = re.match(r'^(\d+\.\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.)(?!\d)(\S)', text)
    
    if pattern:
        number_part = pattern.group(1)
        after_number = pattern.group(2)
        for run in para.runs:
            run_text = run.text
            if f"{number_part}{after_number}" in run_text:
                run.text = run_text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
                fixed_count += 1
                print(f"  ✅ 修复: '{text[:40]}'")
                break

print("\n二、合并拆分的文本（乡村振+兴）")
print("-"*60)

for idx in range(len(doc.paragraphs)-4):
    para = doc.paragraphs[idx]
    text = para.text
    
    if text.strip().endswith('振'):
        next_para = doc.paragraphs[idx+4]
        next_text = next_para.text.strip()
        if next_text.startswith('兴'):
            for run in para.runs:
                if run.text.endswith('振'):
                    run.text = run.text + '兴'
                    break
            for run in next_para.runs:
                if run.text.startswith('兴'):
                    run.text = run.text[1:]
                    break
            fixed_count += 1
            print(f"  ✅ 合并: 段落{idx+1}+{idx+5} -> '乡村振兴...'")

print("\n三、删除孤立的页码段落")
print("-"*60)

pages_to_remove = ["2", "3", "4", "5", "6", "7", "8"]
for para in list(doc.paragraphs):
    text = para.text.strip()
    if text in pages_to_remove:
        p_element = para._element
        p_element.getparent().remove(p_element)
        fixed_count += 1
        print(f"  ✅ 删除页码: '{text}'")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")