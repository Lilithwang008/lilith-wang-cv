from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*70)
print("检查表格格式")
print("="*70)

if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    print("\n表格属性:")
    print(f"  对齐: {table.alignment}")
    
    print("\n单元格内容:")
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cells.append(cell.text.strip())
        print(f"  行{row_idx+1}: {cells}")
    
    print("\n表格边框:")
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is not None:
        tblBorders = tblPr.find(qn('w:tblBorders'))
        if tblBorders is not None:
            for border in tblBorders:
                print(f"  {border.tag}: val={border.get(qn('w:val'))}, sz={border.get(qn('w:sz'))}")
    
    print("\n单元格对齐:")
    for row_idx, row in enumerate(table.rows):
        for col_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get(qn('w:tcPr'))
            if tcPr is not None:
                vAlign = tcPr.find(qn('w:vAlign'))
                print(f"  单元格({row_idx+1},{col_idx+1}): 垂直对齐={vAlign.get(qn('w:val')) if vAlign is not None else '默认'}")
    
    print("\n所有单元格格式:")
    for row_idx, row in enumerate(table.rows):
        for col_idx, cell in enumerate(row.cells):
            for para in cell.paragraphs:
                for run in para.runs:
                    print(f"  单元格({row_idx+1},{col_idx+1}): 文本='{run.text[:20]}...', 字体={run.font.name}, 字号={run.font.size}, 加粗={run.bold}")