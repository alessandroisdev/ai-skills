<!--
Copie o conteúdo abaixo para o CLAUDE.md (Claude Code) ou AGENTS.md (outros agentes)
do seu projeto, sem sobrescrever as instruções que já existem.
Prompts prontos de auditoria e normalização: docs/COMANDOS.md.
-->

# Engineering Standards

Antes de qualquer alteração, consulte as skills pertinentes ao escopo. Em auditorias, normalizações e refatorações transversais, utilize `architecture-consistency-audit` como coordenadora das demais skills.

## Frontend

- `jakob-law-frontend` _(opcional, instalada separadamente)_: obrigatória em tarefas de interface quando estiver disponível.
- `principle-of-least-astonishment`: obrigatória em tarefas relacionadas a interfaces, APIs, comandos e comportamentos equivalentes.
- `tesler-law-complexity`: obrigatória em tarefas relacionadas a complexidade repetida em componentes, serviços e fluxos.
- `atomic-design`: obrigatória em tarefas relacionadas a componentização e composição de interfaces.
- `design-tokens`: obrigatória em tarefas relacionadas a CSS, SCSS, temas e decisões visuais.
- `reusable-ui-components`: obrigatória em tarefas relacionadas a Blade, React, Vue, formulários, cards, tabs e tabelas.

## Backend

- `dry-principle`: obrigatória em tarefas relacionadas a duplicação de conhecimento e regras de negócio.
- `single-source-of-truth`: obrigatória em tarefas relacionadas a dados, regras, configurações e contratos.
- `separation-of-concerns`: obrigatória em tarefas relacionadas a fronteiras entre apresentação, aplicação, domínio e infraestrutura.
- `single-responsibility-principle`: obrigatória em tarefas relacionadas a coesão de classes, funções e componentes.
- `rule-of-three`: obrigatória em tarefas relacionadas a duplicações recorrentes e decisão de abstração.

## Implementação

- `action-class-pattern`: obrigatória em tarefas relacionadas a casos de uso Laravel, controllers, jobs e commands.
- `query-reusability`: obrigatória em tarefas relacionadas a Eloquent, filtros, scopes e consultas complexas.
- `validation-and-value-objects`: obrigatória em tarefas relacionadas a Form Requests, entradas, invariantes e tipos de domínio.
- `api-contract-standardization`: obrigatória em tarefas relacionadas a endpoints REST, Resources e clientes.
- `enum-state-management`: obrigatória em tarefas relacionadas a status, ciclos de vida e máquinas de estado.
- `centralized-http-client`: obrigatória em tarefas relacionadas a fetch, Axios, APIs e feedback assíncrono.

## Governança

- `code-quality-enforcement`: obrigatória em tarefas relacionadas a linting, análise estática, testes e CI.
- `architecture-consistency-audit`: obrigatória em tarefas relacionadas a auditoria transversal, normalização e refatoração.
- `audit-design-system`: obrigatória em auditorias de Design System, consistência de UI/UX e reauditorias de interface.
- `website-production-readiness`: obrigatória antes de releases, em revisões de segurança e ao preparar sites ou SaaS públicos para produção.

## Fluxo de trabalho

1. **Discovery:** analise arquitetura, documentação, ADRs e padrões canônicos existentes antes de propor mudanças. Não modifique arquivos nesta etapa.
2. **Auditoria:** classifique problemas como Critical, High, Medium ou Low, com localização, evidência, princípio violado, impacto, solução proposta e critério de aceitação.
3. **Plano:** prefira refatoração incremental a reescritas completas; identifique dependências, riscos, consumidores afetados, migração e testes. Aguarde aprovação antes de alterações estruturais.
4. **Implementação:** reutilize componentes e padrões canônicos; não crie implementações paralelas nem um novo design system quando já houver um.
5. **Homologação:** execute testes, análise estática, linting e validações de frontend disponíveis; valide fluxos reais no navegador quando possível. Compilar não significa concluído.
6. **Registro:** atualize documentação, roadmap, checklist e ADRs conforme o padrão do projeto; apresente arquivos alterados, testes executados, evidências, limitações e pendências.

## Regras gerais

Preserve segurança, acessibilidade, funcionalidades, contratos, permissões, integrações, auditoria, isolamento multi-tenant e regras de negócio. Reutilize padrões existentes quando adequados; não perpetue falhas. Evite abstração prematura. Em conflitos, documente a decisão. Registre evidências e não declare testes não executados. Não declare conclusão integral enquanto existirem problemas críticos ou critérios obrigatórios não verificados. Se uma skill estiver indisponível, informe a limitação.
