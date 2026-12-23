# Contrato e cálculo da avaliação (versão 1.0.0)

## Entrada

Copiar `assets/assessment-template.json` para fora da skill. Preencher todos os campos obrigatórios. Não modificar a rubrica nem redistribuir pesos manualmente. Fonte de verdade: `rubric.json`.

- Identidade: project_id estável, run_id único, date em YYYY-MM-DD, revision commit/versão+dirty ou "desconhecida", scope_key e baseline_key estáveis conforme metodologia, scope e baseline descritivos, limitations (lista de strings), coverage_manifest (caminho relativo ao relatório do mapa de cobertura/rotas).
- Cada critério da rubrica aparece exatamente uma vez. `status` = assessed (universo conhecido), unknown (universo não quantificável), na (inaplicável justificado). Para assessed, contagens inteiras não negativas de pass, partial, fail, unknown e soma positiva; universe_key fingerprint de IDs estáveis, manifest referência ao anexo com cada unidade, nota e evidência; evidence lista de âncoras/resultados concretos. Para unknown/na, contagens zero; notas obrigatórias para ambas e evidência de inaplicabilidade em na. Não usar na para falta de acesso, ausência de DS quando deveria existir, ausência de documentação ou falta de testes.
- Cada unidade recebe pass = conforme integralmente, partial = atende parte de requisitos independentes verificáveis sem falhar em requisito essencial (explicar precisamente quais), fail = requisito essencial violado ou maioria/componente essencial ausente, unknown = sem evidência suficiente. Não transformar unknown em partial; quando não for possível decidir se a unidade cumpre requisitos essenciais, unknown. Uma unidade é contada uma vez por critério; não estimar denominadores.
- Manifesto por critério: tabela/JSON de IDs de unidade, resultado, razões, referência de evidência, achado(s), exceção se existente. Pode ser agrupado por faixa/lista enumerada de IDs com mesma evidência, sem extrapolar amostra. Para critérios mistos, uma inspeção parcial estática não prova todos os estados runtime. Para status assessed com unidades pass/partial/fail, exigir evidência, notas quando partial, e findings para partial/fail. Para critérios apenas com unknown, declarar bloqueio.
- Critérios sem universo mensurável ficam unknown mesmo se alguns defeitos já encontrados; registrar achados comprovados. Achados ativos têm id estável, criterion primário, related_criteria lista, severity, title, locations (lista não vazia), evidence, rule, impact, cause, recommendation, acceptance, effort (P/M/G), dependencies (lista de IDs), before, after. before/after podem ser vazios se exemplo inviável; explicar em recommendation.
- Rechecks: usar em nova rodada com anterior. Cada objeto `{"id":"DS-001","status":"resolved","evidence":"..."}`. Status permitido resolved, persistent, reopened, unverified, out_of_scope. Um achado atual com ID de histórico precisa constar na lista findings e recheck persistent/reopened; um achado ausente sem resolução explícita vira unverified, nunca resolved. Resolved/out_of_scope exigem evidência atual e não podem coexistir com finding atual. Reopened apenas se antes resolved/out_of_scope; se antes persistente, persistent. Histórico acompanha IDs resolvidos para detectar reabertura.

## Fórmula

Pesos absolutos somam 100. Descartar peso de critérios NA devidamente justificados e renormalizar sobre peso aplicável W. Se W=0, erro (há critérios sempre aplicáveis). Para critério assessed com total N:
- conformidade garantida q = (pass + 0,5 × partial)/N
- cobertura c = (pass + partial + fail)/N
- potencial máximo h = q + unknown/N
Para unknown: q=0, c=0, h=1. Para NA: excluir de W. Calcular dimensões e total com os mesmos pesos e renormalização.
- nota verificada (limite inferior) = 100 × Σ(w×q)/W
- cobertura = 100 × Σ(w×c)/W
- limite superior = 100 × Σ(w×h)/W
- nota observada entre itens verificados = 100 × Σ(w×q)/Σ(w×c), ou nula se nada foi verificado.
- Pontuação conclusiva apenas com 100% de cobertura nos critérios aplicáveis. Se não, rotular **provisória**, inclusive quando nota observada alta; desconhecimento reduz limite inferior e amplia intervalo, não é uma falha confirmada. Não mascarar ausência de informação com aprovação. Não reduzir automaticamente por severidade; exibir riscos críticos separadamente mesmo com nota excelente.
- Arredondar aos centésimos (half-up), classificar pelo valor exibido. Sem bônus subjetivos. Se dimensão toda NA, nota nula e indicar NA.
- Faixas: [0,40) 🔴 Muito ruim; [40,60) 🟠 Ruim; [60,75) 🟡 Regular; [75,90) 🟢 Bom; [90,100] 🔵 Excelente. Usar texto e número junto à cor, não depender apenas de cor. Cores hex na rubrica. Fundo amarelo com texto escuro; demais badges com texto branco.

## Evolução

Comparabilidade exige mesmo projeto, rubric_version, scope_key, baseline_key, status NA e universe_key dos critérios. Critérios unknown sem universo tornam a comparação incerta, não comparável. Cobertura diferente impede interpretar delta como qualidade real mesmo com universo igual. Exibir nota anterior, atual, delta descritivo em pontos, diferença de cobertura, notas por dimensão e razões de não comparabilidade; incluir regressões, resoluções, novos, persistentes e não verificados. Nenhuma resolução automática por simples ausência de achado. Usar história anterior exportada pelo gerador (assessment.json); arquivar todas as rodadas. Pode haver novos IDs ao mudar universo; não forçar comparabilidade.
