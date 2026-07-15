from docx import Document
import os

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复所有问题")
print("="*60)

fixed_count = 0

print("\n一、修复文本拆分问题")
print("-"*60)

split_pairs = [
    ("乡村振", "兴、大国智造"),
]

for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if not text.strip():
        continue
    
    for old_end, new_start in split_pairs:
        if text.endswith(old_end):
            if idx + 4 < len(doc.paragraphs):
                next_para = doc.paragraphs[idx + 4]
                next_text = next_para.text
                if next_text.startswith(new_start):
                    new_text = text + next_text
                    para.text = new_text
                    next_para.text = ""
                    fixed_count += 1
                    print(f"  ✅ 修复拆分: 段落{idx+1}+段落{idx+5} -> '乡村振兴...'")

print("\n二、删除孤立的页码段落")
print("-"*60)

pages_to_remove = ["2", "3", "4", "5", "6", "7", "8"]
for para in doc.paragraphs:
    text = para.text.strip()
    if text in pages_to_remove:
        para.text = ""
        fixed_count += 1
        print(f"  ✅ 删除孤立页码: '{text}'")

doc.save(docx_path)
print(f"\n修复完成！共修复 {fixed_count} 处")
print(f"\n文档已保存: {docx_path}")

print("\n三、重命名文件以匹配原始PDF")
print("-"*60)
old_path = docx_path
new_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
if os.path.exists(old_path) and not os.path.exists(new_path):
    os.rename(old_path, new_path)
    print(f"  ✅ 文件已重命名: {os.path.basename(old_path)} -> {os.path.basename(new_path)}")
else:
    print(f"  ⚠️ 文件已存在或路径不正确")