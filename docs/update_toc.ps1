# Update TOC / fields / page numbers and export PDF via Word COM
$ErrorActionPreference = 'Stop'
$path = 'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.docx'
$pdfPath = 'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.pdf'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($path)
    $doc.Repaginate()

    for ($i = 1; $i -le $doc.TablesOfContents.Count; $i++) {
        $doc.TablesOfContents.Item($i).Update()
    }
    foreach ($story in $doc.StoryRanges) {
        $range = $story
        while ($null -ne $range) {
            if ($range.Fields.Count -gt 0) { [void]$range.Fields.Update() }
            $range = $range.NextStoryRange
        }
    }
    $doc.Repaginate()
    for ($i = 1; $i -le $doc.TablesOfContents.Count; $i++) {
        $doc.TablesOfContents.Item($i).Update()
    }
    $doc.Repaginate()

    $pages = $doc.ComputeStatistics(2)
    $words = $doc.ComputeStatistics(0)
    Write-Output ("Pages: {0}  Words: {1}" -f $pages, $words)

    $doc.Save()
    $doc.ExportAsFixedFormat($pdfPath, 17)
    $doc.Close($false)
    Write-Output ("PDF saved: " + $pdfPath)
} finally {
    $word.Quit()
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}
