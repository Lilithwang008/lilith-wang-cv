from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复表格边框")
print("="*60)

if len(doc.tables) > 0:
    table = doc.tables[0]
    
    print("\n一、设置表格边框")
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    
    tblBorders = OxmlElement('w:tblBorders')
    
    borders = ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']
    for border_name in borders:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), '000000')
        tblBorders.append(border)
    
    tblPr.append(tblBorders)
    print("  ✅ 设置表格边框")
    
    print("\n二、统一表格单元格格式")
    for row_idx, row in enumerate(table.rows):
        for col_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._tc.append(tcPr)
            
            vAlign = tcPr.find(qn('w:vAlign'))
            if vAlign is None:
                vAlign = OxmlElement('w:vAlign')
                vAlign.set(qn('w:val'), 'center')
                tcPr.append(vAlign)
            else:
                vAlign.set(qn('w:val'), 'center')
            
            for para in cell.paragraphs:
                para.alignment = 1
                for run in para.runs:
                    if row_idx == 0:
                        run.font.name = "黑体"
                        run._element.rPr.rFonts.set(qn('w:eastAsia'), "黑体")
                        run.font.size = Pt(10.5)
                        run.bold = True
                    else:
                        run.font.name = "宋体"
                        run._element.rPr.rFonts.set(qn('w:eastAsia'), "宋体")
                        run.font.size = Pt(10.5)
                        run.bold = False
    
    print("  ✅ 统一表格单元格格式")
    
    print("\n三、设置表格居中")
    table.alignment = 1
    print("  ✅ 设置表格居中")

doc.save(docx_path)
print(f"\n修复完成！")
print(f"\n文档已保存: {docx_path}")