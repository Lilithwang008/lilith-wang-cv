from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复标题空格（处理多Run情况）")
print("="*60)

fixed_count = 0

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if len(para.runs) >= 2:
        run0_text = para.runs[0].text.strip()
        run1_text = para.runs[1].text
        
        if re.match(r'^\d+\.\d+$', run0_text) and not run1_text.startswith(' '):
            para.runs[1].text = ' ' + run1_text
            fixed_count += 1
            print(f"  ✅ 修复二级标题: '{text[:40]}'")
        
        elif re.match(r'^\d+\.$', run0_text):
            if run1_text.startswith('\t'):
                para.runs[1].text = ' '
                fixed_count += 1
                print(f"  ✅ 修复一级标题Tab: '{text[:40]}'")
            elif not run1_text.startswith(' '):
                para.runs[1].text = ' ' + run1_text
                fixed_count += 1
                print(f"  ✅ 修复一级标题: '{text[:40]}'")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")