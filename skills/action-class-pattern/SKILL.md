---
name: action-class-pattern
description: >-
  Aplica Action Classes em casos de uso Laravel, controllers, jobs e commands. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Action Classes

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a casos de uso Laravel, controllers, jobs e commands, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Localize casos de uso e transações existentes; identifique entradas, saídas e efeitos.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Use Actions nomeadas por verbo e entidade, execute tipado ou invocação conforme projeto; injete dependências; defina fronteira transacional, autorização e idempotência quando aplicável.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não acople Action a Request HTTP; não duplique autorização nem dispare efeitos externos antes de commit sem estratégia.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste sucesso, falha, rollback, concorrência e chamadas por diferentes adaptadores.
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
