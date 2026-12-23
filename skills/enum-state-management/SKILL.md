---
name: enum-state-management
description: >-
  Aplica Enums e transições de estado em status, ciclos de vida e máquinas de estado. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Enums e transições de estado

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a status, ciclos de vida e máquinas de estado, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Mapeie valores persistidos, transições, permissões e consumidores.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Use PHP backed enums quando apropriado; centralize transições e invariantes; derive tipos frontend e traduções; mantenha metadados visuais na camada adequada.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não altere valores persistidos sem migração; não confie em estado enviado pelo cliente; enum não substitui máquina de estado complexa.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste transições válidas e inválidas, concorrência, serialização e compatibilidade.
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
