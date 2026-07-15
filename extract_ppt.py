from pptx import Presentation

prs = Presentation(r'C:\Users\lilit\Documents\trae_projects\AI Learning\人生只有一件事_读书分享.pptx')
for i, slide in enumerate(prs.slides):
    print(f'=== 第{i+1}页 ===')
    for shape in slide.shapes:
        if shape.has_text_frame and shape.text_frame.text.strip():
            print(shape.text_frame.text)
            print('---')
    print()