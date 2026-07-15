import os
import docx
from datetime import datetime

contract_path = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\学习资料94315\学习资料\有问题的劳动合同.docx"
output_dir = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\学习资料94315\学习资料"

doc = docx.Document(contract_path)
content = []
for i, para in enumerate(doc.paragraphs):
    if para.text.strip():
        content.append({"index": i, "text": para.text.strip()})

print("=== 原合同内容 ===")
for item in content:
    print(f"{item['index']}: {item['text']}")

issues = []

for item in content:
    text = item['text']
    
    if '自愿放弃' in text and '社会保险' in text:
        issues.append({
            "paragraph_index": item['index'],
            "severity": "severe",
            "issue_type": "免除法定责任",
            "description": "约定劳动者自愿放弃社会保险，违反法律强制性规定",
            "legal_basis": "《劳动法》第七十二条、《劳动合同法》第十七条",
            "suggestion": "删除该条款，明确约定用人单位依法为劳动者缴纳社会保险"
        })
    
    if '违约金' in text and ('培训' not in text and '保密' not in text):
        issues.append({
            "paragraph_index": item['index'],
            "severity": "severe",
            "issue_type": "违法约定违约金",
            "description": "除培训服务期和竞业限制外，约定其他情形支付违约金",
            "legal_basis": "《劳动合同法》第二十五条",
            "suggestion": "删除违法的违约金条款，仅保留培训服务期和竞业限制相关的违约金约定"
        })
    
    if '试用期' in text:
        if '无固定期限' in text and '试用期超过六个月' in text:
            issues.append({
                "paragraph_index": item['index'],
                "severity": "severe",
                "issue_type": "试用期过长",
                "description": "无固定期限劳动合同试用期超过6个月",
                "legal_basis": "《劳动合同法》第十九条",
                "suggestion": "无固定期限劳动合同试用期不得超过6个月"
            })
        if '三年以上' in text and '试用期超过六个月' in text:
            issues.append({
                "paragraph_index": item['index'],
                "severity": "severe",
                "issue_type": "试用期过长",
                "description": "三年以上固定期限劳动合同试用期超过6个月",
                "legal_basis": "《劳动合同法》第十九条",
                "suggestion": "三年以上固定期限劳动合同试用期不得超过6个月"
            })
        if '一年以上不满三年' in text and '试用期超过二个月' in text:
            issues.append({
                "paragraph_index": item['index'],
                "severity": "severe",
                "issue_type": "试用期过长",
                "description": "一年以上不满三年劳动合同试用期超过2个月",
                "legal_basis": "《劳动合同法》第十九条",
                "suggestion": "一年以上不满三年劳动合同试用期不得超过2个月"
            })
        if '不满一年' in text and '试用期超过一个月' in text:
            issues.append({
                "paragraph_index": item['index'],
                "severity": "severe",
                "issue_type": "试用期过长",
                "description": "不满一年劳动合同试用期超过1个月",
                "legal_basis": "《劳动合同法》第十九条",
                "suggestion": "不满一年劳动合同试用期不得超过1个月"
            })
    
    if '试用期工资' in text or '试用期' in text and '工资' in text:
        if '低于' in text and '百分之八十' not in text:
            issues.append({
                "paragraph_index": item['index'],
                "severity": "moderate",
                "issue_type": "试用期工资过低",
                "description": "试用期工资低于同岗位正式工资的80%",
                "legal_basis": "《劳动合同法》第二十条",
                "suggestion": "试用期工资不得低于同岗位正式工资的80%"
            })
    
    if '加班' in text and '无报酬' in text:
        issues.append({
            "paragraph_index": item['index'],
            "severity": "severe",
            "issue_type": "免除加班报酬",
            "description": "约定加班无报酬或自愿加班",
            "legal_basis": "《劳动法》第四十四条",
            "suggestion": "明确约定加班报酬标准：工作日150%、休息日200%、法定节假日300%"
        })
    
    if '随时解除' in text and '无需' in text and '通知' in text:
        issues.append({
            "paragraph_index": item['index'],
            "severity": "severe",
            "issue_type": "违法解除合同",
            "description": "约定用人单位可随时解除合同无需通知",
            "legal_basis": "《劳动合同法》第三十九、四十条",
            "suggestion": "明确约定用人单位解除合同需依法提前通知或支付代通知金"
        })
    
    if '押金' in text or '保证金' in text:
        issues.append({
            "paragraph_index": item['index'],
            "severity": "severe",
            "issue_type": "违法收取财物",
            "description": "约定向劳动者收取押金或保证金",
            "legal_basis": "《劳动合同法》第九条",
            "suggestion": "删除该条款，用人单位不得向劳动者收取任何财物"
        })

