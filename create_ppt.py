from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.fill import FillFormat

PRIMARY_COLOR = RGBColor(60, 60, 120)
SECONDARY_COLOR = RGBColor(150, 50, 80)
ACCENT_COLOR = RGBColor(80, 120, 100)
BACKGROUND_COLOR = RGBColor(245, 245, 250)
TEXT_COLOR = RGBColor(60, 60, 60)
WHITE_COLOR = RGBColor(255, 255, 255)

def set_title_style(title, text, size=36, color=PRIMARY_COLOR):
    title.text = text
    p = title.text_frame.paragraphs[0]
    p.font.size = Pt(size)
    p.font.bold = True
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.CENTER

def set_subtitle_style(subtitle, text, size=18, color=TEXT_COLOR):
    subtitle.text = text
    for p in subtitle.text_frame.paragraphs:
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.alignment = PP_ALIGN.CENTER

def add_accent_bar(slide, position='top', color=PRIMARY_COLOR):
    if position == 'top':
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    elif position == 'bottom':
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(6.7), Inches(10), Inches(0.3))
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = color
    shape.line.fill.background()

def add_content_box(slide, left, top, width, height, text_lines, title_text=None):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    fill = box.fill
    fill.solid()
    fill.fore_color.rgb = WHITE_COLOR
    box.line.color.rgb = PRIMARY_COLOR
    box.line.width = Pt(2)
    
    txBox = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.2), Inches(width - 0.6), Inches(height - 0.4))
    tf = txBox.text_frame
    
    if title_text:
        p = tf.add_paragraph()
        p.text = title_text
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR
        p = tf.add_paragraph()
        p.text = ""
    
    for line in text_lines:
        p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR

def add_quote_box(slide, text, author=""):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(2), Inches(8), Inches(3))
    fill = box.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(230, 230, 245)
    box.line.color.rgb = PRIMARY_COLOR
    box.line.width = Pt(1)
    
    txBox = slide.shapes.add_textbox(Inches(1.5), Inches(2.3), Inches(7), Inches(2.4))
    tf = txBox.text_frame
    
    p = tf.add_paragraph()
    p.text = f"\"{text}\""
    p.font.size = Pt(20)
    p.font.color.rgb = SECONDARY_COLOR
    p.font.italic = True
    
    if author:
        p = tf.add_paragraph()
        p.text = f"—— {author}"
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR
        p.alignment = PP_ALIGN.RIGHT

prs = Presentation()

slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "人生只有一件事"
subtitle.text = "——《人生只有一件事》读书分享\n\n分享人：演讲家\n日期：2026年7月"

p = title.text_frame.paragraphs[0]
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE_COLOR
p.alignment = PP_ALIGN.CENTER

for i, text in enumerate(["——《人生只有一件事》读书分享", "", "分享人：演讲家", "日期：2026年7月"]):
    p = subtitle.text_frame.paragraphs[i]
    p.text = text
    p.font.size = Pt(22) if i == 0 else Pt(18)
    p.font.color.rgb = RGBColor(200, 200, 220)
    p.alignment = PP_ALIGN.CENTER

background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = PRIMARY_COLOR

shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5), Inches(10), Inches(2))
fill = shape.fill
fill.solid()
fill.fore_color.rgb = RGBColor(40, 40, 80)
shape.line.fill.background()

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', PRIMARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "目录"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = PRIMARY_COLOR
p.alignment = PP_ALIGN.CENTER

content_lines = [
    "一、作者简介",
    "二、核心观点：人生只有一件事",
    "三、人生三件事与两大悲剧",
    "四、核心方法：学怎么活",
    "五、关系的真谛",
    "六、职场修炼之道",
    "七、金句摘录",
    "八、读后感悟"
]

txBox = slide.shapes.add_textbox(Inches(2), Inches(2), Inches(6), Inches(4))
tf = txBox.text_frame

for i, line in enumerate(content_lines):
    p = tf.add_paragraph()
    p.text = line
    p.font.size = Pt(20)
    p.font.color.rgb = TEXT_COLOR
    p.space_after = Pt(12)

