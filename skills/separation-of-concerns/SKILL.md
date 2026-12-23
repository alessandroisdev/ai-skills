---
name: separation-of-concerns
description: >-
  Aplica Separation of Concerns em fronteiras entre apresentação, aplicação, domínio e infraestrutura. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Separation of Concerns

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a fronteiras entre apresentação, aplicação, domínio e infraestrutura, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Mapeie dependências, controllers, jobs, views e regras misturadas.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Separe transporte, autorização, orquestração, domínio e persistência conforme arquitetura existente; mantenha dependências explícitas.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não imponha repositories sobre Eloquent sem necessidade nem crie camadas vazias.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste domínio isolado, integração de persistência e contratos HTTP.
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
