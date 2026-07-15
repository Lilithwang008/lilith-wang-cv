import os
import zipfile
import xml.etree.ElementTree as ET

folder_path = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
resume_files = [f for f in os.listdir(folder_path) if f.endswith('.docx') and not f.startswith('~$')]

for filename in resume_files:
    filepath = os.path.join(folder_path, filename)
    try:
        with zipfile.ZipFile(filepath, 'r') as z:
            with z.open('word/document.xml') as f:
                tree = ET.parse(f)
                root = tree.getroot()
                ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
                paragraphs = root.findall('.//w:p', ns)
                content = []
                for p in paragraphs:
                    texts = p.findall('.//w:t', ns)
                    if texts:
                        content.append(''.join([t.text for t in texts if t.text]))
                full_content = '\n'.join(content)
                print(f"=== {filename} ===")
                print(full_content[:600])
                print("\n")
    except Exception as e:
        print(f"=== {filename} ===")
        print(f"Error: {e}")
        print("\n")