print("\n=== 发现的问题 ===")
for issue in issues:
    severity_map = {"severe": "🔴严重违法", "moderate": "🟠中等违法", "minor": "🟡轻微违法"}
    print(f"{severity_map[issue['severity']]} - {issue['issue_type']}")
    print(f"  描述: {issue['description']}")
    print(f"  法条: {issue['legal_basis']}")
    print(f"  建议: {issue['suggestion']}")
    print()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
label_dir = os.path.join(output_dir, f"01_问题标注_{timestamp}")
os.makedirs(label_dir, exist_ok=True)

label_doc = docx.Document(contract_path)
for issue in issues:
    for i, para in enumerate(label_doc.paragraphs):
        if i == issue['paragraph_index']:
            run = para.add_run(f"\n【{issue['issue_type']}】{issue['description']}\n法条依据: {issue['legal_basis']}\n修改建议: {issue['suggestion']}")
            run.font.color.rgb = docx.shared.RGBColor(255, 0, 0)
            run.font.bold = True

label_path = os.path.join(label_dir, f"有问题的劳动合同_标注版_{timestamp}.docx")
label_doc.save(label_path)
print(f"标注版合同已保存: {label_path}")

summary = f"劳动合同审核报告\n生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
summary += f"共发现 {len(issues)} 个问题:\n"
summary += f"  - 严重违法: {sum(1 for i in issues if i['severity'] == 'severe')} 个\n"
summary += f"  - 中等违法: {sum(1 for i in issues if i['severity'] == 'moderate')} 个\n"
summary += f"  - 轻微违法: {sum(1 for i in issues if i['severity'] == 'minor')} 个\n\n"
summary += "问题详情:\n"
for issue in issues:
    severity_map = {"severe": "严重违法", "moderate": "中等违法", "minor": "轻微违法"}
    summary += f"\n【{severity_map[issue['severity']]}】{issue['issue_type']}\n"
    summary += f"  描述: {issue['description']}\n"
    summary += f"  法条: {issue['legal_basis']}\n"
    summary += f"  建议: {issue['suggestion']}\n"

summary_path = os.path.join(label_dir, "有问题的劳动合同_标注摘要.txt")
with open(summary_path, 'w', encoding='utf-8') as f:
    f.write(summary)
print(f"标注摘要已保存: {summary_path}")

revise_dir = os.path.join(output_dir, f"02_合同修订_{timestamp}")
os.makedirs(revise_dir, exist_ok=True)

revise_doc = docx.Document()
style = revise_doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = docx.shared.Pt(11)
style.paragraph_format.line_spacing = 1.5

