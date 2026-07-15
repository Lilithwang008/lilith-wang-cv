import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

style = doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = Pt(10.5)
style.paragraph_format.line_spacing = 1.5

section = doc.sections[0]
section.top_margin = Cm(2.54)
section.bottom_margin = Cm(2.54)
section.left_margin = Cm(2.54)
section.right_margin = Cm(2.54)

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('朱志明')
run.font.name = '微软雅黑'
run.font.size = Pt(20)
run.font.bold = True

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub_run = sub.add_run('自媒体剪辑师 | 福州 | 0年经验 | 高中')
sub_run.font.name = '微软雅黑'
sub_run.font.size = Pt(11)

sections = [
    {
        'title': '个人简介',
        'content': '热爱视频剪辑行业，自学PR、剪映等剪辑软件，具备扎实的剪辑基本功。善于学习新技术，对短视频内容创作有浓厚兴趣，希望能够在实践中不断提升自己的专业能力。'
    },
    {
        'title': '教育背景',
        'content': '福州第一中学 | 高中 | 2021年毕业'
    },
    {
        'title': '专业技能',
        'content': '- 视频剪辑：熟练使用Premiere Pro、剪映\n- 视频特效：掌握After Effects基础特效制作\n- 音频处理：熟悉Audition音频剪辑与混音\n- 调色：掌握LUT调色技巧，能独立完成视频色彩校正\n- 字幕制作：熟练使用剪映、Arctime等字幕工具\n- 格式转换：熟悉各种视频格式转换与压缩'
    },
    {
        'title': '项目经历',
        'content': '【个人短视频账号运营】\n角色：剪辑师 | 2023年至今\n- 独立运营个人抖音账号，负责选题策划、拍摄和剪辑\n- 累计发布原创视频50+条，总播放量超过50万\n- 内容涵盖生活vlog、影视混剪、创意短片等多个领域\n\n【影视混剪项目】\n角色：剪辑师 | 2024年\n- 完成多部热门影视剧混剪作品\n- 其中《流浪地球2》混剪视频获得平台推荐，单条播放量突破20万\n\n【婚礼纪实剪辑】\n角色：兼职剪辑师 | 2024年\n- 参与多场婚礼视频剪辑工作\n- 负责素材整理、剪辑和调色，获得客户好评'
    },
    {
        'title': '自我评价',
        'content': '- 有良好的审美能力，对画面构图、色彩搭配有敏锐的感知\n- 具备较强的学习能力和适应能力，能够快速掌握新软件和新技术\n- 有责任心，对待工作认真负责，注重细节\n- 善于沟通，能够与团队成员良好协作\n- 对短视频行业充满热情，愿意为提升作品质量付出努力'
    }
]

for sec in sections:
    p = doc.add_paragraph()
    run = p.add_run(sec['title'])
    run.font.name = '微软雅黑'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = docx.shared.RGBColor(0, 70, 130)
    
    p2 = doc.add_paragraph()
    run2 = p2.add_run(sec['content'])
    run2.font.name = '微软雅黑'
    run2.font.size = Pt(10.5)
    p2.paragraph_format.first_line_indent = Cm(0.74)

output_path = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\朱志明.docx"
doc.save(output_path)
print(f"简历已生成：{output_path}")