param(
    [switch]$ForceDownload,
    [switch]$Clean
)

$ErrorActionPreference = 'Stop'

$workspaceRoot = Split-Path -Parent $PSScriptRoot
$toolsRoot = Join-Path $workspaceRoot '.tools'
$jdkZip = Join-Path $toolsRoot 'jdk11.zip'
$mavenZip = Join-Path $toolsRoot 'maven.zip'
$jdkRoot = Join-Path $toolsRoot 'jdk11'
$mavenRoot = Join-Path $toolsRoot 'maven'
$repoRoot = Join-Path $workspaceRoot 'vendor\eastmod_codeConverter_meco'

$jdkUrl = 'https://github.com/adoptium/temurin11-binaries/releases/download/jdk-11.0.30%2B7/OpenJDK11U-jdk_x64_windows_hotspot_11.0.30_7.zip'
$mavenUrl = 'https://archive.apache.org/dist/maven/maven-3/3.9.9/binaries/apache-maven-3.9.9-bin.zip'

function Ensure-Directory {
    param([string]$Path)
    if (-not (Test-Path $Path)) {
        New-Item -ItemType Directory -Path $Path | Out-Null
    }
}

function Download-IfNeeded {
    param(
        [string]$Url,
        [string]$Destination,
        [switch]$Force
    )

    if ($Force -and (Test-Path $Destination)) {
        Remove-Item -Force $Destination
    }

    if (-not (Test-Path $Destination)) {
        Write-Host "Downloading $Url"
        Invoke-WebRequest -Uri $Url -OutFile $Destination
    }
}

function Expand-ZipFresh {
    param(
        [string]$ZipPath,
        [string]$Destination,
        [switch]$Force
    )

    if ($Force -and (Test-Path $Destination)) {
        Remove-Item -Recurse -Force $Destination
    }

    Ensure-Directory $Destination
    Expand-Archive -Path $ZipPath -DestinationPath $Destination -Force
}

Ensure-Directory $toolsRoot

Download-IfNeeded -Url $jdkUrl -Destination $jdkZip -Force:$ForceDownload
Download-IfNeeded -Url $mavenUrl -Destination $mavenZip -Force:$ForceDownload

if ($ForceDownload -or -not (Test-Path (Join-Path $jdkRoot 'jdk-11.0.30+7\bin\java.exe'))) {
    Expand-ZipFresh -ZipPath $jdkZip -Destination $jdkRoot -Force
}

if ($ForceDownload -or -not (Test-Path (Join-Path $mavenRoot 'apache-maven-3.9.9\bin\mvn.cmd'))) {
    Expand-ZipFresh -ZipPath $mavenZip -Destination $mavenRoot -Force
}

$javaHome = Join-Path $jdkRoot 'jdk-11.0.30+7'
$mavenCmd = Join-Path $mavenRoot 'apache-maven-3.9.9\bin\mvn.cmd'

if (-not (Test-Path $repoRoot)) {
    throw "Local MECO repository not found: $repoRoot"
}

if ($Clean) {
    & $mavenCmd '-q' 'clean' | Out-Host
}

Push-Location $repoRoot
try {
    $env:JAVA_HOME = $javaHome
    $env:Path = "$javaHome\bin;$env:Path"

    & $mavenCmd '-q' '-DskipTests' 'compile' | Out-Host
    & $mavenCmd '-q' '-DskipTests' 'dependency:build-classpath' '-Dmdep.outputFile=target/classpath.txt' | Out-Host

    $classpathFile = Join-Path $repoRoot 'target\classpath.txt'
    $classesDir = Join-Path $repoRoot 'target\classes'
    if (-not (Test-Path $classesDir)) {
        throw "Compile completed without target/classes."
    }
    if (-not (Test-Path $classpathFile)) {
        throw "Classpath generation completed without target/classpath.txt."
    }

    Write-Host ''
    Write-Host 'Local MECO build is ready.'
    Write-Host "JAVA_HOME: $javaHome"
    Write-Host "Classes:   $classesDir"
    Write-Host "Classpath: $classpathFile"
}
finally {
    Pop-Location
}