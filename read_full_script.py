from docx import Document

docx_path = r"C:\Users\lilit\Downloads\《焚天琴》.docx"
doc = Document(docx_path)

output_file = r"C:\Users\lilit\Downloads\Trae 学习资料\焚天琴_剧本.txt"

with open(output_file, 'w', encoding='utf-8') as f:
    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            f.write(text + '\n')

print(f"剧本已保存到: {output_file}")