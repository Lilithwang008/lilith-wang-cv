from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("最终验证")
print("="*70)

issues = []

print("\n一、标题空格检查")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if re.match(r'^\d+\.\d+', text):
        if re.match(r'^\d+\.\d+\s', text):
            print(f"✅ '{text[:40]}'")
        else:
            issues.append(f"❌ 二级标题缺空格: '{text[:40]}'")
    
    elif re.match(r'^\d+\.', text):
        if re.match(r'^\d+\.\s', text):
            print(f"✅ '{text[:40]}'")
        else:
            issues.append(f"❌ 一级标题缺空格: '{text[:40]}'")

print("\n二、特殊内容检查")
print("-"*70)

special_checks = ["[摘要]", "[关键词]", "作者简介"]
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    for special in special_checks:
        if special in text:
            print(f"✅ 包含'{special}': '{text[:60]}'")
            break

print("\n三、'振兴'完整性检查")
print("-"*70)
for para in doc.paragraphs:
    text = para.text
    if "振兴" in text:
        print(f"✅ 完整: '{text[:60]}'")
    
    if "振" in text and "振兴" not in text:
        issues.append(f"❌ 可能拆分: '{text[:60]}'")

print("\n四、页码检查")
print("-"*70)
for para in doc.paragraphs:
    text = para.text.strip()
    if text in ["2", "3", "4", "5", "6", "7", "8"]:
        issues.append(f"❌ 存在孤立页码: '{text}'")
    if text in ["1"] and len(text) == 1:
        print(f"⚠️ 可能的页码: '{text}'")

print("\n" + "="*70)
print("验证结果")
print("="*70)
print(f"发现问题数: {len(issues)}")

if issues:
    print("\n发现的问题:")
    for issue in issues:
        print(f"  {issue}")
else:
    print("\n✅ 未发现问题！")