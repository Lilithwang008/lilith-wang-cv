from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\论文_转换版.docx"
doc = Document(docx_path)

print("文档段落内容（前30个）：")
for i, para in enumerate(doc.paragraphs[:30], 1):
    text = para.text
    text_display = text[:80] if len(text) > 80 else text
    print(f"{i:2d}. [{repr(text_display)}]")
    if para.runs:
        run = para.runs[0]
        print(f"   字体: {run.font.name}, 字号: {run.font.size}, 加粗: {run.bold}")
    print()

print("\n表格数量:", len(doc.tables))
if doc.tables:
    table = doc.tables[0]
    print("表格行数:", len(table.rows))
    print("表格列数:", len(table.columns))