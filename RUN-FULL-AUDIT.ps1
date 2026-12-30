[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Campaign,
    [string]$Baseline,
    [string[]]$EvidenceDirs = @(),
    [string]$Policy = "$env:LOCALAPPDATA\kOA-Audit-Extended\quality-policy.json",
    [string]$Review = "$env:LOCALAPPDATA\kOA-Audit-Extended\quality-review.json",
    [string]$Register = "$env:LOCALAPPDATA\kOA-Audit-Extended\anomaly-register.json",
    [string]$QualityDir = "$env:LOCALAPPDATA\kOA-Audit-Extended\quality-$(Get-Date -Format 'yyyyMMdd-HHmmss')-$PID",
    [string]$Out = "$HOME\Downloads\kOA-AI-Quality-$(Get-Date -Format 'yyyyMMdd-HHmmss')-$PID.zip",
    [switch]$ExecuteApproved,
    [switch]$EnableKnownCases,
    [switch]$NoRestore
)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$ArgsList = @('-3','-X','utf8','-m','koa_audit.quality_audit','run','--campaign',$Campaign,'--out',$QualityDir)
if ($EnableKnownCases) {
    if (!$ExecuteApproved) {throw 'EnableKnownCases requires ExecuteApproved.'}
    if (!(Test-Path -LiteralPath $Policy -PathType Leaf)) {throw 'Missing quality policy'}
    $Selected = Get-Content -LiteralPath $Policy -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable
    $Known = @('python-coverage','graph-validation-timing','graph-validation-python-network-fault','static-site-validation')
    foreach ($Case in $Selected.cases) {
        if ($Case.id -in $Known) {$Case.enabled = $true}
    }
    $RunPolicy = "${QualityDir}-policy.json"
    if (Test-Path -LiteralPath $RunPolicy) {throw 'Run policy exists'}
    $Selected | ConvertTo-Json -Depth 50 | Set-Content -LiteralPath $RunPolicy -Encoding utf8NoBOM
    Write-Host "Review enabled commands in: $RunPolicy" -ForegroundColor Cyan
    $Selected.cases | Where-Object enabled | ForEach-Object {
        Write-Host "$($_.repo) / $($_.id) : $($_.executable) $($_.args -join ' ')"
    }
    $Policy = $RunPolicy
}
if (Test-Path -LiteralPath $Policy -PathType Leaf) {$ArgsList += @('--policy',$Policy)}
if (Test-Path -LiteralPath $Review -PathType Leaf) {$ArgsList += @('--review',$Review)}
if ($NoRestore) {$ArgsList += '--no-restore'}
if ($ExecuteApproved) {
    Write-Warning 'Enabled commands execute real project code on copies. This is not OS isolation. Review paths, fixtures, dependencies and side effects; use an isolated Windows VM for unsafe/untrusted workloads.'
    $ArgsList += '--approve-execution'
    $Python = "$env:LOCALAPPDATA\kOA-Audit-Tools\python\Scripts\python.exe"
    if (Test-Path -LiteralPath $Python -PathType Leaf) {$ArgsList += @('--python',$Python)}
    $Node = "$env:ProgramFiles\nodejs\node.exe"
    if (Test-Path -LiteralPath $Node -PathType Leaf) {$ArgsList += @('--node',$Node)}
}
Push-Location $PSScriptRoot
try {
    py @ArgsList
    if ($LASTEXITCODE -ne 0) {throw 'Supplementary audit failed; no ZIP produced'}
    $Params = @{Campaign=$Campaign;QualityDir=$QualityDir;EvidenceDirs=$EvidenceDirs;Register=$Register;Out=$Out}
    if ($Baseline) {$Params.Baseline=$Baseline}
    & "$PSScriptRoot\EXPORT-IA.ps1" @Params
}
finally {Pop-Location}
Write-Host "Quality evidence: $QualityDir" -ForegroundColor Cyan
Write-Host "AI ZIP: $Out" -ForegroundColor Green
