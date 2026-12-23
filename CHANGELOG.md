# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [SemVer](https://semver.org/lang/pt-BR/).

## [1.0.1] - 2026-12-22

### Adicionado

- `docs/COMANDOS.md`: comandos "Auditoria completa de engenharia" (6 etapas, coordenada por `architecture-consistency-audit`) e "Normalização do frontend".

### Alterado

- `docs/AGENTS.md`: skills agrupadas em Frontend, Backend, Implementação e Governança; `architecture-consistency-audit` como coordenadora; `jakob-law-frontend` como opcional; nova seção de fluxo de trabalho.
- README cita os novos comandos.

## [1.0.0] - 2026-12-22

### Adicionado

- 20 skills: princípios de design, padrões Laravel, frontend, quality gates e auditorias.
- Plugin e marketplace do Claude Code (`.claude-plugin/`).
- Instaladores `install.sh` e `install.ps1`.
- Scripts `scripts/validate.py` e `scripts/package.py` (zips para o Claude.ai).
- CI de validação e workflow de release com os zips de cada skill.
- `docs/AGENTS.md` e `docs/COMANDOS.md` cobrindo todas as skills.

[1.0.1]: https://github.com/alessandroisdev/ai-skills/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/alessandroisdev/ai-skills/releases/tag/v1.0.0
