import os
import docx

folder = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
files = [f for f in os.listdir(folder) if f.endswith('.docx') and not f.startswith('~$')]

output = ""
for f in files:
    try:
        doc = docx.Document(os.path.join(folder, f))
        content = "\n".join([p.text for p in doc.paragraphs])
        lines = [l.strip() for l in content.split('\n') if l.strip()]
        word_count = len(content.replace('\n', ' ').split())
        sections = []
        for line in lines:
            if len(line) < 30 and ('经验' in line or '技能' in line or '项目' in line or '教育' in line or '工作' in line or '个人' in line):
                sections.append(line)
        output += f"{f.replace('.docx', '')}|{len(lines)}|{word_count}|{','.join(sections)}\n"
    except Exception as e:
        output += f"{f.replace('.docx', '')}|ERROR|{e}\n"

with open(r"C:\Users\lilit\Documents\trae_projects\AI Learning\resume_eval.txt", 'w', encoding='utf-8') as out:
    out.write(output)
print("Done")