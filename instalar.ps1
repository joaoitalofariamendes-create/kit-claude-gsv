# Kit Claude GSV: instala ou atualiza neste PC as skills, plugins, agentes e a economia de uso (caveman + RTK) do João,
# e os programas de que eles precisam (Git, GitHub CLI, Python + bibliotecas, Node, uv, FFmpeg, Java, RTK).
# Pode rodar de novo quando quiser: só instala o que falta e atualiza o que veio do kit, sem apagar o resto.
# Uso: dois cliques em INSTALAR.bat, ou: powershell -ExecutionPolicy Bypass -File instalar.ps1
#   -Casa <pasta>    instala noutra pasta em vez da casa do usuário (teste, sem mexer no Claude deste PC)
#   -SemProgramas    pula programas, plugins, REA e editonny (só copia arquivos e mescla a configuração)
param([string]$Casa = $HOME, [switch]$SemProgramas)
# Continue: no PowerShell 5.1, Stop + 2>&1 derruba o script a cada aviso de programa externo; erros conferidos um a um
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$Kit = $PSScriptRoot
$Claude = Join-Path $Casa '.claude'
$Problemas = New-Object System.Collections.Generic.List[string]

function Passo($m) { Write-Host "`n== $m" -ForegroundColor Cyan }
function Aviso($m) { Write-Host "!! $m" -ForegroundColor Yellow; $Problemas.Add($m) }
function Recarregar-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
}
function Instalar($id, $comando) {
    # winget: primeiro só para este usuário (sem senha de administrador); se não der, para o PC todo
    if ($comando -and (Get-Command $comando -ErrorAction SilentlyContinue)) { Write-Host "$comando já instalado"; return }
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { Aviso "sem winget neste Windows: instale $id à mão"; return }
    Write-Host "Instalando $id..."
    $a = @('install', '-e', '--id', $id, '--source', 'winget', '--silent', '--accept-package-agreements', '--accept-source-agreements')
    winget @a --scope user | Out-Host
    if ($LASTEXITCODE -ne 0) { winget @a | Out-Host }
    Recarregar-Path
    if ($comando -and -not (Get-Command $comando -ErrorAction SilentlyContinue)) {
        Aviso "$id não ficou disponível ($comando). Feche e abra o terminal e rode de novo; se persistir, instale à mão."
    }
}
function Achar-Python {
    foreach ($c in 'py -3', 'python') {
        $exe, $extra = $c -split ' ', 2
        if (-not (Get-Command $exe -ErrorAction SilentlyContinue)) { continue }
        $args2 = @(); if ($extra) { $args2 = @($extra) }
        try { $v = & $exe @args2 -c "import sys; print(sys.executable if sys.version_info >= (3, 10) else '')" 2>$null } catch { continue }
        if ($v -and "$v".Trim() -and "$v".Trim() -notmatch 'WindowsApps') { return "$v".Trim() }
    }
    Get-ChildItem "$env:LOCALAPPDATA\Programs\Python\Python3*\python.exe", "$env:ProgramFiles\Python3*\python.exe" -ErrorAction SilentlyContinue |
        Sort-Object FullName -Descending | Select-Object -First 1 -ExpandProperty FullName
}

Write-Host "Kit: $Kit"
Write-Host "Claude deste usuário: $Claude"

# 1) Programas
if (-not $SemProgramas) {
    Passo 'Programas'
    Instalar 'Git.Git' 'git'
    Instalar 'GitHub.cli' 'gh'
    Instalar 'OpenJS.NodeJS.LTS' 'node'
    Instalar 'astral-sh.uv' 'uv'
    Instalar 'Gyan.FFmpeg' 'ffmpeg'
    Instalar 'EclipseAdoptium.Temurin.21.JRE' 'java'
    Instalar 'rtk-ai.rtk' 'rtk'
    # o git usa o login do GitHub CLI: assim 'git pull' do kit (repositório privado) funciona
    if (Get-Command gh -ErrorAction SilentlyContinue) { gh auth status *> $null; if ($LASTEXITCODE -eq 0) { gh auth setup-git } }
}
$py = Achar-Python
if (-not $py -and -not $SemProgramas) { Instalar 'Python.Python.3.12' $null; Recarregar-Path; $py = Achar-Python }
if (-not $py) { Write-Host '!! Python 3.10+ não encontrado. Instale em python.org (marque "Add python.exe to PATH") e rode de novo.' -ForegroundColor Red; exit 1 }
Write-Host "Python: $py"

