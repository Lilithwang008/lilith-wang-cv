from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("删除重复的作者简介")
print("="*60)

author_intro_indices = []
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text.startswith("作者简介："):
        author_intro_indices.append((idx, len(text)))

print(f"找到作者简介段落: {author_intro_indices}")

if len(author_intro_indices) >= 2:
    author_intro_indices.sort(key=lambda x: x[1])
    short_idx = author_intro_indices[0][0]
    
    para = doc.paragraphs[short_idx]
    p_element = para._element
    p_element.getparent().remove(p_element)
    
    print(f"  ✅ 删除较短的作者简介（段落{short_idx+1}）")

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")