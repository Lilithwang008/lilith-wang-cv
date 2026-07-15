import pandas as pd
import re
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows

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
            if name:
                break
    
    if not name:
        name_pattern = re.compile(r'[\u4e00-\u9fa5]{2,4}')
        names = name_pattern.findall(text)
        for n in names:
            if n not in ['运营部', '销售部', '市场部', '技术部', '财务部', '人事部', '研发部', '行政部', '客服部', '生产部']:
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

invalid_names = ['总计', '合计', '小计', '统计', '部门', '人数', '姓名', '电话', '入职', '加班', '信息', '汇总', '合计数']

def analyze_anomalies_from_raw():
    folder_path = r'C:\Users\lilit\Downloads\Trae 学习资料\学习资料165351\学习资料\源数据'
    all_data = []
    
    for filename in os.listdir(folder_path):
        if filename.endswith('.xlsx'):
            region = filename.replace('考勤统计.xlsx', '')
            file_path = os.path.join(folder_path, filename)
            
            df = pd.read_excel(file_path)
            
            for idx, row in df.iterrows():
                raw_info = row.iloc[0] if len(row) > 0 else ''
                raw_date = row.iloc[1] if len(row) > 1 else ''
                raw_overtime = row.iloc[2] if len(row) > 2 else ''
                
                if pd.isna(raw_info) and pd.isna(raw_date) and pd.isna(raw_overtime):
                    continue
                
                if pd.notna(raw_info):
                    raw_str = str(raw_info).strip()
                    if any(invalid in raw_str for invalid in invalid_names):
                        continue
                
                name, dept, phone = parse_employee_info(raw_info)
                
                if name in invalid_names:
                    continue
                
                formatted_date = parse_date(raw_date)
                formatted_overtime = parse_overtime(raw_overtime)
                
                all_data.append({
                    '所属大区': region,
                    '姓名': name,
                    '部门': dept,
                    '手机号': phone,
                    '日期': formatted_date,
                    '加班时长': formatted_overtime,
                    '原始信息': str(raw_info) if pd.notna(raw_info) else '',
                    '原始日期': str(raw_date) if pd.notna(raw_date) else '',
                    '原始加班': str(raw_overtime) if pd.notna(raw_overtime) else ''
                })
    
    return pd.DataFrame(all_data)

