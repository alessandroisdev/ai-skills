# Metodologia de auditoria

## Sumário
1. Escopo e referência
2. Inventários e rastreamento
3. Análise estática
4. Validação em runtime
5. Evidência e documentação
6. Reauditoria e encerramento

## 1. Escopo e referência

Registrar identificador estável do projeto, raiz relativa, branch/commit (se disponível), data ISO, alterações não commitadas, alvos, módulos, idiomas, temas, papéis, dispositivos e canais UI. Separar superfície própria de dependências e conteúdo gerado. Incluir aplicações de monorepo, layouts, componentes compartilhados, admin, portal, site, checkout, onboarding, autenticação, estados 403/404/500, e-mails e impressão se fizerem parte do contrato de UI. Não incluir APIs sem renderização, mas rastrear templates/respostas utilizadas na UI. Não inferir ausência de interface pela extensão.

Criar `scope_key` estável que represente conjunto de alvos/limites e `baseline_key` que represente referência normativa (versão ou fingerprint do contrato, não hash de todo o código). Usar os mesmos valores na próxima auditoria se escopo e referência iguais; modificar quando realmente mudarem. Documentar fontes: design specs, decisões, tokens, componentes registrados, Storybook/documentação, convenções explícitas, testes e padrões observados. Se fontes discordarem, indicar autoridade e conflito; não escolher por gosto. Não transformar convenções de facto em política retroativa sem dizer que são inferidas. Quando DS não existe formalmente, avaliar critérios de ausência de governança e tokens com evidência; para consistência, inferir grupos de equivalência observáveis e declarar confiança. Recomendações novas não são regras já violadas.

## 2. Inventários e rastreamento

1. Ler estrutura, manifests, locks, entrada do servidor/client, templates, arquivos de componentes, rotas estáticas/dinâmicas, configs de bundling e CSS.
2. Montar inventário de superfícies: ID de rota/template, módulo, layout, papéis, tema, idiomas, dispositivos, estados, componente(s), modo de validação, status. Um pathname dinâmico conta por template + variante de comportamento relevante, não por cada registro.
3. Montar inventário de DS: token primitivo/semântico/componente, fonte, valor, alias, tema, consumidores, componente canônico, props/slots/variantes/estados, padrões de layout, fontes de acessibilidade, documentação/testes.
4. Mapear usos concretos (instância num template/arquivo, seletor, rota derivada) e componentes equivalentes. Distinguir ponto de origem de milhares de renderizações derivadas; contar unidade conforme rubrica, não DOM duplicado sem sentido.
5. Definir unidade e conjunto de avaliação de cada critério ANTES de pontuar. Exemplo: `C09: 34 instâncias de botão elegíveis em 12 templates, IDs por path+âncora lógica`. Guardar IDs em manifesto (JSON/CSV). Para cada critério, declarar `universe_key` estável (hash de IDs ordenados e regras de elegibilidade; por exemplo SHA-256 de linhas UTF-8 ordenadas). Não confundir hash de conteúdo com universo. Mudança de linha não muda ID lógico. Quando um critério tem verificação global, universo de uma unidade (ex.: documentação de contribuição).
6. Reconciliar scanner com busca ampla: rotas geradas no backend, classes dinâmicas, componentes via CMS, strings HTML, styles inline/script, templates em formatos não reconhecidos, estilos em JS/Dart/Python/Ruby/Java/C# etc. Registrar excluídos, razões e lacunas. Nunca enviar arquivo de configuração sensível ao relatório.

## 3. Análise estática

Examinar fluxo import/export/compilação, cascading layers, reset, specificity, override, custom properties, theme selectors, CSS modules, scoped styles, utility configurations, design token transformations, variantes, CSS-in-JS e estilos injetados. Determinar valores efetivos e proveniência; raw hex, px, inline styles, !important, z-index alto ou utilitário arbitrário são pistas, não defeitos automaticamente (tokens primitivos, overrides legítimos, SVG, medidas intrínsecas, third-party adapters).

