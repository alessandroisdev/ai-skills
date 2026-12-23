# Comandos para agentes

Os comandos abaixo são prompts textuais, não comandos de terminal. Cole-os no chat do Claude (ou de outro agente) delimitando o escopo — por exemplo, "no módulo de pedidos".

No Claude Code, cada skill também pode ser chamada diretamente pelo nome: `/design-tokens`, `/dry-principle` etc. (instaladas via plugin, aparecem como `/engineering-skills:design-tokens`).

## Auditoria completa de engenharia

Realize uma auditoria completa de engenharia de software do projeto, utilizando obrigatoriamente a skill `architecture-consistency-audit` como coordenadora das demais skills.

### Objetivo

Identificar e eliminar inconsistências arquiteturais, duplicações semânticas, componentes paralelos, comportamentos divergentes e violações dos padrões de engenharia estabelecidos.

### Skills de frontend

- `jakob-law-frontend` _(opcional — não incluída neste repositório; use se estiver instalada)_
- `principle-of-least-astonishment`
- `tesler-law-complexity`
- `atomic-design`
- `design-tokens`
- `reusable-ui-components`

### Skills de backend

- `dry-principle`
- `single-source-of-truth`
- `separation-of-concerns`
- `single-responsibility-principle`
- `rule-of-three`

### Skills de implementação

- `action-class-pattern`
- `query-reusability`
- `validation-and-value-objects`
- `api-contract-standardization`
- `enum-state-management`
- `centralized-http-client`

### Governança

- `code-quality-enforcement`
- `architecture-consistency-audit`
- `audit-design-system`
- `website-production-readiness`

### Etapa 1 — Discovery

Analise integralmente a arquitetura, documentação, ADRs, módulos, componentes, serviços, Actions, Models, Controllers, Form Requests, Enums, DTOs, Value Objects, APIs e testes.

Identifique os padrões canônicos existentes.

Não modifique arquivos nesta etapa.

### Etapa 2 — Auditoria

Identifique:

- Regras de negócio duplicadas;
- Componentes visualmente ou funcionalmente divergentes;
- Formulários inconsistentes;
- Consultas repetidas;
- Validações divergentes;
- Estados representados por strings mágicas;
- Violações de responsabilidade única;
- Acoplamento excessivo;
- Contratos de API inconsistentes;
- Clientes HTTP paralelos;
- Problemas de responsividade;
- Problemas de acessibilidade;
- Ausência de testes;
- Violações dos padrões documentados.

Classifique os problemas como Critical, High, Medium ou Low.

Para cada problema, apresente localização, evidência, princípio violado, impacto, solução proposta e critério de aceitação.

### Etapa 3 — Plano de normalização

Elabore um plano incremental de correção.

Identifique dependências, riscos, consumidores afetados, estratégias de migração e testes necessários.

Não proponha reescritas completas quando uma refatoração incremental for suficiente.

Aguarde aprovação antes de iniciar alterações estruturais.

### Etapa 4 — Implementação

Após aprovação, execute as correções conforme o plano.

Preserve integralmente as funcionalidades, regras de negócio, contratos, permissões, integrações, auditoria e isolamento multi-tenant.

Reutilize os componentes e padrões canônicos existentes.

### Etapa 5 — Homologação

Execute os testes automatizados, análise estática, linting e validações de frontend disponíveis.

Valide os fluxos reais pelo navegador quando possível.

Não considere o trabalho concluído apenas porque o código compila.

### Etapa 6 — Registro

Atualize a documentação, roadmap, checklist, ADRs e registros técnicos conforme o padrão existente no projeto.

Apresente os arquivos alterados, problemas corrigidos, testes executados, evidências, limitações e pendências.

Não declare conclusão integral enquanto existirem problemas críticos ou critérios obrigatórios não verificados.

## Normalização do frontend

Utilize conjuntamente as skills:

- `jakob-law-frontend` _(opcional — não incluída neste repositório; use se estiver instalada)_;
- `principle-of-least-astonishment`;
- `tesler-law-complexity`;
- `atomic-design`;
- `design-tokens`;
- `reusable-ui-components`;
- `dry-principle`;
- `single-source-of-truth`;
- `code-quality-enforcement`;
- `audit-design-system`.

Realize uma análise de consistência de todo o frontend do sistema.

Identifique componentes que desempenham a mesma função, mas possuem implementações, estilos ou comportamentos diferentes.

Analise especialmente:

- Layouts;
- Cabeçalhos;
- Formulários;
- Cards;
- Tabs;
- Botões;
- Inputs;
- Selects;
- Tabelas;
- Paginação;
- Filtros;
- Modais;
- Diálogos de confirmação;
- Toasts;
- Alertas;
- Uploads;
- Estados de carregamento;
- Estados vazios;
- Mensagens de erro;
- Navegação;
- Responsividade.

Identifique a implementação canônica de cada componente e normalize seus consumidores.

Não crie um novo design system. Utilize o existente como fonte de verdade, corrigindo-o quando houver problemas comprovados.

Elimine implementações paralelas injustificadas.

Preserve todas as funcionalidades, permissões, integrações e regras de negócio.

Valide o resultado em desktop, tablet e mobile, execute testes de regressão e registre evidências antes e depois.

Atualize a documentação técnica e os registros de desenvolvimento conforme o padrão do projeto.

