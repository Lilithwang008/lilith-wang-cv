from docx import Document

docx_path = r"C:\Users\lilit\Downloads\《焚天琴》.docx"
doc = Document(docx_path)

print("="*70)
print("剧本内容")
print("="*70)

for para in doc.paragraphs:
    text = para.text.strip()
    if text:
        print(text)
        print("-"*70)