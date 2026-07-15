import os
import docx

folder_path = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
resume_files = [f for f in os.listdir(folder_path) if f.endswith('.docx') and not f.startswith('~$')]

for filename in resume_files:
    filepath = os.path.join(folder_path, filename)
    try:
        doc = docx.Document(filepath)
        content = "\n".join([para.text for para in doc.paragraphs])
        print(f"=== {filename} ===")
        print(content[:500])
        print("\n")
    except Exception as e:
        print(f"=== {filename} ===")
        print(f"Error reading: {e}")
        print("\n")