## Princípio da Menor Surpresa

Utilize a skill `principle-of-least-astonishment` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Padronize confirmação, navegação, feedback, nomenclatura, erros e efeitos colaterais. Preserve contratos públicos; documente exceções. Registre evidências e limitações.

## Lei de Tesler

Utilize a skill `tesler-law-complexity` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Encapsule máscaras, estados assíncronos, validação de apresentação e orquestração em abstrações coesas; mantenha decisões de domínio explícitas. Registre evidências e limitações.

## Atomic Design

Utilize a skill `atomic-design` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Componha botões e inputs em campos; campos em formulários; formulários em templates. Use slots e props tipadas; preserve semântica e responsividade. Registre evidências e limitações.

## Design Tokens

Utilize a skill `design-tokens` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Centralize cores, tipografia, espaçamento, bordas, sombras e movimento em tokens primitivos e semânticos; mapeie componentes aos tokens. Registre evidências e limitações.

## DRY

Utilize a skill `dry-principle` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Extraia regras semanticamente idênticas para abstrações coesas; migre consumidores e preserve contratos. Registre evidências e limitações.

## Single Source of Truth

Utilize a skill `single-source-of-truth` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Defina fonte autoritativa por regra ou dado; derive projeções, labels e metadados; sincronize contratos via API ou geração de tipos. Registre evidências e limitações.

## Separation of Concerns

Utilize a skill `separation-of-concerns` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Separe transporte, autorização, orquestração, domínio e persistência conforme arquitetura existente; mantenha dependências explícitas. Registre evidências e limitações.

## Single Responsibility Principle

Utilize a skill `single-responsibility-principle` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Separe responsabilidades que mudam por razões distintas; mantenha operações coesas e interfaces pequenas. Registre evidências e limitações.

## Regra dos Três

Utilize a skill `rule-of-three` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Na primeira ocorrência implemente claramente; na segunda registre similaridade; na terceira avalie e extraia se houver equivalência. Antecipe extração de invariantes críticos. Registre evidências e limitações.

## Action Classes

Utilize a skill `action-class-pattern` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use Actions nomeadas por verbo e entidade, execute tipado ou invocação conforme projeto; injete dependências; defina fronteira transacional, autorização e idempotência quando aplicável. Registre evidências e limitações.

## Consultas reutilizáveis

Utilize a skill `query-reusability` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use scopes para predicados coesos e query objects para consultas complexas; preserve composição, paginação e eager loading. Registre evidências e limitações.

## Validação, DTOs e Value Objects

Utilize a skill `validation-and-value-objects` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use Form Requests para HTTP, DTOs tipados para transferência e Value Objects imutáveis para invariantes; compartilhe regras equivalentes; use decimal ou unidades monetárias inteiras conforme domínio. Registre evidências e limitações.

## Contratos de API

Utilize a skill `api-contract-standardization` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use JsonResource e contratos documentados; padronize erros, campos, tipos e paginação; mantenha compatibilidade ou migração versionada. Registre evidências e limitações.

## Enums e transições de estado

Utilize a skill `enum-state-management` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use PHP backed enums quando apropriado; centralize transições e invariantes; derive tipos frontend e traduções; mantenha metadados visuais na camada adequada. Registre evidências e limitações.

## Componentes UI reutilizáveis

Utilize a skill `reusable-ui-components` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Reutilize componentes canônicos para botões, campos, tabs, cards, diálogos e tabelas; preserve valores, uploads e erros ao alternar abas; use tokens e props tipadas. Registre evidências e limitações.

## Cliente HTTP centralizado

Utilize a skill `centralized-http-client` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Centralize transporte, serialização e normalização de erros; trate 401, 403, 422, 429 e 5xx; permita cancelamento e políticas explícitas de retry; deixe feedback contextual ao consumidor. Registre evidências e limitações.

## Quality Gates

Utilize a skill `code-quality-enforcement` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Use Pint, PHPStan/Larastan, PHPUnit/Pest, ESLint e TypeScript conforme stack; integre verificações ao CI; trate regressões e documente dívida existente. Registre evidências e limitações.

## Auditoria de consistência arquitetural

Utilize a skill `architecture-consistency-audit` no escopo solicitado. Analise as referências existentes, aplique suas diretrizes, preserve contratos e execute a validação prevista. Classifique achados por impacto e evidência; selecione skills pertinentes; proponha plano incremental, migração de consumidores e testes; implemente apenas no escopo autorizado. Registre evidências e limitações.

## Auditoria de Design System

Utilize a skill `audit-design-system` para auditar todo o projeto. Mapeie stack, rotas, componentes, tokens e estilos realmente carregados; aplique a rubrica completa; catalogue todas as inconsistências comprovadas com evidência; gere a nota com `scripts/report.py` e entregue relatórios Markdown, HTML e JSON. Em reauditoria, compare com a auditoria anterior usando a mesma rubrica e escopo. Registre evidências e limitações.

## Prontidão para produção

Utilize a skill `website-production-readiness` no escopo solicitado. Audite, implemente e verifique segurança, deploy, SEO, acessibilidade, privacidade, performance, conversão e resiliência operacional antes do release. Classifique bloqueadores, corrija apenas no escopo autorizado e registre evidências e limitações.
