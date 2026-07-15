import pandas as pd
import re
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

invalid_names = ['总计', '合计', '统计', '部门', '人数', '姓名', '电话', '入职', '加班', '信息']

def parse_employee_info(text):
    if pd.isna(text):
        return '', '', ''
    
    text = str(text).strip()
    
    phone_pattern = re.compile(r'1[3-9]\d{9}')
    dept_pattern = re.compile(r'(运营部|销售部|市场部|技术部|财务部|人事部|研发部|行政部|客服部|生产部)')
    
    phones = phone_pattern.findall(text)
    depts = dept_pattern.findall(text)
    
    dept = depts[0] if depts else ''
    phone = phones[0] if phones else ''
    phone = str(phone) if phone else ''
    
    if not dept:
        dept_keywords = ['运营', '销售', '市场', '技术', '财务', '人事', '研发', '行政', '客服', '生产']
        for keyword in dept_keywords:
            if keyword in text:
                dept = keyword + '部'
                break
    
    separated_patterns = [
        r'([\u4e00-\u9fa5]{2,4})\s*[\\/，,｜|·\-－]\s*([\u4e00-\u9fa5]+部)\s*[\\/，,｜|·\-－]\s*(1[3-9]\d{9})?',
        r'([\u4e00-\u9fa5]{2,4})\s+([\u4e00-\u9fa5]+部)\s+(1[3-9]\d{9})?',
        r'([\u4e00-\u9fa5]+部)\s*的\s*([\u4e00-\u9fa5]{2,4})',
        r'([\u4e00-\u9fa5]{2,4})\s*，\s*([\u4e00-\u9fa5]+部)',
    ]
    
    name = ''
    for pattern in separated_patterns:
        match = re.match(pattern, text)
        if match:
            if dept in match.group(1):
                name = match.group(2)
                if not dept:
                    dept = match.group(1)
            else:
                name = match.group(1)
                if not dept:
                    dept = match.group(2)
            if name and name not in invalid_names:
                break
    
    if not name:
        name_pattern = re.compile(r'[\u4e00-\u9fa5]{2,4}')
        names = name_pattern.findall(text)
        for n in names:
            if n not in invalid_names and n not in ['运营部', '销售部', '市场部', '技术部', '财务部', '人事部', '研发部', '行政部', '客服部', '生产部']:
                name = n
                break
    
    if name.endswith('的'):
        name = name[:-1]
    
    return name, dept, phone

def parse_date(text):
    if pd.isna(text):
        return ''
    
    text = str(text).strip()
    
    date_patterns = [
        r'(\d{4})[\-/\.年](\d{1,2})[\-/\.月](\d{1,2})日?',
        r'(\d{4})年(\d{1,2})月(\d{1,2})日?',
    ]
    
    for pattern in date_patterns:
        match = re.match(pattern, text)
        if match:
            year = match.group(1)
            month = match.group(2).zfill(2)
            day = match.group(3).zfill(2)
            return f"{year}-{month}-{day}"
    
    return ''

def parse_overtime(text):
    if pd.isna(text):
        return None
    
    text = str(text).strip()
    
    if text in ['无', '0', '', 'None', 'nan']:
        return 0
    
    num_pattern = re.compile(r'(\d+\.?\d*)')
    match = num_pattern.search(text)
    if match:
        try:
            return float(match.group(1))
        except:
            return None
    
    return None

def format_workbook(wb):
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    header_font = Font(name='黑体', size=10.5, bold=True)
    content_font = Font(name='宋体', size=10.5)
    center_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    red_fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    orange_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        max_row = ws.max_row
        max_col = ws.max_column
        
        for row in range(1, max_row + 1):
            for col in range(1, max_col + 1):
                cell = ws.cell(row=row, column=col)
                cell.border = thin_border
                cell.alignment = center_alignment
                if row == 1:
                    cell.font = header_font
                else:
                    cell.font = content_font
        
        if sheet_name in ['各区数据看板', '各部门数据看板']:
            for row in range(2, max_row + 1):
                avg_cell = ws.cell(row=row, column=3)
                if avg_cell.value:
                    avg_cell.value = round(avg_cell.value, 2)
                    avg_cell.number_format = '0.00'
        
        if sheet_name == '高危加班预警':
            ws.conditional_formatting.add(
                f'A2:F{max_row}',
                FormulaRule(formula=['$F2>=30'], fill=red_fill)
            )
            ws.conditional_formatting.add(
                f'A2:F{max_row}',
                FormulaRule(formula=['$F2>=20', '$F2<30'], fill=orange_fill)
            )
        
        for col in range(1, max_col + 1):
            col_letter = ws.cell(row=1, column=col).column_letter
            ws.column_dimensions[col_letter].width = 15
        
        ws.freeze_panes = 'A2'

