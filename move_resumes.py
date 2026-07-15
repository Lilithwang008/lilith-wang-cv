import os
import shutil

source_folder = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
target_folder = r"C:\Users\lilit\Downloads\Trae 学习资料\学习资料\简历"

os.makedirs(target_folder, exist_ok=True)

docx_files = [f for f in os.listdir(source_folder) if f.endswith('.docx') and not f.startswith('~$')]

for filename in docx_files:
    source_path = os.path.join(source_folder, filename)
    target_path = os.path.join(target_folder, filename)
    shutil.move(source_path, target_path)
    print(f"已移动: {filename}")

print(f"\n共移动 {len(docx_files)} 个文件到 {target_folder}")