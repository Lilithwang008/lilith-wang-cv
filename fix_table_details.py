from docx import Document

docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）_优化版_final.docx"
doc = Document(docx_path)

print("="*60)
print("修复表格细节")
print("="*60)

if len(doc.tables) > 0:
    table = doc.tables[0]
    
    print("\n一、删除重复的表头行")
    print("-"*60)
    if len(table.rows) >= 2:
        if table.cell(1, 0).text == "序号" and table.cell(1, 1).text == "":
            row_element = table.rows[1]._tr
            row_element.getparent().remove(row_element)
            print("  ✅ 删除重复表头行")
    
    print("\n二、修复表格内容")
    print("-"*60)
    if len(table.rows) >= 7:
        if table.cell(5, 1).text == "完全分布式ZooKeeper 集":
            table.cell(5, 1).text = "完全分布式ZooKeeper 集群"
            print("  ✅ 修复ZooKeeper内容")
    
    print("\n三、检查表格结构")
    print("-"*60)
    print(f"表格: {len(table.rows)}行 x {len(table.columns)}列")
    for row_idx, row in enumerate(table.rows):
        cells = []
        for cell in row.cells:
            cells.append(cell.text.strip())
        print(f"  行{row_idx+1}: {cells}")

doc.save(docx_path)
print(f"\n表格修复完成！")
print(f"\n文档已保存: {docx_path}")