def main():
    folder_path = r'C:\Users\lilit\Downloads\Trae 学习资料\学习资料165351\学习资料\源数据'
    output_path = r'C:\Users\lilit\Documents\trae_projects\AI Learning\考勤数据总表.xlsx'
    
    all_data = []
    
    for filename in os.listdir(folder_path):
        if filename.endswith('.xlsx'):
            region = filename.replace('考勤统计.xlsx', '')
            file_path = os.path.join(folder_path, filename)
            
            df = pd.read_excel(file_path)
            
            for _, row in df.iterrows():
                info = row.iloc[0] if len(row) > 0 else ''
                date = row.iloc[1] if len(row) > 1 else ''
                overtime = row.iloc[2] if len(row) > 2 else ''
                
                name, dept, phone = parse_employee_info(info)
                formatted_date = parse_date(date)
                formatted_overtime = parse_overtime(overtime)
                
                if name and name not in invalid_names:
                    all_data.append({
                        '所属大区': region,
                        '姓名': name,
                        '部门': dept,
                        '手机号': phone,
                        '日期': formatted_date,
                        '加班时长': formatted_overtime
                    })
    
    combined_df = pd.DataFrame(all_data)
    
    combined_df = combined_df.dropna(subset=['姓名', '日期', '加班时长'], how='all')
    combined_df = combined_df[combined_df['姓名'] != '']
    
    combined_df['手机号'] = combined_df['手机号'].astype(str)
    combined_df['手机号'] = combined_df['手机号'].str.replace('.0', '', regex=False)
    combined_df['手机号'] = combined_df['手机号'].str.replace('nan', '', regex=False)
    
    combined_df = combined_df.sort_values(by=['所属大区', '部门', '姓名'])
    
    high_risk_df = combined_df[combined_df['加班时长'] >= 20].copy()
    high_risk_df = high_risk_df.sort_values(by='加班时长', ascending=False)
    
    region_pivot = combined_df.pivot_table(
        index='所属大区',
        values='加班时长',
        aggfunc=['count', 'mean']
    )
    region_pivot.columns = ['人数', '平均加班时长']
    region_pivot = region_pivot.reset_index()
    
    dept_pivot = combined_df.pivot_table(
        index='部门',
        values='加班时长',
        aggfunc=['count', 'mean']
    )
    dept_pivot.columns = ['人数', '平均加班时长']
    dept_pivot = dept_pivot.reset_index()
    dept_pivot = dept_pivot.dropna(subset=['部门'])
    dept_pivot = dept_pivot[dept_pivot['部门'] != '']
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        combined_df.to_excel(writer, sheet_name='全国数据清洗后汇总表', index=False)
        high_risk_df.to_excel(writer, sheet_name='高危加班预警', index=False)
        region_pivot.to_excel(writer, sheet_name='各区数据看板', index=False)
        dept_pivot.to_excel(writer, sheet_name='各部门数据看板', index=False)
    
    wb = load_workbook(output_path)
    
    for sheet_name in ['全国数据清洗后汇总表', '高危加班预警']:
        ws = wb[sheet_name]
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=4)
            cell.number_format = '@'
            if cell.value and str(cell.value) != 'nan':
                cell.value = str(int(float(cell.value))) if isinstance(cell.value, float) else str(cell.value)
            else:
                cell.value = ''
    
    format_workbook(wb)
    wb.save(output_path)
    
    print(f"处理完成！共处理 {len(combined_df)} 条记录")
    print(f"高危加班预警（≥20小时）：{len(high_risk_df)} 条")
    print(f"输出文件：{output_path}")

if __name__ == '__main__':
    main()