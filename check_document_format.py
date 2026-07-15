from docx import Document
from docx.shared import Pt
import re

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("文档格式全面检查报告")
print("="*70)

issues = []
total_paragraphs = 0
title_paragraphs = 0

print("\n一、标题格式检查")
print("-"*70)

title_style_expected = {
    "title": {"font": "黑体", "size": Pt(18), "bold": True},
    "level1": {"font": "黑体", "size": Pt(14), "bold": True},
    "level2": {"font": "黑体", "size": Pt(12), "bold": True},
    "level3": {"font": "黑体", "size": Pt(12), "bold": False},
}

for para in doc.paragraphs:
    total_paragraphs += 1
    text = para.text.strip()
    if not text:
        continue
    
    title_type = None
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        title_type = "title"
    elif re.match(r'^\d+\.\d+\.\d+', text):
        title_type = "level3"
    elif re.match(r'^\d+\.\d+', text):
        title_type = "level2"
    elif re.match(r'^\d+\.', text):
        title_type = "level1"
    
    if title_type:
        title_paragraphs += 1
        expected = title_style_expected[title_type]
        
        if not para.runs:
            issues.append(f"❌ [{title_type}] '{text[:50]}' - 无run对象")
            continue
        
        run = para.runs[0]
        
        font_name = run.font.name
        font_size = run.font.size
        font_bold = run.bold
        
        font_ok = font_name == "黑体" or font_name == "SimHei"
        size_ok = font_size == expected["size"]
        bold_ok = font_bold == expected["bold"]
        
        if font_ok and size_ok and bold_ok:
            print(f"✅ [{title_type}] '{text[:60]}'")
        else:
            issues.append(f"❌ [{title_type}] '{text[:60]}'")
            if not font_ok:
                issues.append(f"   ├─ 字体错误: 期望'{expected['font']}'，实际'{font_name}'")
            if not size_ok:
                issues.append(f"   ├─ 字号错误: 期望{expected['size'].pt}pt，实际{font_size.pt if font_size else 'None'}pt")
            if not bold_ok:
                issues.append(f"   └─ 加粗错误: 期望{expected['bold']}，实际{font_bold}")

print("\n二、正文格式检查")
print("-"*70)

for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        continue
    if re.match(r'^\d+\.\d+\.\d+', text):
        continue
    if re.match(r'^\d+\.\d+', text):
        continue
    if re.match(r'^\d+\.', text):
        continue
    
    if para.runs:
        run = para.runs[0]
        font_name = run.font.name
        font_bold = run.bold
        
        if font_bold:
            issues.append(f"⚠️ [正文] '{text[:60]}' - 正文段落被意外加粗")
        
        if font_name == "黑体" or font_name == "SimHei":
            issues.append(f"⚠️ [正文] '{text[:60]}' - 正文段落使用黑体，应为宋体")

print("\n三、表格内容格式检查")
print("-"*70)

for table_idx, table in enumerate(doc.tables):
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                text = para.text.strip()
                if not text:
                    continue
                
                if para.runs:
                    run = para.runs[0]
                    font_bold = run.bold
                    if font_bold:
                        issues.append(f"⚠️ [表格{table_idx+1}] '{text[:40]}' - 表格内容被加粗")

print("\n四、编号格式一致性检查")
print("-"*70)

for para in doc.paragraphs:
    text = para.text
    
    match = re.match(r'^(\d+)\.\s+', text)
    if match:
        number = match.group(1)
        after_dot = text[len(number)+1]
        if after_dot != ' ':
            issues.append(f"❌ [编号格式] '{text[:40]}' - 编号后缺少空格")
    
    match2 = re.match(r'^(\d+\.\d+)(\S)', text)
    if match2:
        number_part = match2.group(1)
        after_number = match2.group(2)
        if after_number != ' ':
            issues.append(f"❌ [编号格式] '{text[:40]}' - 二级编号后缺少空格")

print("\n" + "="*70)
print("检查结果汇总")
print("="*70)
print(f"总段落数: {total_paragraphs}")
print(f"标题段落数: {title_paragraphs}")
print(f"发现问题数: {len(issues)}")

if issues:
    print("\n发现的问题:")
    for issue in issues:
        print(f"  {issue}")
else:
    print("\n✅ 未发现格式问题，文档格式一致！")