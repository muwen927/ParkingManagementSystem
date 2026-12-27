# List documents open in running Word
try {
    $w = [Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
    foreach ($d in $w.Documents) {
        Write-Output $d.FullName
    }
} catch {
    Write-Output ('ERR: ' + $_.Exception.Message)
}
