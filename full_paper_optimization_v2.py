from pdf2docx import Converter
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re

pdf_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究（20260628）.pdf"
docx_path = r"C:\Users\lilit\Downloads\Trae 学习资料\新工科背景下大数据专业核心课程的思政教育创新研究_优化版_final.docx"

print("="*60)
print("第1步：PDF转DOCX（保持原格式）")
print("="*60)
cv = Converter(pdf_path)
cv.convert(docx_path, start=0, end=None)
cv.close()
print(f"PDF已转换为DOCX: {docx_path}\n")

rewrite_rules = {
    "值得注意的是": "需要特别指出",
    "至关重要的是": "关键在于",
    "不可否认的是": "事实上",
    "毋庸置疑的是": "显然",
    "综上所述": "综合来看",
    "一言以蔽之": "简言之",
    "总而言之": "总体而言",
    "显而易见": "显然",
    "具有重要意义": "意义重大",
    "发挥重要作用": "作用显著",
    "起到关键作用": "至关重要",
    "具有深远影响": "影响深远",
    "在当今时代": "当前",
    "在新形势下": "新形势下",
    "随着时代的发展": "随着时代发展",
    "在数字化浪潮下": "数字化转型中",
    "本文旨在": "本文聚焦",
    "本研究试图": "本研究尝试",
    "本研究致力于": "本研究着力",
    "本研究聚焦于": "本研究聚焦",
    "从某种意义上说": "在一定程度上",
    "尤为重要": "尤为关键",
    "尤为关键": "至关重要",
    "尤为突出": "十分突出",
    "尤为明显": "十分明显",
    "以产业需求为导向": "以产业需求为指引",
    "提出了更高要求": "提出更高要求",
    "正是满足这一要求的有效举措": "正是这一要求的有效体现",
    "从价值层面补足": "从价值维度弥补",
    "推动实现": "促进实现",
    "真正契合": "切实符合",
    "为人才质量提升筑牢价值根基": "为人才质量提升奠定价值基础",
    "推动大数据专业高质量发展": "促进大数据专业高质量发展",
    "迭代加速": "快速迭代",
    "不断提升": "持续提高",
    "构建完善的": "构建健全的",
    "为专业对接产业发展需求": "为专业适应产业发展需求",
    "保障专业发展始终沿着正确方向前行": "确保专业发展方向正确",
    "多照搬通用表述": "多采用通用表述",
    "未结合学科属性对": "未结合学科特点",
    "本应突出": "应着重体现",
    "仅笼统提及": "仅泛泛提及",
    "导致思政要求始终停留在": "造成思政要求流于",
    "无法落地到": "难以落实到",
    "从根源上导致了": "从根本上造成",
    "对课程思政的必要性认知不足": "对课程思政重要性认识不够",
    "要么认为": "一部分认为",
    "要么就是": "另一部分则",
    "生硬套入": "牵强植入",
    "突兀增加": "生硬添加",
    "完全没有和知识点形成有机联结": "未与知识点形成有机衔接",
    "反而让学生产生抵触情绪": "反而引发学生抵触",
    "最终形成了": "最终造成",
    "普遍停留在": "普遍处于",
    "缺乏贯穿": "缺少贯穿",
    "系统性设计": "系统规划",
    "一笔带过": "简要提及",
    "无法形成完整的": "难以构建完整",
    "需要根据": "应依据",
    "整个产业链条的价值逻辑": "全产业链价值逻辑",
    "设计系统性的": "规划系统的",
    "形成层层递进的培育链条": "构建层层递进的培育体系",
    "大多停留在": "大多局限于",
    "评价方式以": "评价方式主要为",
    "很少真正关注": "较少真正关注",
    "是否发生实质性改变": "是否产生实质性变化",
    "既没有成熟的": "既缺乏成熟",
    "也缺乏过程性的": "也缺少过程性",
    "导致很多院校的": "造成不少院校",
    "至于学生有没有认同": "至于学生是否认同",
    "基本没有纳入": "基本未纳入",
    "很难倒逼": "难以促使",
    "也无法准确衡量": "亦难以准确评估",
    "但目前多数院校": "然而当前多数院校",
    "仍不到位": "仍不完善",
    "很少有面向": "鲜见面向",
    "教师只能自己摸索": "教师只能自行探索",
    "很难认定为": "难以认定为",
    "远低于": "明显低于",
    "无法调动教师投入的积极性": "难以调动教师积极性",
    "还停留在": "仍处于",
    "项目结项后就没有后续推进": "项目结项后便缺乏后续推进",
    "难以形成长效建设机制": "难以建立长效机制",
    "为解决上述": "为解决上述问题",
    "进行进行创新探索": "开展创新探索",
    "以适应新工科对专业人才的需要": "以适应新工科人才培养需求",
    "方针政策是我们进行": "方针政策是",
    "是思政育人实践的原则指引": "是思政育人实践的根本遵循",
    "我们紧扣": "本研究紧扣",
    "作为我们课程思政建设的行动纲领": "作为课程思政建设的行动指南",
    "我们坚持": "坚持",
    "将显性知识传授与隐性价值塑造结合": "实现显性知识传授与隐性价值塑造有机结合",
    "引导学生树立技术服务人民的理念": "引导学生树立技术为民理念",
    "首先是": "其一为",
    "其次是": "其二为",
    "面向大数据专业不同学习阶段": "针对大数据专业不同学习阶段",
    "需要分层递进设计育人目标": "应分层递进设计育人目标",
    "侧重数据伦理启蒙": "注重数据伦理启蒙",
    "结合我国大数据领域发展历程厚植家国情怀": "结合我国大数据发展历程厚植家国情怀",
    "嵌入数据安全规范": "融入数据安全规范",
    "强化责任担当": "增强责任担当",
    "培育学生服务国家需求的职业素养与实干能力": "培养学生服务国家需求的职业素养与实践能力",
    "围绕大数据专业核心知识模块拆分": "依据大数据专业核心知识模块划分",
    "实现知识传授线与思政育人线的深度融合": "推动知识传授与思政育人深度融合",
    "包含三个方面": "涵盖三个维度",
    "一是采用": "第一是采用",
    "二是建设": "第二是建设",
    "三是拓展": "第三是拓展",
    "依托国产数据库突破": "基于国产数据库突破",
    "让学生在解决产业问题中": "使学生在解决产业问题过程中",
    "整合工程案例": "整合工程实践案例",
    "打破资源壁垒": "破除资源壁垒",
    "推动思政元素自然融入专业教学全过程": "促进思政元素自然融入专业教学",
    "拓展校企协同的思政实践路径": "拓宽校企协同思政实践路径",
    "通过双导师机制共建育人基地": "借助双导师机制共建育人基地",
    "在实践支撑层": "实践支撑层面",
    "根据不同的年级采用多措施": "针对不同年级采取多措施",
    "在真实问题解决中夯实技术根基": "在解决实际问题中夯实技术基础",
    "依托毕业设计": "凭借毕业设计",
    "将技术能力转化为职业竞争力": "将技术能力转化为职业竞争优势",
    "评价反馈层": "评价反馈层面",
    "需要打破": "应打破",
    "构建多维度过程性评价体系": "建立多维度过程性评价体系",
    "既要考察": "既要评估",
    "也要纳入": "也要考量",
    "结合课堂讨论表现": "结合课堂讨论情况",
    "评价主体引入": "评价主体涵盖",
    "依托大数据技术采集": "借助大数据技术收集",
    "实现量化评分与质性评价有机结合": "实现量化评分与质性评价相结合",
    "保障评价结果科学客观": "确保评价结果科学客观",
    "真正发挥评价对课程思政育人的正向导向作用": "切实发挥评价的正向导向作用",
    "我们通过": "通过",
    "得到第一手的反馈信息": "获取第一手反馈信息",
    "并组织思政教育团队进行总结": "组织思政教育团队总结",
    "不断推进思政治教育改改革": "持续推进思政教育改革",
    "长效激励机制层主要包括": "长效激励机制层面主要包括",
    "一是建立": "第一是建立",
    "提升专业课教师的思政育人能力": "增强专业课教师思政育人能力",
    "专业教师要主动对接": "专业教师应主动对接",
    "立足产教融合特色搭建长效机制": "立足产教融合构建长效机制",
    "依托校企协同平台常态化开展跨学科研修": "借助校企协同平台常态化开展跨学科研修",
    "推动大数据专业教师与马克思主义学院思政教师结对共建": "促进大数据专业教师与思政教师结对共建",
    "共同挖掘": "联合挖掘",
    "打磨润物无声的思政融入路径": "探索润物无声的思政融入方式",
    "二是要长远规划": "第二是长远规划",
    "纳入教师绩效考核": "纳入教师绩效评价",
    "增设专项激励": "设立专项激励",
    "鼓励教师结合自身科研实践": "激励教师结合科研实践",
    "主动对接大数据专业学生的认知特点": "积极对接大数据专业学生认知特点",
    "优化育人方法": "改进育人方法",
    "开发思政案例库": "建设思政案例库",
    "通过制度激励": "借助制度激励",
    "激发教师参与建设的内生动力": "调动教师参与建设的积极性",
    "本研究以": "以",
    "开发相应的课程思政案例库": "构建相应课程思政案例库",
    "激发学生服务国家数字建设": "增强学生服务国家数字建设意识",
    "追赶世界先进水平的使命担当": "追赶世界先进水平的责任感",
    "开展追踪调研": "开展跟踪调研",
    "参与创新思政实践后": "参与思政创新实践后",
    "上述数据表明": "数据表明",
    "针对性思政设计对学生素养提升具有显著正向作用": "针对性思政设计对提升学生素养效果显著",
    "本研究构建的": "本研究构建",
    "验证了该体系的可行性": "验证了体系可行性",
    "但研究仍存在": "但仍存在",
    "未来将联动校企资源": "未来将整合校企资源",
    "优化案例库时效性": "提升案例库时效性",
    "推动课程思政从": "推动课程思政由",
    "为新工科育人提供适配性实践范式": "为新工科育人提供实践范式",
    "硬核技术能力": "技术能力"
}

