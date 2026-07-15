from docx import Document
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*80)
print("标题样式详细检查")
print("="*80)

print("\n一、全文标题样式汇总")
print("-"*80)
print(f"{'段落':<6} {'类型':<8} {'字体':<10} {'字号':<8} {'加粗':<6} {'对齐':<10} {'内容'}")
print("-"*80)

for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    title_type = "正文"
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        title_type = "论文标题"
    elif re.match(r'^\d+\.\d+', text):
        title_type = "二级标题"
    elif re.match(r'^\d+\.', text):
        title_type = "一级标题"
    
    font_name = "None"
    font_size = "None"
    font_bold = "None"
    alignment = "None"
    
    if para.runs:
        run = para.runs[0]
        font_name = run.font.name if run.font.name else "None"
        font_size = f"{run.font.size.pt}pt" if run.font.size else "None"
        font_bold = str(run.bold) if run.bold is not None else "None"
    
    alignment = str(para.alignment) if para.alignment else "None"
    
    print(f"{idx+1:<6} {title_type:<8} {font_name:<10} {font_size:<8} {font_bold:<6} {alignment:<10} {text[:50]}")

print("\n二、检查论文标题样式")
print("-"*80)
for para in doc.paragraphs:
    text = para.text.strip()
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        print(f"内容: '{text[:100]}'")
        print(f"段落样式: {para.style.name}")
        print(f"对齐方式: {para.alignment}")
        print(f"段前段后间距: {para.paragraph_format.space_before}, {para.paragraph_format.space_after}")
        print(f"行距: {para.paragraph_format.line_spacing}")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}, 斜体={run.font.italic}")

print("\n三、检查一级标题样式")
print("-"*80)
for para in doc.paragraphs:
    text = para.text.strip()
    if re.match(r'^\d+\.\s', text):
        print(f"\n内容: '{text[:60]}'")
        print(f"段落样式: {para.style.name}")
        print(f"对齐方式: {para.alignment}")
        for i, run in enumerate(para.runs):
            print(f"  Run{i}: 文本='{run.text[:20]}', 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")