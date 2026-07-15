$folderPath = "C:\Users\lilit\Downloads\Trae 学习资料\学习资料"
$resumeFiles = Get-ChildItem -Path $folderPath -Filter "*.docx" | Where-Object { $_.Name -notlike "~$*" }

foreach ($file in $resumeFiles) {
    Write-Host "=== $($file.Name) ==="
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    try {
        $doc = $word.Documents.Open($file.FullName)
        $content = $doc.Content.Text
        Write-Host $content.Substring(0, [Math]::Min(500, $content.Length))
        $doc.Close()
    } catch {
        Write-Host "Error: $_"
    } finally {
        $word.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    }
    Write-Host ""
}