if (-not $SemProgramas) {
    Passo 'Bibliotecas Python (planilhas, PDF, PDF em texto, PowerPoint, Excel, grafo de código)'
    & $py -m pip install --disable-pip-version-check --upgrade openpyxl pandas pdfplumber pypdf pypdfium2 pillow pywin32 python-pptx graphifyy pymupdf pymupdf4llm | Out-Host
    & $py -c "import openpyxl, pandas, pdfplumber, pypdf, pypdfium2, PIL, win32com.client, pptx, graphify, pymupdf, pymupdf4llm; print('bibliotecas OK')"
    if ($LASTEXITCODE -ne 0) { Aviso 'alguma biblioteca Python não importou (veja a mensagem acima)' }

    Passo 'Claude Code no terminal'
    if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
        powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol = 'Tls12'; irm https://claude.ai/install.ps1 | iex"
        $env:Path += ";$HOME\.local\bin"
    }
    if (-not (Get-Command claude -ErrorAction SilentlyContinue)) { Aviso 'comando claude não encontrado: plugins não foram instalados' }
}

# 2) Skills, agentes e comandos (só as pastas que o kit traz; o resto de ~/.claude fica como está)
Passo 'Skills, agentes e comandos'
foreach ($sub in 'skills', 'agents', 'commands') { New-Item -ItemType Directory -Force (Join-Path $Claude $sub) | Out-Null }
$carimbo = Get-Date -Format 'yyyyMMdd-HHmmss'
$manifesto = Join-Path $Claude 'kit-claude-gsv.json'
$doKit = @()
if (Test-Path $manifesto) { $doKit = @((Get-Content $manifesto -Raw -Encoding UTF8 | ConvertFrom-Json).skills) }
$skills = Get-ChildItem (Join-Path $Kit 'skills') -Directory
foreach ($s in $skills) {
    $destino = Join-Path (Join-Path $Claude 'skills') $s.Name
    $item = Get-Item $destino -ErrorAction SilentlyContinue
    if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        # link/junction para outra pasta: tira só o link, sem apagar o que ele aponta
        [IO.Directory]::Delete($destino)
    } elseif ($item -and ($doKit -notcontains $s.Name)) {
        # skill com o mesmo nome que não veio do kit: guarda a dele antes
        # fica fora de skills\ para o Claude não carregar duas skills com o mesmo nome
        $guarda = Join-Path $Claude "kit-backup\$carimbo"
        New-Item -ItemType Directory -Force $guarda | Out-Null
        Move-Item $destino (Join-Path $guarda $s.Name) -ErrorAction Stop
        Write-Host "skill $($s.Name) que já existia foi guardada em $guarda"
    }
    robocopy $s.FullName $destino /MIR /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { Aviso "falha ao copiar a skill $($s.Name)" }
}
Copy-Item (Join-Path $Kit 'agents\*.md') (Join-Path $Claude 'agents') -Force -ErrorAction Stop
Copy-Item (Join-Path $Kit 'commands\*.md') (Join-Path $Claude 'commands') -Force -ErrorAction Stop
@{ skills = @($skills.Name); atualizado = (Get-Date -Format s); kit = $Kit } | ConvertTo-Json | Set-Content $manifesto -Encoding UTF8
Write-Host "$($skills.Count) skills, $(@(Get-ChildItem (Join-Path $Kit 'agents') -Filter *.md).Count) agentes, caveman"

