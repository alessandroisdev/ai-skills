# Engineering Standards

Antes de qualquer alteração, consulte as skills pertinentes ao escopo. Para auditorias transversais, utilize `architecture-consistency-audit`.

- `principle-of-least-astonishment`: obrigatória em tarefas relacionadas a interfaces, APIs, comandos e comportamentos equivalentes.
- `tesler-law-complexity`: obrigatória em tarefas relacionadas a complexidade repetida em componentes, serviços e fluxos.
- `atomic-design`: obrigatória em tarefas relacionadas a componentização e composição de interfaces.
- `design-tokens`: obrigatória em tarefas relacionadas a CSS, SCSS, temas e decisões visuais.
- `dry-principle`: obrigatória em tarefas relacionadas a duplicação de conhecimento e regras de negócio.
- `single-source-of-truth`: obrigatória em tarefas relacionadas a dados, regras, configurações e contratos.
- `separation-of-concerns`: obrigatória em tarefas relacionadas a fronteiras entre apresentação, aplicação, domínio e infraestrutura.
- `single-responsibility-principle`: obrigatória em tarefas relacionadas a coesão de classes, funções e componentes.
- `rule-of-three`: obrigatória em tarefas relacionadas a duplicações recorrentes e decisão de abstração.
- `action-class-pattern`: obrigatória em tarefas relacionadas a casos de uso Laravel, controllers, jobs e commands.
- `query-reusability`: obrigatória em tarefas relacionadas a Eloquent, filtros, scopes e consultas complexas.
- `validation-and-value-objects`: obrigatória em tarefas relacionadas a Form Requests, entradas, invariantes e tipos de domínio.
- `api-contract-standardization`: obrigatória em tarefas relacionadas a endpoints REST, Resources e clientes.
- `enum-state-management`: obrigatória em tarefas relacionadas a status, ciclos de vida e máquinas de estado.
- `reusable-ui-components`: obrigatória em tarefas relacionadas a Blade, React, Vue, formulários, cards, tabs e tabelas.
- `centralized-http-client`: obrigatória em tarefas relacionadas a fetch, Axios, APIs e feedback assíncrono.
- `code-quality-enforcement`: obrigatória em tarefas relacionadas a linting, análise estática, testes e CI.
- `architecture-consistency-audit`: obrigatória em tarefas relacionadas a auditoria transversal, normalização e refatoração.
- `audit-design-system`: obrigatória em auditorias de Design System, consistência de UI/UX e reauditorias de interface.
- `website-production-readiness`: obrigatória antes de releases, em revisões de segurança e ao preparar sites ou SaaS públicos para produção.

Preserve segurança, acessibilidade, contratos e regras de negócio. Reutilize padrões existentes quando adequados; não perpetue falhas. Evite abstração prematura. Em conflitos, documente a decisão. Execute quality gates disponíveis, registre evidências e não declare testes não executados. Se uma skill estiver indisponível, informe a limitação. Incorpore estas instruções ao `CLAUDE.md` (Claude Code) ou `AGENTS.md` (outros agentes) existente sem sobrescrevê-lo.
