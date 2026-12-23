# AI Skills — Engenharia de Software

Coleção de **20 skills** em português (pt-BR) que ensinam o Claude a aplicar princípios de design, padrões de arquitetura e auditorias de qualidade no seu código — Laravel, frontend (Blade, React, Vue), APIs, Design System e prontidão para produção.

Funciona no **Claude Code** (como plugin ou cópia de pastas), no **Claude.ai** (upload de `.zip`) e em qualquer agente compatível com o formato aberto de [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) (`SKILL.md`).

> **O que é uma skill?** Uma pasta com um `SKILL.md` (instruções + metadados) e, opcionalmente, scripts e referências. O Claude lê só o nome e a descrição de cada skill e carrega o conteúdo completo apenas quando a tarefa pede — então ter várias instaladas não pesa no contexto.

---

## Skills incluídas

### Princípios de design

| Skill | Quando usar |
| --- | --- |
| [`principle-of-least-astonishment`](skills/principle-of-least-astonishment/SKILL.md) | Interfaces, APIs, comandos e comportamentos previsíveis e consistentes |
| [`tesler-law-complexity`](skills/tesler-law-complexity/SKILL.md) | Encapsular complexidade repetida em componentes, serviços e fluxos |
| [`dry-principle`](skills/dry-principle/SKILL.md) | Eliminar duplicação de conhecimento e regras de negócio |
| [`single-source-of-truth`](skills/single-source-of-truth/SKILL.md) | Uma fonte autoritativa para dados, regras, configurações e contratos |
| [`separation-of-concerns`](skills/separation-of-concerns/SKILL.md) | Fronteiras entre apresentação, aplicação, domínio e infraestrutura |
| [`single-responsibility-principle`](skills/single-responsibility-principle/SKILL.md) | Coesão de classes, funções e componentes |
| [`rule-of-three`](skills/rule-of-three/SKILL.md) | Decidir quando uma duplicação merece abstração |

### Backend / Laravel

| Skill | Quando usar |
| --- | --- |
| [`action-class-pattern`](skills/action-class-pattern/SKILL.md) | Casos de uso em Action Classes (controllers, jobs, commands) |
| [`query-reusability`](skills/query-reusability/SKILL.md) | Scopes Eloquent, query objects, filtros e consultas complexas |
| [`validation-and-value-objects`](skills/validation-and-value-objects/SKILL.md) | Form Requests, DTOs, Value Objects e invariantes de domínio |
| [`api-contract-standardization`](skills/api-contract-standardization/SKILL.md) | Contratos REST, JsonResource, erros e paginação padronizados |
| [`enum-state-management`](skills/enum-state-management/SKILL.md) | Enums, status, ciclos de vida e máquinas de estado |

### Frontend

| Skill | Quando usar |
| --- | --- |
| [`atomic-design`](skills/atomic-design/SKILL.md) | Componentização e composição de interfaces |
| [`design-tokens`](skills/design-tokens/SKILL.md) | Cores, tipografia, espaçamento e temas em tokens (CSS/SCSS) |
| [`reusable-ui-components`](skills/reusable-ui-components/SKILL.md) | Botões, campos, tabs, cards, diálogos e tabelas reutilizáveis |
| [`centralized-http-client`](skills/centralized-http-client/SKILL.md) | Cliente HTTP único (fetch/Axios), tratamento de erros e retry |

### Qualidade e auditoria

| Skill | Quando usar |
| --- | --- |
| [`code-quality-enforcement`](skills/code-quality-enforcement/SKILL.md) | Linting, análise estática, testes e CI (Pint, PHPStan, ESLint, TS…) |
| [`architecture-consistency-audit`](skills/architecture-consistency-audit/SKILL.md) | Auditoria transversal de arquitetura e plano de refatoração |
| [`audit-design-system`](skills/audit-design-system/SKILL.md) | Auditoria completa de Design System com nota 0–100 e relatórios HTML/MD/JSON |
| [`website-production-readiness`](skills/website-production-readiness/SKILL.md) | Checklist de produção: segurança, SEO, acessibilidade, performance, privacidade |

---

## Instalação

Escolha **uma** das opções abaixo.

### 1. Claude Code — como plugin (recomendado)

Dentro do Claude Code, rode:

```text
/plugin marketplace add alessandroisdev/ai-skills
/plugin install engineering-skills@ai-skills
```

Pronto: as 20 skills ficam disponíveis em todos os seus projetos. Para atualizar depois:

```text
/plugin marketplace update ai-skills
```

Para remover: `/plugin uninstall engineering-skills@ai-skills`.

> **Para times:** adicione ao `.claude/settings.json` do projeto para que todos recebam o plugin automaticamente:
>
> ```json
> {
>   "extraKnownMarketplaces": {
>     "ai-skills": { "source": { "source": "github", "repo": "alessandroisdev/ai-skills" } }
>   },
>   "enabledPlugins": { "engineering-skills@ai-skills": true }
> }
> ```

### 2. Claude Code — script de instalação

