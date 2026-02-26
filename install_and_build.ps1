# Script PowerShell para Instalar INNO Setup e Compilar Instalador Bot TCE

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  Bot TCE E-Sfinge - Auto Installer" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se rodando como Admin
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")

if (-not $isAdmin) {
    Write-Host "[AVISO] Este script precisa rodar como Admin" -ForegroundColor Yellow
    Write-Host "Reiniciando com privilégios de Admin..." -ForegroundColor Yellow
    Start-Process powershell -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs
    exit
}

Write-Host "[1/3] Verificando INNO Setup..." -ForegroundColor Green

$innoPath32 = "C:\Program Files (x86)\Inno Setup 6"
$innoPath64 = "C:\Program Files\Inno Setup 6"
$isccPath = $null

if (Test-Path "$innoPath32\iscc.exe") {
    $isccPath = "$innoPath32\iscc.exe"
    Write-Host "[OK] INNO Setup encontrado em Program Files (x86)" -ForegroundColor Green
} elseif (Test-Path "$innoPath64\iscc.exe") {
    $isccPath = "$innoPath64\iscc.exe"
    Write-Host "[OK] INNO Setup encontrado em Program Files" -ForegroundColor Green
} else {
    Write-Host "[INSTALANDO] INNO Setup..." -ForegroundColor Yellow
    
    # Tentar com winget
    try {
        Write-Host "Tentando via WinGet..." -ForegroundColor Cyan
        winget install --id JRSoftware.InnoSetup --silent --accept-package-agreements --accept-source-agreements
        Start-Sleep -Seconds 5
        
        if (Test-Path "$innoPath32\iscc.exe") {
            $isccPath = "$innoPath32\iscc.exe"
            Write-Host "[OK] INNO Setup instalado com sucesso!" -ForegroundColor Green
        } else {
            throw "WinGet falhou"
        }
    } catch {
        Write-Host "[ERRO] WinGet nao disponivel ou falhou" -ForegroundColor Red
        Write-Host ""
        Write-Host "Opcoes manuais:" -ForegroundColor Yellow
        Write-Host "1. Baixar INNO Setup: https://jrsoftware.org/isdl.php" -ForegroundColor Yellow
        Write-Host "2. Instalar normalmente" -ForegroundColor Yellow
        Write-Host "3. Executar este script novamente" -ForegroundColor Yellow
        Write-Host ""
        Read-Host "Pressione ENTER para abrir o site de download"
        Start-Process "https://jrsoftware.org/isdl.php"
        exit 1
    }
}

Write-Host ""
Write-Host "[2/3] Compilando instalador..." -ForegroundColor Green

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Definition
$issFile = Join-Path $scriptRoot "BotTCE.iss"
$exePath = Join-Path $scriptRoot "dist\BotTCE.exe"

if (-not (Test-Path $exePath)) {
    Write-Host "[ERRO] BotTCE.exe nao encontrado!" -ForegroundColor Red
    Write-Host "Execute primeiro: pyinstaller launcher.py --onefile" -ForegroundColor Red
    Read-Host "Pressione ENTER para sair"
    exit 1
}

if (-not (Test-Path $issFile)) {
    Write-Host "[ERRO] BotTCE.iss nao encontrado!" -ForegroundColor Red
    exit 1
}

# Compilar
& $isccPath "$issFile"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "[OK] Instalador compilado!" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Arquivo: $(Join-Path $scriptRoot "dist\BotTCE-Setup.exe")" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "[3/3] Proximas acoes:" -ForegroundColor Green
    Write-Host "1. Teste BotTCE-Setup.exe em uma VM" -ForegroundColor Green
    Write-Host "2. Distribua para clientes" -ForegroundColor Green
    Write-Host ""
} else {
    Write-Host "[ERRO] Falha ao compilar!" -ForegroundColor Red
    exit 1
}

Read-Host "Pressione ENTER para sair"
