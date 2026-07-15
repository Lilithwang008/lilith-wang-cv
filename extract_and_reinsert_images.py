from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import shutil

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("提取并重新插入图片")
print("="*60)

temp_dir = os.path.join(os.path.dirname(docx_path), "temp_images")
os.makedirs(temp_dir, exist_ok=True)

print("\n一、提取内嵌图片")
print("-"*60)
image_files = []
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_data = rel.target_part.blob
        image_ext = ".png"
        if "jpeg" in rel.target_ref.lower():
            image_ext = ".jpg"
        elif "gif" in rel.target_ref.lower():
            image_ext = ".gif"
        
        image_filename = os.path.basename(rel.target_ref).split('.')[0] + image_ext
        image_path = os.path.join(temp_dir, image_filename)
        
        with open(image_path, 'wb') as f:
            f.write(image_data)
        
        image_files.append(image_path)
        print(f"  ✅ 提取图片: {image_filename}")

print(f"\n  共提取 {len(image_files)} 张图片")

print("\n二、重新插入图片到文档")
print("-"*60)
for idx, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == "图1大数据专业课程思政育人体系":
        print(f"  在段落{idx+1}后插入图1")
        try:
            new_para = doc.add_paragraph()
            new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = new_para.add_run()
            if len(image_files) >= 1:
                run.add_picture(image_files[0], width=Inches(4.5))
            
            p_element = new_para._element
            next_para = doc.paragraphs[idx+1]._element
            next_para.addprevious(p_element)
            print(f"  ✅ 图1插入成功")
        except Exception as e:
            print(f"    ⚠️ 插入图1失败: {e}")
    
    elif text == "图2“数字强国战略”思政教育效果对比图":
        print(f"  在段落{idx+1}后插入图2")
        try:
            new_para = doc.add_paragraph()
            new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = new_para.add_run()
            if len(image_files) >= 2:
                run.add_picture(image_files[1], width=Inches(4.5))
            
            p_element = new_para._element
            next_para = doc.paragraphs[idx+1]._element
            next_para.addprevious(p_element)
            print(f"  ✅ 图2插入成功")
        except Exception as e:
            print(f"    ⚠️ 插入图2失败: {e}")

doc.save(docx_path)

shutil.rmtree(temp_dir, ignore_errors=True)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")