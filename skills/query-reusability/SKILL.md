---
name: query-reusability
description: >-
  Aplica Consultas reutilizáveis em Eloquent, filtros, scopes e consultas complexas. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Consultas reutilizáveis

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a Eloquent, filtros, scopes e consultas complexas, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Identifique predicados repetidos, escopo de tenant, permissões e planos de execução.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Use scopes para predicados coesos e query objects para consultas complexas; preserve composição, paginação e eager loading.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não remova filtros de tenant, sigilo ou soft delete; evite SQL concatenado e N+1.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste isolamento entre tenants, filtros combinados, paginação e desempenho quando mensurável.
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