doc = Document(docx_path)

print("="*60)
print("第2步：文本优化（去AI化、降重）")
print("="*60)
text_mod_count = 0
for para in doc.paragraphs:
    original_text = para.text
    modified_text = original_text
    for old, new in rewrite_rules.items():
        if old in modified_text:
            modified_text = modified_text.replace(old, new)
            text_mod_count += 1
    if modified_text != original_text:
        if len(para.runs) > 0:
            first_run = para.runs[0]
            font_name = first_run.font.name
            font_size = first_run.font.size
            font_bold = first_run.font.bold
            para.clear()
            run = para.add_run(modified_text)
            if font_name:
                run.font.name = font_name
                run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
            if font_size:
                run.font.size = font_size
            if font_bold:
                run.bold = font_bold

for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                original_text = para.text
                modified_text = original_text
                for old, new in rewrite_rules.items():
                    if old in modified_text:
                        modified_text = modified_text.replace(old, new)
                        text_mod_count += 1
                if modified_text != original_text:
                    if len(para.runs) > 0:
                        first_run = para.runs[0]
                        font_name = first_run.font.name
                        font_size = first_run.font.size
                        font_bold = first_run.font.bold
                        para.clear()
                        run = para.add_run(modified_text)
                        if font_name:
                            run.font.name = font_name
                            run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                        if font_size:
                            run.font.size = font_size
                        if font_bold:
                            run.bold = font_bold