add_accent_bar(slide, 'bottom', PRIMARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', PRIMARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "作者简介"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = PRIMARY_COLOR
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 1, 1.8, 8, 4.5, [
    "金惟纯",
    "",
    "• 中国台湾《商业周刊》创始人",
    "• 被誉为'台湾新闻界第一才子'",
    "• 事业巅峰时选择放下，潜心修行十余年",
    "• 樊登、赖声川、张德芬诚挚推荐",
    "",
    "经典语录：",
    "\"小时候我们很简单，随着成长，角色越来越多，事情越来越复杂，就不知不觉把自己活复杂了。这些年我最大的感受就是，人生原来可以很简单，简单到只剩下一件事——活好。\""
])

add_accent_bar(slide, 'bottom', PRIMARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', SECONDARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "核心观点：人生只有一件事"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = SECONDARY_COLOR
p.alignment = PP_ALIGN.CENTER

add_quote_box(slide, "人生只有一件事，就是活好自己。", "金惟纯")

txBox = slide.shapes.add_textbox(Inches(1), Inches(5.2), Inches(8), Inches(1.5))
tf = txBox.text_frame

lines = [
    "不是追求功名利禄  │  不是完成什么目标",
    "而是向内深耕、修己安人",
    "把心底每一份'不愿意' 悄悄化为'我愿意'"
]

for line in lines:
    p = tf.add_paragraph()
    p.text = line
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_COLOR
    p.alignment = PP_ALIGN.CENTER

add_accent_bar(slide, 'bottom', SECONDARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', ACCENT_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "人生三件事"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = ACCENT_COLOR
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 0.5, 1.6, 3, 3.5, [
    "✓ 无法控制的外部环境",
    "✓ 自然规律、天气变化",
    "✓ 坦然接受，不当真"
], "老天的事")

add_content_box(slide, 3.75, 1.6, 2.5, 3.5, [
    "✓ 他人的行为和选择",
    "✓ 别人对你的评价",
    "✓ 尊重他人，不干涉"
], "别人的事")

add_content_box(slide, 6.5, 1.6, 3, 3.5, [
    "✓ 自己的起心动念",
    "✓ 自己的言行举止",
    "✓ 认真对待，不放过"
], "自己的事")

add_accent_bar(slide, 'bottom', ACCENT_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', RGBColor(120, 50, 50))

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "人生的两大悲剧"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = RGBColor(120, 50, 50)
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 0.5, 1.6, 4.25, 3.8, [
    "• 拼命想控制不可控的环境",
    "• 执着于改变无法改变的人",
    "• 耗尽心力却处处碰壁",
    "",
    "把注意力放在无法控制的事情上",
    "只会徒增烦恼"
], "悲剧一：错把他人的事当自己的事")

add_content_box(slide, 5.25, 1.6, 4.25, 3.8, [
    "• 怨天尤人，陷入'受害者心态'",
    "• 形成习得性无助",
    "• 最终一事无成",
    "",
    "逃避自己的责任",
    "只会停滞不前"
], "悲剧二：把自己的事推给他人")

add_accent_bar(slide, 'bottom', RGBColor(120, 50, 50))

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', PRIMARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "核心方法：学怎么活"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = PRIMARY_COLOR
p.alignment = PP_ALIGN.CENTER

add_quote_box(slide, "一切问题，归根结底都是我的问题。", "金惟纯")

txBox = slide.shapes.add_textbox(Inches(1), Inches(5.2), Inches(8), Inches(1.5))
tf = txBox.text_frame

lines = [
    "学如何听话 → 学如何说话  │  学如何赞美 → 学如何助人",
    "学如何信任 → 学如何做小事  │  学如何认错 → 学如何放下"
]

for line in lines:
    p = tf.add_paragraph()
    p.text = line
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_COLOR
    p.alignment = PP_ALIGN.CENTER

add_accent_bar(slide, 'bottom', PRIMARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', SECONDARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "关系的真谛"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = SECONDARY_COLOR
p.alignment = PP_ALIGN.CENTER

add_quote_box(slide, "人生苦乐成败，大约脱不了'关系'二字。")

add_quote_box(slide, "别人真心想和你在一起，想和你一样，关系才会好。")

add_accent_bar(slide, 'bottom', SECONDARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', ACCENT_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "把自己活好，你就会变成一块磁铁"
p.font.size = Pt(28)
p.font.bold = True
p.font.color.rgb = ACCENT_COLOR
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 1, 1.6, 8, 4.5, [
    "• 用正向状态温暖他人",
    "• 用真诚与愿力感染他人",
    "• 用愿意换愿意",
    "",
    "当你活好了自己，",
    "美好的关系自然会被你吸引而来。",
    "",
    "不需要刻意去讨好谁，",
    "只需要做最好的自己。"
])

add_accent_bar(slide, 'bottom', ACCENT_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', PRIMARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "职场修炼之道"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = PRIMARY_COLOR
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 0.5, 1.6, 4.25, 3.8, [
    "• 心真事实，愿广行深",
    "• 离苦得乐的药方",
    "• 像孩子一样学习",
    "• 培养洞察力",
    "• 任性无解，觉性突破"
], "甘愿受")

add_content_box(slide, 5.25, 1.6, 4.25, 3.8, [
    "• 以假修真",
    "• 把自己捐出去",
    "• 对人就不累",
    "• 对事就不忙",
    "• 成为人生实业家"
], "欢喜做")

add_accent_bar(slide, 'bottom', PRIMARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', SECONDARY_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "金句摘录"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = SECONDARY_COLOR
p.alignment = PP_ALIGN.CENTER

quotes = [
    "1. 当你开始修心，整个世界都会因你而改变。",
    "2. 人生的意义，真的不是'想'出来的，只能'活'出来。",
    "3. 承认自己真的是这样，就叫作认真。",
    "4. 把'不愿意'变成'愿意'，是人生最有效的修行。",
    "5. 对老天的事和别人的事保持幽默，不当真；对自己的事，认真对待，莫放过。"
]

txBox = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(4.5))
tf = txBox.text_frame

for i, quote in enumerate(quotes):
    p = tf.add_paragraph()
    p.text = quote
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_COLOR
    p.space_after = Pt(12)

add_accent_bar(slide, 'bottom', SECONDARY_COLOR)

slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

add_accent_bar(slide, 'top', ACCENT_COLOR)

title_shape = slide.shapes.add_textbox(Inches(0), Inches(0.4), Inches(10), Inches(1))
tf = title_shape.text_frame
p = tf.add_paragraph()
p.text = "读后感悟"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = ACCENT_COLOR
p.alignment = PP_ALIGN.CENTER

add_content_box(slide, 1, 1.6, 8, 4.5, [
    "人生的意义从不在遥不可及的远方，",
    "而藏在当下的每一次选择、每一份坚守里。",
    "",
    "我们不必追求惊天动地的伟业，",
    "只需沉下心来，做好自己的事，",
    "于平凡中修心，于琐碎中成长，",
    "",
    "便是对'人生只有一件事'最好的诠释。"
])

add_accent_bar(slide, 'bottom', ACCENT_COLOR)

slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "感谢聆听"
subtitle.text = "愿我们都能活好自己\n\n让自己成为一束光\n照亮自己，也温暖四方"

p = title.text_frame.paragraphs[0]
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE_COLOR
p.alignment = PP_ALIGN.CENTER

for i, text in enumerate(["愿我们都能活好自己", "", "让自己成为一束光", "照亮自己，也温暖四方"]):
    p = subtitle.text_frame.paragraphs[i]
    p.text = text
    p.font.size = Pt(22) if i == 0 else Pt(18)
    p.font.color.rgb = RGBColor(200, 200, 220)
    p.alignment = PP_ALIGN.CENTER

background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = PRIMARY_COLOR

shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5), Inches(10), Inches(2))
fill = shape.fill
fill.solid()
fill.fore_color.rgb = RGBColor(40, 40, 80)
shape.line.fill.background()

output_path = r"C:\Users\lilit\Documents\trae_projects\AI Learning\人生只有一件事_读书分享.pptx"
prs.save(output_path)
print(f"PPT已成功创建：{output_path}")