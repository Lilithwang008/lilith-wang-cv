from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查文本拆分问题")
print("="*70)

print("\n一、检查段落末尾可能被拆分的词")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if not text.strip():
        continue
    
    if text.endswith('振') or text.endswith('兴'):
        print(f"段落{idx+1}: '{text[-20:]}'")
        
        if idx+1 < len(doc.paragraphs):
            next_para = doc.paragraphs[idx+1]
            if next_para.text.strip():
                print(f"  下一段开头: '{next_para.text[:20]}'")

print("\n二、检查全文中的'振兴'相关内容")
print("-"*70)
for idx, para in enumerate(doc.paragraphs):
    text = para.text
    if "振兴" in text:
        print(f"段落{idx+1}: {text[:100]}")
    
    if "振" in text and "振兴" not in text:
        print(f"⚠️ 段落{idx+1}可能有拆分问题: '{text[:80]}'")