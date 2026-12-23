---
name: rule-of-three
description: >-
  Aplica Regra dos Três em duplicações recorrentes e decisão de abstração. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Regra dos Três

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a duplicações recorrentes e decisão de abstração, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Identifique ocorrências e compare semântica, variações e probabilidade de evolução conjunta.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Na primeira ocorrência implemente claramente; na segunda registre similaridade; na terceira avalie e extraia se houver equivalência. Antecipe extração de invariantes críticos.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não espere três ocorrências para corrigir duplicação de segurança; não force abstração de domínios diferentes.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Registre ocorrências, decisão e testes de regressão dos consumidores.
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