sections = [
    {
        "title": "劳动合同",
        "content": ""
    },
    {
        "title": "甲方（用人单位）",
        "content": "名称：_________________________\n住所：_________________________\n法定代表人：____________________\n联系电话：______________________"
    },
    {
        "title": "乙方（劳动者）",
        "content": "姓名：_________________________\n身份证号：______________________\n住址：_________________________\n联系电话：______________________"
    },
    {
        "title": "第一条 劳动合同期限",
        "content": "本合同为【固定期限/无固定期限/以完成一定工作任务为期限】劳动合同。\n\n固定期限：自______年____月____日起至______年____月____日止。\n试用期：自______年____月____日起至______年____月____日止（试用期包含在合同期限内）。\n\n【法律依据：《劳动合同法》第十九条】\n- 劳动合同期限三个月以上不满一年的，试用期不得超过一个月；\n- 劳动合同期限一年以上不满三年的，试用期不得超过二个月；\n- 三年以上固定期限和无固定期限的劳动合同，试用期不得超过六个月。"
    },
    {
        "title": "第二条 工作内容和工作地点",
        "content": "1. 乙方同意在甲方______部门，从事______岗位（工种）工作。\n2. 工作地点：_________________________\n3. 甲方根据生产经营需要，可依法调整乙方的工作岗位和工作地点，乙方应服从合理安排。"
    },
    {
        "title": "第三条 工作时间和休息休假",
        "content": "1. 甲方实行______工时制度（标准工时/综合计算工时/不定时工时）。\n2. 标准工时：每日工作不超过8小时，每周工作不超过40小时，每周至少休息1天。\n3. 甲方因生产经营需要安排乙方加班的，应依法支付加班工资：\n   - 工作日加班：不低于工资的150%\n   - 休息日加班且不能安排补休：不低于工资的200%\n   - 法定节假日加班：不低于工资的300%\n4. 乙方依法享受法定节假日、带薪年休假、婚丧假、产假等假期。\n\n【法律依据：《劳动法》第四十四条】"
    },
    {
        "title": "第四条 劳动报酬",
        "content": "1. 乙方月工资为人民币______元（大写：____________________）。\n2. 试用期工资为______元/月，不得低于同岗位正式工资的80%，且不得低于当地最低工资标准。\n3. 工资支付周期：每月______日前以货币形式足额支付。\n4. 甲方依法代扣代缴个人所得税和社会保险个人缴纳部分。\n\n【法律依据：《劳动合同法》第二十条】"
    },
    {
        "title": "第五条 社会保险和福利待遇",
        "content": "1. 甲方依法为乙方缴纳社会保险（养老保险、医疗保险、失业保险、工伤保险、生育保险）。\n2. 乙方个人应缴纳的社会保险部分，由甲方从乙方工资中代扣代缴。\n3. 乙方依法享受各项社会保险待遇。\n\n【法律依据：《劳动法》第七十二条、《劳动合同法》第十七条】"
    },
    {
        "title": "第六条 劳动保护、劳动条件和职业危害防护",
        "content": "1. 甲方应提供符合国家规定的劳动安全卫生条件和必要的劳动防护用品。\n2. 甲方应对乙方进行劳动安全卫生教育和培训。\n3. 乙方从事接触职业病危害作业的，甲方应依法进行职业健康检查。\n4. 乙方在劳动过程中应严格遵守安全操作规程。"
    },
    {
        "title": "第七条 劳动纪律",
        "content": "1. 乙方应遵守甲方依法制定的规章制度。\n2. 乙方违反劳动纪律的，甲方可依法依规处理。"
    },
    {
        "title": "第八条 劳动合同的解除",
        "content": "【协商解除】\n1. 甲乙双方协商一致，可以解除劳动合同。\n\n【甲方解除】\n2. 乙方有下列情形之一的，甲方可解除劳动合同：\n   - 在试用期内被证明不符合录用条件的；\n   - 严重违反甲方规章制度的；\n   - 严重失职、营私舞弊，给甲方造成重大损害的；\n   - 同时与其他用人单位建立劳动关系，对完成甲方工作任务造成严重影响的；\n   - 被依法追究刑事责任的。\n3. 乙方有下列情形之一的，甲方提前30日以书面形式通知乙方或额外支付一个月工资后，可解除劳动合同：\n   - 患病或非因工负伤，医疗期满后不能从事原工作也不能从事另行安排的工作；\n   - 不能胜任工作，经培训或调整岗位仍不能胜任的；\n   - 劳动合同订立时所依据的客观情况发生重大变化，致使合同无法履行，经协商未能达成一致的。\n\n【乙方解除】\n4. 乙方提前30日以书面形式通知甲方，可以解除劳动合同。试用期内提前3日通知。\n5. 甲方有下列情形之一的，乙方可随时解除劳动合同：\n   - 未按照合同约定提供劳动保护或劳动条件的；\n   - 未及时足额支付劳动报酬的；\n   - 未依法缴纳社会保险的；\n   - 规章制度违反法律法规，损害劳动者权益的。\n\n【法律依据：《劳动合同法》第三十六至四十一条】"
    },
    {
        "title": "第九条 违约责任",
        "content": "1. 甲方违反本法规定解除或终止劳动合同的，应依照经济补偿标准的二倍向乙方支付赔偿金。\n2. 乙方违反服务期约定的，应按照约定向甲方支付违约金。违约金数额不得超过甲方提供的培训费用。\n3. 乙方违反竞业限制约定的，应按照约定向甲方支付违约金。\n\n【法律依据：《劳动合同法》第二十五条】\n除上述情形外，用人单位不得与劳动者约定由劳动者承担违约金。"
    },
    {
        "title": "第十条 其他事项",
        "content": "1. 本合同未尽事宜，按国家法律法规执行。\n2. 本合同一式两份，甲乙双方各执一份，具有同等法律效力。\n3. 本合同自双方签字盖章之日起生效。"
    },
    {
        "title": "甲方（盖章）",
        "content": "法定代表人或授权代表（签字）：________\n日期：______年____月____日"
    },
    {
        "title": "乙方（签字）",
        "content": "日期：______年____月____日"
    }
]

for sec in sections:
    if sec["title"]:
        p = revise_doc.add_paragraph()
        run = p.add_run(sec["title"])
        run.font.name = '微软雅黑'
        run.font.size = docx.shared.Pt(12)
        run.font.bold = True
        run.font.color.rgb = docx.shared.RGBColor(0, 70, 130)
    if sec["content"]:
        p2 = revise_doc.add_paragraph(sec["content"])
        p2.font.name = '微软雅黑'
        p2.font.size = docx.shared.Pt(11)
        p2.paragraph_format.first_line_indent = docx.shared.Cm(0.74)

revise_path = os.path.join(revise_dir, "劳动合同_修订版_v1.docx")
revise_doc.save(revise_path)
print(f"修订版合同已保存: {revise_path}")

print("\n=== 审核完成 ===")
print(f"问题标注版: {label_path}")
print(f"标注摘要: {summary_path}")
print(f"修订版合同: {revise_path}")