# 3) CLAUDE.md (caveman + RTK + regras) e hook do RTK no settings.json
Passo 'Economia de uso: caveman + RTK + PDF em texto'
& $py -X utf8 (Join-Path $Kit 'tools\mesclar_config.py') $Claude $Kit
if ($LASTEXITCODE -ne 0) { Aviso 'falha ao mesclar CLAUDE.md/settings.json' }

if (-not $SemProgramas -and (Get-Command claude -ErrorAction SilentlyContinue)) {
    # 4) Plugins
    Passo 'Plugins'
    foreach ($linha in Get-Content (Join-Path $Kit 'config\plugins.txt') -Encoding UTF8) {
        $p = $linha.Trim()
        if (-not $p -or $p.StartsWith('#')) { continue }
        $tipo, $nome = $p -split '\s+', 2
        if ($tipo -eq 'marketplace') {
            claude plugin marketplace add $nome 2>&1 | Out-Host   # já existir não é erro
        } else {
            claude plugin install $nome --scope user 2>&1 | Out-Host
            if ($LASTEXITCODE -ne 0) { Aviso "plugin $nome não instalou" }
            claude plugin enable $nome --scope user 2>&1 | Out-Null
        }
    }

    # 5) REA (engenharia reversa: skills reverse-engineer-anything e craft-anything)
    Passo 'REA'
    npx -y rea-agents@latest setup --client claude_code --yes 2>&1 | Out-Host
    if ($LASTEXITCODE -ne 0) { Aviso 'REA não configurou (só afeta engenharia reversa)' }

    # 6) editonny (edição de vídeo; ~1 GB com os vídeos de cena)
    Passo 'editonny'
    $repoEd = Join-Path $Casa 'repos\editonny'
    if (Test-Path (Join-Path $repoEd '.git')) { git -C $repoEd pull --ff-only 2>&1 | Out-Host }
    else { git clone --depth 1 https://github.com/soumatheusgomes/editonny $repoEd 2>&1 | Out-Host }
    if (Test-Path (Join-Path $repoEd 'install.py')) {
        & $py -X utf8 (Join-Path $Kit 'tools\editonny_instalar.py') $repoEd --target claude 2>&1 | Out-Host
        if ($LASTEXITCODE -ne 0) { Aviso 'editonny não instalou (só afeta edição de vídeo)' }
    } else { Aviso 'editonny não baixou (só afeta edição de vídeo)' }
}

# 7) Conferência
Passo 'Conferência'
$ok = @(Get-ChildItem (Join-Path $Claude 'skills') -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }).Count
Write-Host "skills com SKILL.md em $Claude\skills: $ok"
if (Select-String -Path (Join-Path $Claude 'CLAUDE.md') -Pattern 'kit-claude-gsv:inicio' -Quiet) { Write-Host 'CLAUDE.md com bloco do kit: OK' } else { Aviso 'CLAUDE.md sem o bloco do kit' }
if (Select-String -Path (Join-Path $Claude 'settings.json') -Pattern 'pdf_md.py' -Quiet -ErrorAction SilentlyContinue) { Write-Host 'hook do PDF (pdf-md): OK' } else { Aviso 'hook do PDF (pdf-md) não ligado: PDF será lido sem conversão' }
if (-not $SemProgramas) {
    foreach ($c in 'git', 'gh', 'node', 'uv', 'ffmpeg', 'java', 'rtk', 'claude') {
        if (Get-Command $c -ErrorAction SilentlyContinue) { Write-Host "$c`: OK" } else { Aviso "$c não encontrado" }
    }
    if (Get-Command claude -ErrorAction SilentlyContinue) { claude plugin list 2>&1 | Out-Host }
}

if ($Problemas.Count) {
    Write-Host "`nTerminou com $($Problemas.Count) aviso(s):" -ForegroundColor Yellow
    $Problemas | ForEach-Object { Write-Host " - $_" -ForegroundColor Yellow }
} else { Write-Host "`nTudo instalado." -ForegroundColor Green }
Write-Host 'Feche e abra o Claude Code (ou o VS Code) para carregar tudo. Guia de uso: skills\kit-claude-gsv\GUIA.md (ou peça ao Claude: "como eu uso o kit").'
