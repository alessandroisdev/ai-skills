---
name: centralized-http-client
description: >-
  Aplica Cliente HTTP centralizado em fetch, Axios, APIs e feedback assíncrono. Use ao criar, revisar,
  manter ou refatorar software relacionado a esse escopo.
---

# Cliente HTTP centralizado

## Objetivo e ativação
Atue como engenheiro de software sênior. Aplique este princípio a fetch, Axios, APIs e feedback assíncrono, respeitando requisitos, arquitetura e convenções do projeto. Use em implementação, revisão e auditoria; em auditoria somente leitura, não modifique arquivos.

## 1. Discovery obrigatório
Inventarie chamadas, autenticação, CSRF, timeouts, erros e cancelamento.
Leia AGENTS.md, ADRs, documentação, testes e implementações de referência disponíveis. Identifique arquivos e consumidores concretos antes de propor mudanças.

## 2. Implementação
Centralize transporte, serialização e normalização de erros; trate 401, 403, 422, 429 e 5xx; permita cancelamento e políticas explícitas de retry; deixe feedback contextual ao consumidor.
Prefira recursos existentes do framework e componentes canônicos. Preserve contratos, regras de negócio, RBAC, isolamento multi-tenant e integridade dos dados. Faça alterações incrementais e proporcionais ao escopo.

## 3. Restrições e exceções
Não repita mutações sem idempotência; não exponha tokens em logs; não gere toasts duplicados nem redirecionamentos em loop.
Justifique exceções com evidência, impacto, alternativas e estratégia de validação. Não introduza dependências ou alterações públicas incompatíveis sem autorização.

## 4. Validação
Teste expiração de sessão, validação, falhas de rede, cancelamento e requisições concorrentes.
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