Copia as pastas das skills para `~/.claude/skills` (todas as sessões) ou `.claude/skills` (só o projeto atual). Útil se você quer escolher skills individuais ou versioná-las junto com o projeto.

**macOS / Linux / WSL / Git Bash**

```sh
# todas as skills, para o seu usuário
curl -fsSL https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.sh | sh

# só no projeto atual
curl -fsSL https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.sh | sh -s -- --project

# apenas algumas
curl -fsSL https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.sh | sh -s -- design-tokens dry-principle
```

**Windows (PowerShell)**

```powershell
# todas as skills, para o seu usuário
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.ps1)))

# só no projeto atual
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.ps1))) -Project

# apenas algumas
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.ps1))) -Skills design-tokens,dry-principle
```

Se preferir clonar antes: `git clone https://github.com/alessandroisdev/ai-skills.git` e rode `./install.sh` ou `.\install.ps1` de dentro da pasta.

### 3. Claude Code — cópia manual

Copie a pasta da skill desejada (de [`skills/`](skills/)) para um destes lugares:

| Local | Alcance |
| --- | --- |
| `~/.claude/skills/<nome-da-skill>/` | Todos os seus projetos |
| `<seu-projeto>/.claude/skills/<nome-da-skill>/` | Só aquele projeto (pode ser commitado para o time) |

Reinicie o Claude Code para carregar.

### 4. Claude.ai (web, desktop e mobile)

1. Baixe o `.zip` da skill na página de [**Releases**](https://github.com/alessandroisdev/ai-skills/releases) — ou gere localmente com `python scripts/package.py`.
2. No Claude.ai, abra **Configurações → Capacidades** e confirme que a execução de código está ativada.
3. Na seção **Skills**, clique em **Fazer upload de skill** e envie o `.zip`.
4. Repita para cada skill que quiser (o upload é feito uma skill por vez).

> Skills no Claude.ai estão disponíveis nos planos pagos; em contas Team/Enterprise o administrador pode precisar liberar o recurso.

### 5. Outros agentes

As skills seguem o formato aberto `SKILL.md`, então funcionam em outros agentes que o suportam (por exemplo, o Codex: copie as pastas para `~/.codex/skills/`). Consulte a documentação do seu agente para o diretório correto.

---

## Como usar

Na maioria dos casos você **não precisa chamar nada**: o Claude identifica pela descrição quando uma skill é relevante e a carrega sozinho. Basta pedir normalmente:

```text
Refatore o OrderController extraindo os casos de uso para Actions.
Audite o Design System deste projeto e gere a nota.
Revise o checkout antes do deploy em produção.
```

Para forçar uma skill específica:

- **Claude Code:** digite `/` + nome da skill — por exemplo `/design-tokens` (instalação manual) ou `/engineering-skills:design-tokens` (instalação via plugin).
- **Qualquer interface:** mencione-a no pedido — *"Use a skill `rule-of-three` para avaliar estas duplicações."*

Prompts prontos para cada skill estão em [`docs/COMANDOS.md`](docs/COMANDOS.md) — incluindo a **auditoria completa de engenharia** (discovery → auditoria → plano → implementação → homologação → registro) e a **normalização do frontend**.

### Tornar as skills obrigatórias no seu projeto (opcional)

Para que o Claude **sempre** consulte as skills pertinentes antes de alterar código, copie o conteúdo de [`docs/AGENTS.md`](docs/AGENTS.md) para o `CLAUDE.md` do seu projeto (ou `AGENTS.md`, em outros agentes), sem sobrescrever o que já existe.

### Requisitos

- As skills são instruções em Markdown — não exigem dependências.
- [`audit-design-system`](skills/audit-design-system/) inclui scripts em **Python 3** (só biblioteca padrão) para inventário e geração de relatórios. Sem Python, a skill ainda funciona, aplicando o cálculo manualmente.

---

## Estrutura do repositório

```text
.
├── .claude-plugin/
│   ├── marketplace.json     # catálogo do marketplace (/plugin marketplace add)
│   └── plugin.json          # manifesto do plugin engineering-skills
├── skills/
│   └── <nome-da-skill>/
│       ├── SKILL.md         # instruções + frontmatter (name, description)
│       └── ...              # referências, scripts e assets opcionais
├── docs/
│   ├── AGENTS.md            # bloco para CLAUDE.md / AGENTS.md do seu projeto
│   └── COMANDOS.md          # prompts prontos por skill
├── scripts/
│   ├── validate.py          # valida frontmatter e manifestos
│   └── package.py           # gera dist/<skill>.zip para o Claude.ai
├── install.sh / install.ps1 # instaladores para o Claude Code
└── .github/workflows/       # CI (validação) e release (zips)
```

---

## Contribuindo

Sugestões, correções e novas skills são bem-vindas. Veja [CONTRIBUTING.md](CONTRIBUTING.md) para o padrão de escrita e o checklist antes do PR.

## Licença

[MIT](LICENSE) © Alessandro Souza
