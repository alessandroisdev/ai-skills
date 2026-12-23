---
name: tesler-law-complexity
description: >-
  Aplica Lei de Tesler em complexidade repetida em componentes, serviços e fluxos. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Lei de Tesler

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a complexidade repetida em componentes, serviços e fluxos, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Mapeie complexidade essencial e acidental; identifique quem atualmente precisa administrá-la.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Encapsule máscaras, estados assíncronos, validação de apresentação e orquestração em abstrações coesas; mantenha decisões de domínio explícitas.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não esconda falhas, permissões ou efeitos colaterais em helpers genéricos.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Verifique redução de decisões repetidas, tratamento de falhas e clareza da API da abstração.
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
