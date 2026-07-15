from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("清理多余的作者信息")
print("="*60)

indices_to_remove = []
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "余姜德":
        if idx > 0:
            prev_para = doc.paragraphs[idx - 1]
            if prev_para.text.strip() == "新工科背景下大数据专业核心课程思政建设创新探索":
                continue
        indices_to_remove.append(idx)

for idx in reversed(indices_to_remove):
    para = doc.paragraphs[idx]
    p_element = para._element
    p_element.getparent().remove(p_element)
    print(f"  ✅ 删除多余作者信息: '{para.text.strip()}'")

doc.save(docx_path)
print(f"\n清理完成！共删除 {len(indices_to_remove)} 处")
print(f"\n文档已保存: {docx_path}")