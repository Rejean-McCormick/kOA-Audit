[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Campaign,
    [string]$Baseline,
    [string]$QualityDir,
    [string[]]$EvidenceDirs = @(),
    [string]$Register = "$env:LOCALAPPDATA\kOA-Audit-Extended\anomaly-register.json",
    [string]$Out = "$HOME\Downloads\kOA-AI-Evidence-$(Get-Date -Format 'yyyyMMdd-HHmmss')-$PID.zip"
)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$Root = $PSScriptRoot
$Params = @('-3','-X','utf8','-m','koa_audit.campaign','ai-export','--campaign',$Campaign,'--out',$Out)
if ($Baseline) { $Params += @('--baseline',$Baseline) }
if ($QualityDir) { $Params += @('--quality-dir',$QualityDir) }
if ($Register -and (Test-Path -LiteralPath $Register -PathType Leaf)) {
    $Params += @('--register',$Register)
} else { Write-Warning 'Anomaly register not supplied or missing; export will record the gap.' }
foreach ($Dir in $EvidenceDirs) {
    if (!(Test-Path -LiteralPath $Dir -PathType Container)) {
        Write-Warning "Evidence directory missing: $Dir (recorded as a gap)"
    }
    $Params += @('--evidence-dir',$Dir)
}
Push-Location $Root
try {
    py @Params
    if ($LASTEXITCODE -ne 0) { throw 'AI ZIP export failed' }
} finally { Pop-Location }
Write-Host "PRIVATE ZIP: $Out" -ForegroundColor Green
