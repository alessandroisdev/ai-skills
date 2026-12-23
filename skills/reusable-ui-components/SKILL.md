---
name: reusable-ui-components
description: >-
  Aplica Componentes UI reutilizáveis em Blade, React, Vue, formulários, cards, tabs e tabelas. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Componentes UI reutilizáveis

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a Blade, React, Vue, formulários, cards, tabs e tabelas, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Compare páginas equivalentes e inventarie componentes, slots, props e estilos existentes.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Reutilize componentes canônicos para botões, campos, tabs, cards, diálogos e tabelas; preserve valores, uploads e erros ao alternar abas; use tokens e props tipadas.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não crie componentes paralelos nem altere páginas de referência sem necessidade; não esconda funcionalidades no mobile.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Compare páginas reais; teste teclado, foco, estados, formulários, uploads e viewports de 320 a 1920 CSS px.
Execute os testes e verificações disponíveis no projeto. Para frontend, valide no navegador quando disponível, incluindo responsividade e acessibilidade WCAG 2.2 AA aplicável. Não invente resultados.

## 5. Checklist e Definition of Done
- [ ] Referências e consumidores identificados.
- [ ] Padrão aplicado com justificativa semântica.
- [ ] Contratos, segurança e comportamento preservados.
- [ ] Restrições específicas desta skill verificadas.
- [ ] Testes relevantes executados e resultados registrados.
- [ ] Exceções, limitações e pendências documentadas.
Use N/A com justificativa. Não marque itens não verificados.

## 6. Relatório final
Informe achados com evidências, decisões, arquivos alterados, consumidores afetados, testes executados, resultados, limitações e próximos passos. Registre decisões arquiteturais relevantes conforme padrão documental existente.
