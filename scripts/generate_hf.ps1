<#
.SYNOPSIS
Generate an exercise image using the free Hugging Face Inference API.

.EXAMPLE
$env:HF_TOKEN = "hf_xxxxxxxxxxxxxxxxxxxxx"
.\scripts\generate_hf.ps1 -Prompt "3D greyscale anatomical male figure..." -OutFile "exercises\back\lat-pulldown\media\end.jpg"
#>

param(
    [Parameter(Mandatory = $true)]
    [string]$Prompt,

    [Parameter(Mandatory = $true)]
    [string]$OutFile,

    [string]$Model = "black-forest-labs/FLUX.1-schnell",

    [string]$Token = $env:HF_TOKEN
)

if ([string]::IsNullOrWhiteSpace($Token)) {
    Write-Error "Missing HF_TOKEN. Set `$env:HF_TOKEN = 'hf_...' (get a free token at https://huggingface.co/settings/tokens)."
    exit 1
}

$parent = Split-Path -Parent $OutFile
if ($parent) {
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
}

$uri = "https://router.huggingface.co/hf-inference/models/$Model"
$headers = @{
    "Authorization" = "Bearer $Token"
    "Content-Type"  = "application/json"
}
$body = @{
    inputs = $Prompt
} | ConvertTo-Json -Compress

Write-Host "Generating image with $Model..."
Invoke-WebRequest -Uri $uri -Method Post -Headers $headers -Body $body -OutFile $OutFile

if (Test-Path $OutFile) {
    $size = (Get-Item $OutFile).Length
    Write-Host "Saved $OutFile ($size bytes)"
}
