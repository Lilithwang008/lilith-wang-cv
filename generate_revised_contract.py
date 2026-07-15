import os
import docx
from datetime import datetime

output_dir = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\学习资料94315\学习资料"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

revise_dir = os.path.join(output_dir, f"02_合同修订_{timestamp}")
os.makedirs(revise_dir, exist_ok=True)

revise_doc = docx.Document()

style = revise_doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = docx.shared.Pt(11)
style.paragraph_format.line_spacing = 1.5

revise_doc.add_heading('劳动合同', 0)

revise_doc.add_heading('甲方（用人单位）', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('名称：_________________________\n住所：_________________________\n法定代表人：____________________\n联系电话：______________________')
run.font.name = '微软雅黑'

revise_doc.add_heading('乙方（劳动者）', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('姓名：_________________________\n身份证号：______________________\n住址：_________________________\n联系电话：______________________')
run.font.name = '微软雅黑'

revise_doc.add_heading('第一条 劳动合同期限', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('本合同为【固定期限/无固定期限/以完成一定工作任务为期限】劳动合同。\n\n固定期限：自______年____月____日起至______年____月____日止。\n试用期：自______年____月____日起至______年____月____日止（试用期包含在合同期限内）。\n\n【法律依据：《劳动合同法》第十九条】\n- 劳动合同期限三个月以上不满一年的，试用期不得超过一个月；\n- 劳动合同期限一年以上不满三年的，试用期不得超过二个月；\n- 三年以上固定期限和无固定期限的劳动合同，试用期不得超过六个月。')
run.font.name = '微软雅黑'

revise_doc.add_heading('第二条 工作内容和工作地点', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 乙方同意在甲方______部门，从事______岗位（工种）工作。\n2. 工作地点：_________________________\n3. 甲方根据生产经营需要，可依法调整乙方的工作岗位和工作地点，乙方应服从合理安排。')
run.font.name = '微软雅黑'

revise_doc.add_heading('第三条 工作时间和休息休假', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 甲方实行______工时制度（标准工时/综合计算工时/不定时工时）。\n2. 标准工时：每日工作不超过8小时，每周工作不超过40小时，每周至少休息1天。\n3. 甲方因生产经营需要安排乙方加班的，应依法支付加班工资：\n   - 工作日加班：不低于工资的150%\n   - 休息日加班且不能安排补休：不低于工资的200%\n   - 法定节假日加班：不低于工资的300%\n4. 乙方依法享受法定节假日、带薪年休假、婚丧假、产假等假期。\n\n【法律依据：《劳动法》第四十四条】')
run.font.name = '微软雅黑'

revise_doc.add_heading('第四条 劳动报酬', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 乙方月工资为人民币______元（大写：____________________）。\n2. 试用期工资为______元/月，不得低于同岗位正式工资的80%，且不得低于当地最低工资标准。\n3. 工资支付周期：每月______日前以货币形式足额支付。\n4. 甲方依法代扣代缴个人所得税和社会保险个人缴纳部分。\n\n【法律依据：《劳动合同法》第二十条】')
run.font.name = '微软雅黑'

revise_doc.add_heading('第五条 社会保险和福利待遇', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 甲方依法为乙方缴纳社会保险（养老保险、医疗保险、失业保险、工伤保险、生育保险）。\n2. 乙方个人应缴纳的社会保险部分，由甲方从乙方工资中代扣代缴。\n3. 乙方依法享受各项社会保险待遇。\n\n【法律依据：《劳动法》第七十二条、《劳动合同法》第十七条】')
run.font.name = '微软雅黑'

revise_doc.add_heading('第六条 劳动保护、劳动条件和职业危害防护', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 甲方应提供符合国家规定的劳动安全卫生条件和必要的劳动防护用品。\n2. 甲方应对乙方进行劳动安全卫生教育和培训。\n3. 乙方从事接触职业病危害作业的，甲方应依法进行职业健康检查。\n4. 乙方在劳动过程中应严格遵守安全操作规程。')
run.font.name = '微软雅黑'

revise_doc.add_heading('第七条 劳动纪律', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 乙方应遵守甲方依法制定的规章制度。\n2. 乙方违反劳动纪律的，甲方可依法依规处理。')
run.font.name = '微软雅黑'

revise_doc.add_heading('第八条 劳动合同的解除', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('【协商解除】\n1. 甲乙双方协商一致，可以解除劳动合同。\n\n【甲方解除】\n2. 乙方有下列情形之一的，甲方可解除劳动合同：\n   - 在试用期内被证明不符合录用条件的；\n   - 严重违反甲方规章制度的；\n   - 严重失职、营私舞弊，给甲方造成重大损害的；\n   - 同时与其他用人单位建立劳动关系，对完成甲方工作任务造成严重影响的；\n   - 被依法追究刑事责任的。\n3. 乙方有下列情形之一的，甲方提前30日以书面形式通知乙方或额外支付一个月工资后，可解除劳动合同：\n   - 患病或非因工负伤，医疗期满后不能从事原工作也不能从事另行安排的工作；\n   - 不能胜任工作，经培训或调整岗位仍不能胜任的；\n   - 劳动合同订立时所依据的客观情况发生重大变化，致使合同无法履行，经协商未能达成一致的。\n\n【乙方解除】\n4. 乙方提前30日以书面形式通知甲方，可以解除劳动合同。试用期内提前3日通知。\n5. 甲方有下列情形之一的，乙方可随时解除劳动合同：\n   - 未按照合同约定提供劳动保护或劳动条件的；\n   - 未及时足额支付劳动报酬的；\n   - 未依法缴纳社会保险的；\n   - 规章制度违反法律法规，损害劳动者权益的。\n\n【法律依据：《劳动合同法》第三十六至四十一条】')
run.font.name = '微软雅黑'

revise_doc.add_heading('第九条 违约责任', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 甲方违反本法规定解除或终止劳动合同的，应依照经济补偿标准的二倍向乙方支付赔偿金。\n2. 乙方违反服务期约定的，应按照约定向甲方支付违约金。违约金数额不得超过甲方提供的培训费用。\n3. 乙方违反竞业限制约定的，应按照约定向甲方支付违约金。竞业限制期限不得超过二年。\n\n【法律依据：《劳动合同法》第二十五条】\n除上述情形外，用人单位不得与劳动者约定由劳动者承担违约金。')
run.font.name = '微软雅黑'

revise_doc.add_heading('第十条 其他事项', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('1. 本合同未尽事宜，按国家法律法规执行。\n2. 本合同一式两份，甲乙双方各执一份，具有同等法律效力。\n3. 本合同自双方签字盖章之日起生效。')
run.font.name = '微软雅黑'

revise_doc.add_heading('甲方（盖章）', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('法定代表人或授权代表（签字）：________\n日期：______年____月____日')
run.font.name = '微软雅黑'

revise_doc.add_heading('乙方（签字）', level=1)
p = revise_doc.add_paragraph()
run = p.add_run('日期：______年____月____日')
run.font.name = '微软雅黑'

revise_path = os.path.join(revise_dir, "劳动合同_修订版_v1.docx")
revise_doc.save(revise_path)
print(f"修订版合同已保存: {revise_path}")