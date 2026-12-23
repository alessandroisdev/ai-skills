---
name: validation-and-value-objects
description: >-
  Aplica Validação, DTOs e Value Objects em Form Requests, entradas, invariantes e tipos de domínio. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Validação, DTOs e Value Objects

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a Form Requests, entradas, invariantes e tipos de domínio, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Mapeie validação de transporte, autorização e invariantes de domínio.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Use Form Requests para HTTP, DTOs tipados para transferência e Value Objects imutáveis para invariantes; compartilhe regras equivalentes; use decimal ou unidades monetárias inteiras conforme domínio.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não use float para dinheiro; não confunda DTO com validação; preserve diferenças entre create, update e PATCH.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste limites, entradas inválidas, precisão, unicidade contextual e autorização.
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