print(f"文本优化完成，共修改 {text_mod_count} 处\n")

print("="*60)
print("第3步：标题空格修复")
print("="*60)
space_fix_count = 0
for para in doc.paragraphs:
    text = para.text
    if not text.strip():
        continue
    
    if re.match(r'^\d+\.\d+\.\d+\s+', text):
        continue
    if re.match(r'^\d+\.\d+\s+', text):
        continue
    if re.match(r'^\d+\.\s+', text):
        continue
    
    pattern = re.match(r'^(\d+\.\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.\d+)(\S)', text)
    if not pattern:
        pattern = re.match(r'^(\d+\.)(?!\d)(\S)', text)
    
    if pattern:
        number_part = pattern.group(1)
        after_number = pattern.group(2)
        modified_text = text.replace(f"{number_part}{after_number}", f"{number_part} {after_number}", 1)
        para.clear()
        para.add_run(modified_text)
        space_fix_count += 1
        print(f"  修复空格: '{text[:40]}' -> '{modified_text[:40]}'")
print(f"标题空格修复完成，共修复 {space_fix_count} 处\n")

print("="*60)
print("第4步：标题格式修复（最后执行，确保格式不被覆盖）")
print("="*60)
title_style = {
    "title": {"font": "黑体", "size": 18, "bold": True, "align": WD_ALIGN_PARAGRAPH.CENTER},
    "level1": {"font": "黑体", "size": 14, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
    "level2": {"font": "黑体", "size": 12, "bold": True, "align": WD_ALIGN_PARAGRAPH.LEFT},
    "level3": {"font": "黑体", "size": 12, "bold": False, "align": WD_ALIGN_PARAGRAPH.LEFT},
}

format_fix_count = 0
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    title_type = None
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        title_type = "title"
    elif re.match(r'^\d+\.\d+\.\d+', text):
        title_type = "level3"
    elif re.match(r'^\d+\.\d+', text):
        title_type = "level2"
    elif re.match(r'^\d+\.', text):
        title_type = "level1"
    
    if title_type:
        style = title_style[title_type]
        for run in para.runs:
            run.font.name = style["font"]
            run._element.rPr.rFonts.set(qn('w:eastAsia'), style["font"])
            run.font.size = Pt(style["size"])
            run.bold = style["bold"]
        para.alignment = style["align"]
        para.paragraph_format.first_line_indent = 0
        para.paragraph_format.left_indent = 0
        format_fix_count += 1
        print(f"  修复标题格式: [{text[:40]}...] -> {title_type}")
print(f"标题格式修复完成，共修复 {format_fix_count} 处\n")

doc.save(docx_path)

print("="*60)
print("第5步：验证标题格式")
print("="*60)
valid_count = 0
invalid_count = 0
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    
    title_type = None
    if text.startswith("新工科背景下大数据专业核心课程思政建设创新探索"):
        title_type = "title"
    elif re.match(r'^\d+\.\d+\.\d+', text):
        title_type = "level3"
    elif re.match(r'^\d+\.\d+', text):
        title_type = "level2"
    elif re.match(r'^\d+\.', text):
        title_type = "level1"
    
    if title_type:
        has_space = False
        if re.match(r'^\d+\.\d+\.\d+\s', text):
            has_space = True
        elif re.match(r'^\d+\.\d+\s', text):
            has_space = True
        elif re.match(r'^\d+\.\s', text):
            has_space = True
        elif title_type == "title":
            has_space = True
        
        if para.runs:
            run = para.runs[0]
            font_ok = run.font.name == "黑体" or run.font.name == "SimHei"
            if title_type == "title":
                bold_ok = run.bold == True
            elif title_type in ["level1", "level2"]:
                bold_ok = run.bold == True
            else:
                bold_ok = True
        else:
            font_ok = True
            bold_ok = True
        
        if has_space and font_ok and bold_ok:
            valid_count += 1
            print(f"  ✅ [{title_type}] '{text[:40]}'")
        else:
            invalid_count += 1
            print(f"  ❌ [{title_type}] '{text[:40]}' - 空格:{has_space} 字体:{font_ok} 加粗:{bold_ok}")

print(f"\n验证完成！有效标题: {valid_count} 个，无效标题: {invalid_count} 个")
print(f"\n最终文档已保存: {docx_path}")