def detect_anomalies(df):
    anomalies = []
    
    phone_counts = df['手机号'].value_counts()
    
    for _, row in df.iterrows():
        anomaly_details = []
        anomaly_score = 0
        anomaly_categories = []
        
        if not row['姓名'] or len(str(row['姓名'])) < 2:
            anomaly_details.append('姓名信息缺失或异常')
            anomaly_score += 5
            anomaly_categories.append('信息缺失')
        
        if not row['部门']:
            anomaly_details.append('部门信息缺失')
            anomaly_score += 5
            anomaly_categories.append('信息缺失')
        
        if not row['手机号'] or len(str(row['手机号'])) != 11:
            anomaly_details.append('手机号缺失或格式异常')
            anomaly_score += 5
            anomaly_categories.append('信息缺失')
        
        if not row['日期']:
            anomaly_details.append('日期信息缺失')
            anomaly_score += 5
            anomaly_categories.append('信息缺失')
        else:
            import datetime
            try:
                date_val = datetime.datetime.strptime(row['日期'], '%Y-%m-%d')
                if date_val > datetime.datetime(2026, 7, 1):
                    anomaly_details.append('日期异常(未来日期)')
                    anomaly_score += 3
                    anomaly_categories.append('数据异常')
            except:
                pass
        
        if row['加班时长'] is None:
            anomaly_details.append('加班时长缺失')
            anomaly_score += 4
            anomaly_categories.append('信息缺失')
        elif row['加班时长'] == 0:
            anomaly_details.append('本月无加班记录')
            anomaly_score += 3
            anomaly_categories.append('绩效异常')
        elif row['加班时长'] >= 30:
            anomaly_details.append('加班时长过高(≥30小时)')
            anomaly_score += 4
            anomaly_categories.append('加班异常')
            if row['加班时长'] >= 35:
                anomaly_details.append('严重超负荷加班(≥35小时)')
                anomaly_score += 3
        
        if row['手机号'] and phone_counts.get(row['手机号'], 1) > 1:
            anomaly_details.append('手机号重复')
            anomaly_score += 3
            anomaly_categories.append('数据异常')
        
        if anomaly_details:
            anomaly_summary = '; '.join(anomaly_details)
            anomaly_category = ', '.join(set(anomaly_categories))
            
            if '严重超负荷加班' in anomaly_summary:
                priority = '紧急约谈'
            elif '加班时长过高' in anomaly_summary:
                priority = '重点关注'
            elif '缺失' in anomaly_summary:
                priority = '信息补全'
            elif '本月无加班记录' in anomaly_summary:
                priority = '绩效核查'
            else:
                priority = '一般关注'
            
            focus_points = []
            if '严重超负荷加班' in anomaly_summary:
                focus_points.append('了解工作负荷是否合理')
                focus_points.append('评估健康风险，建议调休')
                focus_points.append('讨论减负方案')
                focus_points.append('确认工作分配均衡性')
            if '加班时长过高' in anomaly_summary and '严重超负荷' not in anomaly_summary:
                focus_points.append('了解加班原因')
                focus_points.append('评估工作效率')
                focus_points.append('讨论是否需要资源支持')
            if '姓名信息缺失' in anomaly_summary:
                focus_points.append('核实员工真实姓名')
                focus_points.append('确认身份信息准确性')
            if '部门信息缺失' in anomaly_summary:
                focus_points.append('确认所属部门')
                focus_points.append('核实组织架构')
            if '手机号缺失' in anomaly_summary:
                focus_points.append('补全联系方式')
                focus_points.append('确认紧急联络方式')
            if '日期信息缺失' in anomaly_summary:
                focus_points.append('核实入职日期')
                focus_points.append('确认考勤周期')
            if '加班时长缺失' in anomaly_summary:
                focus_points.append('核实加班记录')
                focus_points.append('确认考勤数据完整性')
            if '本月无加班记录' in anomaly_summary:
                focus_points.append('了解工作饱和度')
                focus_points.append('评估任务分配情况')
            if '手机号重复' in anomaly_summary:
                focus_points.append('核实手机号是否正确')
                focus_points.append('排查是否一人多号')
            
            if not focus_points:
                focus_points = ['了解具体情况', '提供必要支持']
            
            talk_focus = '；'.join([f'{i+1}.{p}' for i, p in enumerate(focus_points)])
            
            anomalies.append({
                '所属大区': row['所属大区'],
                '姓名': row['姓名'] if row['姓名'] else '(缺失)',
                '部门': row['部门'] if row['部门'] else '(缺失)',
                '手机号': row['手机号'] if row['手机号'] else '(缺失)',
                '日期': row['日期'] if row['日期'] else '(缺失)',
                '加班时长': row['加班时长'] if row['加班时长'] is not None else '(缺失)',
                '异常评分': anomaly_score,
                '异常分类': anomaly_category,
                '异常描述': anomaly_summary,
                '约谈优先级': priority,
                '约谈重点': talk_focus
            })
    
    return pd.DataFrame(anomalies)

