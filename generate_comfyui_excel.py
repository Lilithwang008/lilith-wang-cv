import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

ws = wb.active
ws.title = "ComfyUI学习资料整理"

headers = ["章节", "主题", "插件名称", "插件路径", "模型名称", "模型路径", "案例/工作流", "备注"]
for col, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

data = [
    {
        "chapter": "通用基础",
        "topic": "综合插件包",
        "plugins": [
            ("ComfyUI-Impact-Pack", "ComfyUI-Impact-Pack"),
            ("ComfyUI_essentials", "ComfyUI_essentials"),
            ("comfyui_segment_anything", "comfyui_segment_anything"),
            ("ComfyUI-WD14-Tagger", "插件/ComfyUI-WD14-Tagger"),
            ("ComfyUI_MiniCPM-V", "插件/ComfyUI_MiniCPM-V-main"),
            ("Comfyui_CXH_joy_caption", "插件/Comfyui_CXH_joy_caption"),
            ("comfyui-mixlab-nodes", "插件/comfyui-mixlab-nodes"),
        ],
        "models": [
            ("IP-Adapter SD15 Plus", "CN模型/ip-adapter_sd15_plus.pth"),
            ("IP-Adapter XL", "CN模型/ip-adapter_xl.pth"),
            ("MistoLine", "CN模型/MistoLine.fp16.safetensors"),
            ("Joy_caption", "插件模型/Joy_caption"),
            ("Meta-Llama-3.1-8B", "插件模型/Meta-Llama-3.1-8B-bnb-4bit"),
            ("siglip-so400m-patch14-384", "插件模型/siglip-so400m-patch14-384"),
            ("MiniCPM-V-2_6-int4", "插件模型/prompt_generator/MiniCPM-V-2_6-int4"),
        ],
        "cases": ["SDXL文生图工作流", "全能图片PRO-图生图", "电商产品主图-自动匹配场景", "提示词反推对比工作流"],
        "notes": "所有章节通用的基础插件和模型",
    },
    {
        "chapter": "第10课",
        "topic": "ControlNet分类与进阶用法",
        "plugins": [
            ("ComfyUI-Easy-Use", "第10课学习资料/插件/ComfyUI-Easy-Use"),
        ],
        "models": [
            ("ControlNet SD15系列", "CN模型/SD15/"),
            ("ControlNet XL系列", "CN模型/XL/"),
            ("InstantID", "CN模型/InstandID/"),
        ],
        "cases": [
            "2个ControlNet串联工作流",
            "ControlNet++工作流",
            "ControlNet堆的工作流",
            "商业案例：图转线稿工作流",
            "案例工作流：小狗在街道上",
            "Flux图生图工作流",
        ],
        "notes": "重点学习ControlNet的各种控制方式和组合使用",
    },
    {
        "chapter": "第12课",
        "topic": "AI电商换背景与风格学习",
        "plugins": [],
        "models": [],
        "cases": ["AI电商换背景工作流", "风格学习工作流"],
        "notes": "涉及电商场景应用，需要结合图生图和背景替换技术",
    },
    {
        "chapter": "第13课",
        "topic": "BrushNet介绍与应用",
        "plugins": [
            ("ComfyUI-BrushNet", "第13课学习资料/插件/ComfyUI-BrushNet"),
        ],
        "models": [
            ("Places_512_FullData_G", "第13课学习资料/模型/inpaint/"),
            ("big-lama", "第13课学习资料/模型/inpaint/"),
        ],
        "cases": [
            "全局重绘工作流",
            "局部提取再重绘",
            "局部重绘对比",
            "扩图工作流",
            "背景生成+CN",
            "背景生成",
        ],
        "notes": "重点学习局部重绘和背景生成技术",
    },
]

row = 2
for item in data:
    ws.cell(row=row, column=1, value=item["chapter"]).alignment = Alignment(vertical="top", wrap_text=True)
    ws.cell(row=row, column=2, value=item["topic"]).alignment = Alignment(vertical="top", wrap_text=True)
    
    plugins_text = "\n".join([f"{name}" for name, path in item["plugins"]])
    ws.cell(row=row, column=3, value=plugins_text).alignment = Alignment(vertical="top", wrap_text=True)
    
    paths_text = "\n".join([f"{path}" for name, path in item["plugins"]])
    ws.cell(row=row, column=4, value=paths_text).alignment = Alignment(vertical="top", wrap_text=True)
    
    models_text = "\n".join([f"{name}" for name, path in item["models"]])
    ws.cell(row=row, column=5, value=models_text).alignment = Alignment(vertical="top", wrap_text=True)
    
    model_paths_text = "\n".join([f"{path}" for name, path in item["models"]])
    ws.cell(row=row, column=6, value=model_paths_text).alignment = Alignment(vertical="top", wrap_text=True)
    
    cases_text = "\n".join(item["cases"])
    ws.cell(row=row, column=7, value=cases_text).alignment = Alignment(vertical="top", wrap_text=True)
    
    ws.cell(row=row, column=8, value=item["notes"]).alignment = Alignment(vertical="top", wrap_text=True)
    
    row += 1

for col in range(1, len(headers) + 1):
    ws.column_dimensions[get_column_letter(col)].width = 25

thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=len(headers)):
    for cell in row:
        cell.border = thin_border

output_path = "C:/Users/lilit/Documents/trae_projects/AI Learning/ComfyUI学习资料整理.xlsx"
wb.save(output_path)
print(f"Excel表格已生成：{output_path}")