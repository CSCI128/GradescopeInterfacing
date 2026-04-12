# USAGE: .\pullAutograders.ps1 Studio1
param([string]$StudioName)

$RepoName = "PublicAutograders"
$TargetDir = "Studios"
$Url = "https://github.com/CSCI128/$RepoName/tarball/main"
$TempFile = "temp_repo.tar.gz"

Write-Host "Downloading $StudioName..." -ForegroundColor Cyan

# Create directory if it doesn't exist
if (!(Test-Path $TargetDir)) { New-Item -ItemType Directory -Path $TargetDir }

# Download and extract using native tar (available in Win 10/11)
curl.exe -L $Url -o $TempFile
tar.exe -xz -f $TempFile -C $TargetDir --strip-components=2 "*/$StudioName/"
Remove-Item $TempFile

if (Test-Path "$TargetDir/$StudioName") {
    Write-Host "Success! Contents of $StudioName:" -ForegroundColor Green
    Get-ChildItem "$TargetDir/$StudioName"
} else {
    Write-Error "Error: Could not find folder '$StudioName' in the repository."
}