def select_top10_with_diversity(region_anomalies):
    selected = pd.DataFrame()
    
    high_risk = region_anomalies[region_anomalies['约谈优先级'] == '紧急约谈']
    selected = pd.concat([selected, high_risk.head(3)])
    
    info_missing = region_anomalies[region_anomalies['异常分类'].str.contains('信息缺失')]
    info_missing = info_missing[~info_missing.index.isin(selected.index)]
    selected = pd.concat([selected, info_missing.head(3)])
    
    performance = region_anomalies[region_anomalies['异常分类'].str.contains('绩效异常')]
    performance = performance[~performance.index.isin(selected.index)]
    selected = pd.concat([selected, performance.head(2)])
    
    data_anomaly = region_anomalies[region_anomalies['异常分类'].str.contains('数据异常')]
    data_anomaly = data_anomaly[~data_anomaly.index.isin(selected.index)]
    selected = pd.concat([selected, data_anomaly.head(2)])
    
    remaining = region_anomalies[~region_anomalies.index.isin(selected.index)]
    remaining = remaining.sort_values('异常评分', ascending=False)
    selected = pd.concat([selected, remaining.head(10 - len(selected))])
    
    return selected.sort_values('异常评分', ascending=False).head(10)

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
    left_alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    red_fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    orange_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')
    yellow_fill = PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid')
    blue_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        max_row = ws.max_row
        max_col = ws.max_column
        
        for row in range(1, max_row + 1):
            for col in range(1, max_col + 1):
                cell = ws.cell(row=row, column=col)
                cell.border = thin_border
                if row == 1:
                    cell.font = header_font
                    cell.alignment = center_alignment
                else:
                    cell.font = content_font
                    if col in [9, 10, 11]:
                        cell.alignment = left_alignment
                    else:
                        cell.alignment = center_alignment
        
        if sheet_name == '异常人员汇总':
            for row in range(2, max_row + 1):
                priority = ws.cell(row=row, column=10).value
                if priority == '紧急约谈':
                    for col in range(1, max_col + 1):
                        ws.cell(row=row, column=col).fill = red_fill
                elif priority == '重点关注':
                    for col in range(1, max_col + 1):
                        ws.cell(row=row, column=col).fill = orange_fill
                elif priority == '信息补全':
                    for col in range(1, max_col + 1):
                        ws.cell(row=row, column=col).fill = yellow_fill
                elif priority == '绩效核查':
                    for col in range(1, max_col + 1):
                        ws.cell(row=row, column=col).fill = blue_fill
        
        col_widths = [10, 10, 10, 15, 12, 10, 10, 15, 35, 12, 60]
        for col in range(1, max_col + 1):
            col_letter = ws.cell(row=1, column=col).column_letter
            ws.column_dimensions[col_letter].width = col_widths[col-1] if col-1 < len(col_widths) else 15
        
        ws.freeze_panes = 'A2'

def main():
    output_path = r'C:\Users\lilit\Documents\trae_projects\AI Learning\异常人员分析表.xlsx'
    
    df_raw = analyze_anomalies_from_raw()
    
    anomaly_df = detect_anomalies(df_raw)
    
    regional_top10 = []
    for region in sorted(df_raw['所属大区'].unique()):
        region_anomalies = anomaly_df[anomaly_df['所属大区'] == region]
        top10 = select_top10_with_diversity(region_anomalies)
        regional_top10.append(top10)
    
    all_top10 = pd.concat(regional_top10, ignore_index=True)
    
    dept_summary = anomaly_df.groupby(['所属大区', '部门']).agg(
        异常人数=('姓名', 'count'),
        平均异常评分=('异常评分', 'mean'),
        最高加班时长=('加班时长', 'max'),
        最低加班时长=('加班时长', 'min')
    ).reset_index()
    
    dept_summary['平均异常评分'] = dept_summary['平均异常评分'].round(2)
    
    category_summary = anomaly_df.groupby(['所属大区', '异常分类']).agg(
        人数=('姓名', 'count')
    ).reset_index()
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        all_top10.to_excel(writer, sheet_name='异常人员汇总', index=False)
        anomaly_df.to_excel(writer, sheet_name='全部异常记录', index=False)
        dept_summary.to_excel(writer, sheet_name='部门异常汇总', index=False)
        category_summary.to_excel(writer, sheet_name='分类异常统计', index=False)
    
    wb_out = load_workbook(output_path)
    format_workbook(wb_out)
    wb_out.save(output_path)
    
    print(f"异常检测完成！")
    print(f"总异常人数: {len(anomaly_df)}")
    print(f"各区域Top10异常人数: {len(all_top10)}")
    print(f"输出文件: {output_path}")
    
    print("\n各区域异常人数统计:")
    for region in sorted(df_raw['所属大区'].unique()):
        count = len(anomaly_df[anomaly_df['所属大区'] == region])
        print(f"  {region}: {count}人")
    
    print("\n各区域Top10异常分类分布:")
    for region in sorted(df_raw['所属大区'].unique()):
        region_top10 = all_top10[all_top10['所属大区'] == region]
        if len(region_top10) > 0:
            dist = region_top10['异常分类'].value_counts().to_dict()
            print(f"  {region}: {dist}")

if __name__ == '__main__':
    main()