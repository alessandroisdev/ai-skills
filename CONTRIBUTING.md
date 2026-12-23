# Contribuindo

Obrigado por ajudar! Este guia cobre como criar ou alterar uma skill.

## Estrutura de uma skill

```text
skills/<nome-da-skill>/
├── SKILL.md        # obrigatório
├── references/     # opcional: documentos carregados sob demanda
├── scripts/        # opcional: scripts executáveis (preferir biblioteca padrão)
└── assets/         # opcional: modelos, exemplos
```

O `SKILL.md` começa com frontmatter YAML:

```markdown
---
name: nome-da-skill
description: >-
  O que a skill faz e QUANDO usar. Inclua palavras que o usuário diria
  ao pedir esse tipo de tarefa.
---

# Título

Instruções...
```

## Regras

- `name`: igual ao nome da pasta; minúsculas, números e hífens; até 64 caracteres; sem as palavras `claude` ou `anthropic`.
- `description`: até 1024 caracteres, sem `<` ou `>`. É o que o Claude usa para decidir quando carregar a skill — seja específico sobre o gatilho.
- Mantenha o `SKILL.md` enxuto (idealmente < 500 linhas); mova detalhes para `references/` e cite-os no corpo.
- Escreva em pt-BR, no imperativo, com critérios verificáveis.
- Scripts não devem exigir dependências externas nem acessar a rede sem necessidade explícita.
- Nada de segredos, dados pessoais ou código proprietário em exemplos.

## Checklist do PR

1. `python scripts/validate.py` passa sem erros.
2. Skill nova? Atualize a tabela e a contagem no `README.md`, `docs/AGENTS.md`, `docs/COMANDOS.md` e o `CHANGELOG.md`.
3. Mudança relevante? Aumente `version` em `.claude-plugin/plugin.json` e `.claude-plugin/marketplace.json` (SemVer) — é assim que o Claude Code detecta atualizações.
4. Testou a skill em pelo menos uma tarefa real e descreveu o resultado no PR.

## Publicando uma versão

1. Atualize versões e `CHANGELOG.md`.
2. Crie e envie a tag: `git tag v1.1.0 && git push origin v1.1.0`.
3. O workflow de release gera os `.zip` de cada skill e anexa à Release no GitHub.
