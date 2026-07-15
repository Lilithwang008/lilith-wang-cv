import docx

doc = docx.Document(r'C:\Users\lilit\Downloads\《焚天琴》.docx')

print("=== 《焚天琴》故事内容 ===")
print()

for i, paragraph in enumerate(doc.paragraphs):
    if paragraph.text.strip():
        print(f"段落{i+1}: {paragraph.text}")
        print()

print("\n=== 表格内容 ===")
for table in doc.tables:
    for row in table.rows:
        cells = [cell.text.strip() for cell in row.cells]
        print(" | ".join(cells))