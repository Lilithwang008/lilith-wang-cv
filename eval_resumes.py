import os
import docx

folder = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
files = [f for f in os.listdir(folder) if f.endswith('.docx') and not f.startswith('~$')]

eval_results = []
for f in files:
    try:
        doc = docx.Document(os.path.join(folder, f))
        content = "\n".join([p.text for p in doc.paragraphs])
        lines = [l.strip() for l in content.split('\n') if l.strip()]
        word_count = len(content.replace('\n', ' ').split())
        sections = []
        for line in lines:
            if len(line) < 20 and line.isupper() or ('经验' in line or '技能' in line or '项目' in line or '教育' in line):
                sections.append(line)
        eval_results.append({
            'name': f.replace('.docx', ''),
            'lines': len(lines),
            'words': word_count,
            'sections': sections,
            'content': content[:300]
        })
    except Exception as e:
        eval_results.append({
            'name': f.replace('.docx', ''),
            'error': str(e)
        })

for r in eval_results:
    if 'error' in r:
        print(f"{r['name']}: ERROR - {r['error']}")
    else:
        print(f"{r['name']}: {r['lines']}行, {r['words']}字, 章节:{r['sections']}")
        print(f"内容预览: {r['content'][:100]}...")
        print()