import docx

doc = docx.Document(r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\朱志明.docx")
content = "\n".join([p.text for p in doc.paragraphs])
lines = [l.strip() for l in content.split('\n') if l.strip()]

print(f"朱志明简历内容：")
print(f"行数：{len(lines)}")
print(f"字数：{len(content.replace('\n', ''))}")
print("\n内容：")
print(content)