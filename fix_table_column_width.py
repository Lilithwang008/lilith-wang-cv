from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复表格列宽")
print("="*60)

if len(doc.tables) > 0:
    table = doc.tables[0]
    print(f"当前表格: {len(table.rows)}行 x {len(table.columns)}列")
    
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    
    tblW = tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW = OxmlElement('w:tblW')
        tblW.set(qn('w:w'), '5000')
        tblW.set(qn('w:type'), 'dxa')
        tblPr.append(tblW)
    else:
        tblW.set(qn('w:w'), '5000')
        tblW.set(qn('w:type'), 'dxa')
    
    col_widths = [600, 1400, 1800, 800]
    
    for col_idx, col in enumerate(table.columns):
        for cell in col.cells:
            tcPr = cell._tc.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._tc.append(tcPr)
            
            tcW = tcPr.find(qn('w:tcW'))
            if tcW is None:
                tcW = OxmlElement('w:tcW')
                tcPr.append(tcW)
            tcW.set(qn('w:w'), str(col_widths[col_idx]))
            tcW.set(qn('w:type'), 'dxa')
    
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                para.word_wrap = True
    
    print(f"  ✅ 设置表格列宽: {col_widths}")

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")