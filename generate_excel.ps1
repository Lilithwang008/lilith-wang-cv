$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$workbook = $excel.Workbooks.Add()
$worksheet = $workbook.Worksheets.Item(1)
$worksheet.Name = "ComfyUI学习资料整理"

$headers = @("章节", "主题", "插件名称", "插件路径", "模型名称", "模型路径", "案例/工作流", "备注")
for ($col = 1; $col -le $headers.Count; $col++) {
    $worksheet.Cells.Item(1, $col) = $headers[$col - 1]
    $worksheet.Cells.Item(1, $col).Font.Bold = $true
    $worksheet.Cells.Item(1, $col).Font.ColorIndex = 2
    $worksheet.Cells.Item(1, $col).Interior.ColorIndex = 48
    $worksheet.Cells.Item(1, $col).HorizontalAlignment = -4108
}

$data = @(
    @{
        chapter = "通用基础"
        topic = "综合插件包"
        plugins = @("ComfyUI-Impact-Pack", "ComfyUI_essentials", "comfyui_segment_anything", "ComfyUI-WD14-Tagger", "ComfyUI_MiniCPM-V", "Comfyui_CXH_joy_caption", "comfyui-mixlab-nodes")
        pluginPaths = @("ComfyUI-Impact-Pack", "ComfyUI_essentials", "comfyui_segment_anything", "插件/ComfyUI-WD14-Tagger", "插件/ComfyUI_MiniCPM-V-main", "插件/Comfyui_CXH_joy_caption", "插件/comfyui-mixlab-nodes")
        models = @("IP-Adapter SD15 Plus", "IP-Adapter XL", "MistoLine", "Joy_caption", "Meta-Llama-3.1-8B", "siglip-so400m-patch14-384", "MiniCPM-V-2_6-int4")
        modelPaths = @("CN模型/ip-adapter_sd15_plus.pth", "CN模型/ip-adapter_xl.pth", "CN模型/MistoLine.fp16.safetensors", "插件模型/Joy_caption", "插件模型/Meta-Llama-3.1-8B-bnb-4bit", "插件模型/siglip-so400m-patch14-384", "插件模型/prompt_generator/MiniCPM-V-2_6-int4")
        cases = @("SDXL文生图工作流", "全能图片PRO-图生图", "电商产品主图-自动匹配场景", "提示词反推对比工作流")
        notes = "所有章节通用的基础插件和模型"
    },
    @{
        chapter = "第10课"
        topic = "ControlNet分类与进阶用法"
        plugins = @("ComfyUI-Easy-Use")
        pluginPaths = @("第10课学习资料/插件/ComfyUI-Easy-Use")
        models = @("ControlNet SD15系列", "ControlNet XL系列", "InstantID")
        modelPaths = @("CN模型/SD15/", "CN模型/XL/", "CN模型/InstandID/")
        cases = @("2个ControlNet串联工作流", "ControlNet++工作流", "ControlNet堆的工作流", "商业案例：图转线稿工作流", "案例工作流：小狗在街道上", "Flux图生图工作流")
        notes = "重点学习ControlNet的各种控制方式和组合使用"
    },
    @{
        chapter = "第12课"
        topic = "AI电商换背景与风格学习"
        plugins = @()
        pluginPaths = @()
        models = @()
        modelPaths = @()
        cases = @("AI电商换背景工作流", "风格学习工作流")
        notes = "涉及电商场景应用，需要结合图生图和背景替换技术"
    },
    @{
        chapter = "第13课"
        topic = "BrushNet介绍与应用"
        plugins = @("ComfyUI-BrushNet")
        pluginPaths = @("第13课学习资料/插件/ComfyUI-BrushNet")
        models = @("Places_512_FullData_G", "big-lama")
        modelPaths = @("第13课学习资料/模型/inpaint/", "第13课学习资料/模型/inpaint/")
        cases = @("全局重绘工作流", "局部提取再重绘", "局部重绘对比", "扩图工作流", "背景生成+CN", "背景生成")
        notes = "重点学习局部重绘和背景生成技术"
    }
)

$row = 2
foreach ($item in $data) {
    $worksheet.Cells.Item($row, 1) = $item.chapter
    $worksheet.Cells.Item($row, 2) = $item.topic
    $worksheet.Cells.Item($row, 3) = $item.plugins -join "`n"
    $worksheet.Cells.Item($row, 4) = $item.pluginPaths -join "`n"
    $worksheet.Cells.Item($row, 5) = $item.models -join "`n"
    $worksheet.Cells.Item($row, 6) = $item.modelPaths -join "`n"
    $worksheet.Cells.Item($row, 7) = $item.cases -join "`n"
    $worksheet.Cells.Item($row, 8) = $item.notes
    
    for ($col = 1; $col -le 8; $col++) {
        $worksheet.Cells.Item($row, $col).VerticalAlignment = -4160
        $worksheet.Cells.Item($row, $col).WrapText = $true
    }
    $row++
}

for ($col = 1; $col -le 8; $col++) {
    $worksheet.Columns.Item($col).ColumnWidth = 25
}

$range = $worksheet.UsedRange
$range.Borders.LineStyle = 1

$outputPath = "C:\Users\lilit\Documents\trae_projects\AI Learning\ComfyUI学习资料整理.xlsx"
$workbook.SaveAs($outputPath)
$workbook.Close()
$excel.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($excel) | Out-Null

Write-Host "Excel表格已生成：$outputPath"