Comparar apenas elementos de mesma função semântica e contexto; variações propositais com contrato não são inconsistência. Examinar duplicação/reuso e contratos, componentes de formulário, feedback, empty/loading/error, estados de teclado, layout, navegação, tabelas, paginação, modais e overlays, grids, densidade, locale, visualização de dados, impressão. Verificar distinção de primário/secundário/destrutivo, estrutura semântica, labels, icons, foco, sensibilidade de movimento e legibilidade. Verificar integração de biblioteca, overrides, documentação, testes de regressão e governança.

## 4. Validação em runtime

Usar ambiente local/dev ou staging autorizado, preferir dados sintéticos. Ler AGENTS/instruções e comandos de projeto antes de executar; não rodar scripts de origem desconhecida nem instalar pacotes sem autorização; não modificar registros reais. Verificar build e testes já disponíveis, registrar comando e resultado. Não presumir que um selector CSS resolve estado real.

Matriz mínima adaptável: viewport estreito (320 e/ou 375 CSS px), tablet (~768), desktop (~1440), zoom/reflow e texto ampliado conforme contrato; tema claro/escuro e white-label existentes; teclado Tab/Shift+Tab/Enter/Escape e foco visível, overlays e restauração; locale maior/RTL quando suportado; normal, hover, focus, active, disabled, loading, empty, error, success, sem permissão, dados longos/zero e falhas de rede simuladas de forma não destrutiva; estados críticos de CRUD, filtros, login, configurações. Testar contraste com cores computadas incluindo transparências e fundo real, alvos de clique, nomes acessíveis e semântica, leitura e navegação. Usar análise de acessibilidade automatizada instalada quando disponível além de testes manuais. Não usar apenas screenshot para contraste, teclado ou comportamento.

Preservar contexto do usuário e privacidade em screenshots; anotar viewport, rota, papel, tema, data, estado, comando. Marcar estado/rota inacessível como desconhecido, não presumir aprovado. Se não houver runtime, verificar o que fonte realmente prova e identificar critérios runtime/mistos parcialmente ou não verificados; jamais declarar uma simulação como teste real.

## 5. Evidência e documentação

Evidência mínima: arquivo relativo e faixa de linhas / declaração+âncora, ou rota e estado+viewport, comando/resultado e artefato quando disponível; explicar interpretação em relação ao contrato. Classificar pass/partial/fail por unidade; evidências positivas e negativas, limites do teste. Para grande volume, anexar lista de ocorrências e manifesto por unidade, não omitir detalhes. Cada achado aponta a critério(s), ID estável, localização, evidência, impacto, ação, aceitação. Marcar pistas não confirmadas em notas, nunca como falha. Segregar exceções formalmente aprovadas e sua validade.

Manter relatório executável: resumo executivo, escopo, baseline, cobertura, metodologia, nota/intervalo, dimensões, evidências, achados por severidade com antes/depois, backlog com dependências, ordem de execução e critérios de aceitação, histórico e limitações. Gerador em scripts/report.py cobre estrutura; anexos podem complementar.

## 6. Reauditoria e encerramento

Não reutilizar conclusões antigas como evidência nova. Buscar relatório JSON anterior e trilha de unidades; comparar versão, projeto, universo, scope_key, baseline_key, aplicabilidade e cobertura. Reavaliar todos os critérios; preservar IDs de achados e registrar resolução explícita com prova atual. Quando módulos são removidos, classificar fora do escopo e explicar; quando não inspecionados, não verificado. Novos achados/regressões devem aparecer. Quando escopo, universo ou baseline mudam, delta bruto descritivo, não comparável; recomputar baseline equivalentes somente se fontes antigas e critério idêntico permitirem, como análise separada. Em rodadas equivalentes enfatizar evolução da cobertura além da nota: o lower bound sobe também quando se verificam itens, mesmo sem alteração de código. Concluir com lista de entregáveis, principais prioridades e testes necessários para a próxima rodada.
