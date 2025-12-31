Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine -like '*food_delivery.db*' } | Select-Object ProcessId,Name,CommandLine
Write-Output '---'
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and ($_.CommandLine -like '*uvicorn*' -or $_.CommandLine -like '*python*' -or $_.CommandLine -like '*main.py*' -or $_.CommandLine -like '*backend*') } | Select-Object ProcessId,Name,CommandLine
