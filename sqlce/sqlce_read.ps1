# Read a Windows Media Player .wmdb file with the SQL Server Compact 4.0 provider.
#
# Needs, in one folder ($Bin):
#   System.Data.SqlServerCe.dll      (managed, .NET Framework 4.7.2 or lower runtime)
#   sqlceme40.dll, sqlcese40.dll, sqlceca40.dll, sqlceqp40.dll, sqlcecompact40.dll,
#   sqlceer40EN.dll, msvcr90.dll     (native x64 - or the x86 set for 32-bit PowerShell)
# Both come from the NuGet package Umbraco.SqlServerCE 4.0.0.1 (lib/net472 + runtimes/win-x64/native).
#
# Run with Windows PowerShell 5.1 (powershell.exe -File sqlce_read.ps1), not PowerShell 7.
param(
  [string]$Db  = "C:\path\to\CurrentDatabase_400.wmdb",
  [string]$Bin = "C:\path\to\sqlce-runtime",
  [string]$Tmp = "$env:TEMP\sqlce-tmp"
)
$ErrorActionPreference = 'Stop'
$env:PATH = "$Bin;$env:PATH"
[System.Reflection.Assembly]::LoadFrom((Join-Path $Bin 'System.Data.SqlServerCe.dll')) | Out-Null
New-Item -ItemType Directory -Force -Path $Tmp | Out-Null

# Mode=Read Only needs a temp path, otherwise:
# "Opening a database as read-only requires a temp path to be specified"
$cn = New-Object System.Data.SqlServerCe.SqlCeConnection("Data Source=$Db;Mode=Read Only;Temp File Directory=$Tmp;")
$cn.Open()
Write-Output "opened: server version $($cn.ServerVersion)"

$cmd = $cn.CreateCommand()
$cmd.CommandText = "SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES ORDER BY TABLE_NAME"
$r = $cmd.ExecuteReader()
$tables = @()
while ($r.Read()) { $tables += $r.GetString(0) }
$r.Close()
Write-Output ("tables: " + ($tables -join ", "))

$cmd.CommandText = "SELECT COUNT(*) FROM MusicCore"
Write-Output ("MusicCore rows: " + $cmd.ExecuteScalar())

$cmd.CommandText = "SELECT TOP 5 [Track.Title], [Artist.Name], [Track.FileUrl] FROM MusicCore"
$r = $cmd.ExecuteReader()
while ($r.Read()) { Write-Output ("{0} | {1} | {2}" -f $r.GetValue(0), $r.GetValue(1), $r.GetValue(2)) }
$r.Close()
$cn.Close()
