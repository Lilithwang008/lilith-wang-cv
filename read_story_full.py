import docx

doc = docx.Document(r'C:\Users\lilit\Downloads\《焚天琴》.docx')

full_text = ""
for paragraph in doc.paragraphs:
    if paragraph.text.strip():
        full_text += paragraph.text + "\n\n"

with open("story_full.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("故事内容已保存到 story_full.txt")
print("总字数:", len(full_text))