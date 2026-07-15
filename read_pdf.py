import PyPDF2

pdf_path = r'C:\Users\lilit\Downloads\Trae 学习资料\jimeng-2026-07-07-7103-焚天琴_素材清单.pdf'

with open(pdf_path, 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    num_pages = len(reader.pages)
    print(f"PDF 页数: {num_pages}")
    
    full_text = ""
    for i in range(num_pages):
        page = reader.pages[i]
        text = page.extract_text()
        if text:
            full_text += f"=== 第{i+1}页 ===\n"
            full_text += text + "\n\n"
    
    with open("materials.txt", "w", encoding="utf-8") as f:
        f.write(full_text)
    
    print("素材清单已保存到 materials.txt")
    print("前2000字预览:")
    print(full_text[:2000])