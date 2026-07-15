from pptx import Presentation

prs = Presentation(r'C:\Users\lilit\Documents\trae_projects\AI Learning\人生只有一件事_读书分享.pptx')
print(f'总页数: {len(prs.slides)}')
for i, slide in enumerate(prs.slides):
    titles = []
    for shape in slide.shapes:
        if shape.has_text_frame and shape.text_frame.text.strip():
            lines = shape.text_frame.text.split('\n')[:2]
            titles.append(' / '.join(lines))
    print(f'第{i+1}页: {" | ".join(titles[:3])}')