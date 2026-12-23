<#
.SYNOPSIS
  Instala as skills no Claude Code (Windows / PowerShell).

.EXAMPLE
  .\install.ps1                                   # todas, em ~\.claude\skills (pessoal)
  .\install.ps1 -Project                          # todas, em .\.claude\skills (projeto atual)
  .\install.ps1 -Skills design-tokens,dry-principle

.EXAMPLE
  # Sem clonar:
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.ps1)))
  # com parametros: ... ))) -Project
#>
param(
  [string[]]$Skills = @(),
  [switch]$Project,
  [string]$Dest = ""
)

$ErrorActionPreference = "Stop"
$Repo = "https://github.com/alessandroisdev/ai-skills.git"

if (-not $Dest) {
  if ($Project) { $Dest = Join-Path (Get-Location) ".claude\skills" }
  else { $Dest = Join-Path $HOME ".claude\skills" }
}

# Usa o repositorio local quando o script roda de dentro dele; senao, clona.
$tmp = $null
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot ".claude-plugin\plugin.json"))) {
  $Src = Join-Path $PSScriptRoot "skills"
} else {
  if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "git e necessario." }
  $tmp = Join-Path ([IO.Path]::GetTempPath()) ("ai-skills-" + [guid]::NewGuid())
  git clone --depth 1 --quiet $Repo $tmp
  $Src = Join-Path $tmp "skills"
}

try {
  New-Item -ItemType Directory -Force -Path $Dest | Out-Null
  if ($Skills.Count -eq 0) {
    $Skills = Get-ChildItem $Src -Directory |
      Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } |
      ForEach-Object Name
  }

  $count = 0
  foreach ($name in $Skills) {
    $from = Join-Path $Src $name
    if (-not (Test-Path (Join-Path $from "SKILL.md"))) {
      Write-Warning "skill '$name' nao existe, ignorada."
      continue
    }
    $to = Join-Path $Dest $name
    if (Test-Path $to) { Remove-Item -Recurse -Force $to }
    Copy-Item -Recurse $from $to
    Write-Host "ok  $name"
    $count++
  }

  Write-Host "$count skill(s) instalada(s) em $Dest"
  Write-Host "Reinicie o Claude Code (ou abra uma nova sessao) para carrega-las."
} finally {
  if ($tmp -and (Test-Path $tmp)) { Remove-Item -Recurse -Force $tmp }
}
