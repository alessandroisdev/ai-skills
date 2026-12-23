# Achados e feedback técnico

## Severidade
- **Crítica**: impede fluxo essencial ou exclui usuários em fluxo essencial, causa perda de informação ou torna ação destrutiva de alto impacto ambígua. Priorizar imediatamente; justificar impacto comprovado.
- **Alta**: falha recorrente/sistêmica com efeito forte em uso, acessibilidade, entendimento ou manutenção; ou fluxo importante comprometido.
- **Média**: inconsistência localizada ou dívida relevante com alternativa viável.
- **Baixa**: detalhe localizado de baixa repercussão. Preferências e melhorias não exigidas são recomendações, não falhas.
Severidade é independente da nota. Esforço P = pequeno (local), M = múltiplos consumidores/contrato, G = transversal/migração. Não inventar estimativas em horas. Priorizar fundações e contratos antes de consumidores, mas correções críticas podem exigir hotfix imediato.

## Comentários durante inspeção e achados finais
Exemplo de formato (ilustrativo, substituir tudo pela evidência real):
> **DS-017 | Alta | C08 — componentes duplicados**  
> Evidência: `resources/views/customers/index.blade.php:42-45`, padrão equivalente em 8 templates enumerados no anexo. Botão de criação tem classe de cor local e padding independente do contrato de ação primária. O componente canônico suporta variant=primary.  
> Impacto: variante divergente no tema escuro, manutenção repetida; confirmar em runtime caso ainda não feito.  
> **Antes:** `<button class="btn-local">Criar</button>`  
> **Depois:** `<x-ui.button variant="primary">Criar</x-ui.button>`  
> Validação: migrar sem alterar ação/autorização; testar default, loading/disabled, foco, tema e rota; comparar visual.  
> Dependência: corrigir contrato do componente se necessário.

Não inventar nomes de APIs como se existissem. Se ainda não existir componente, indicar que o código seguinte é proposta; preservar tradução, atributos, eventos e semântica. Não recomendar troca mecânica de todos os valores iguais (um mesmo hex pode ter papéis distintos). Explicar causa comprovada ou provável, não confundir com certeza. Listar todas as ocorrências verificadas no achado ou anexo, distinguindo código ativo e morto. Usar ID DS-### ou equivalente estável; não reutilizar ID para novo defeito.

### Exemplos de correções ilustrativas
- CSS: substituir `.submit { background:#2563eb; }` por `.submit { background:var(--action-primary-bg); color:var(--action-primary-fg); }`, depois testar ambos temas e estados; definir tokens antes, não inventar valores.
- React: trocar botão duplicado por `<Button variant="primary" onClick={save} disabled={busy}>Salvar</Button>` se a API existente oferecer esse contrato; manter type, aria, ref e handler.
- Vue: trocar classe local por `<UiButton :loading="busy" @click="save">Salvar</UiButton>` se suportado; verificar emits e slots.
- Bootstrap: preferir variação suportada do próprio DS (ex.: classe semântica do produto + custom properties) e adaptação das variáveis de tema em vez de sobrescrita aleatória; não exigir wrapper se padrão aprovado for aplicação direta de classes.
- HTML: `<div onclick="save()">Salvar</div>` -> `<button type="button" class="action-primary">Salvar</button>` e listener de click; garantir foco, nome e teclado. Não inserir role artificial quando elemento nativo adequado existe.

## Plano
Gerar backlog sequenciado por dependências, severidade, recorrência e esforço; apontar arquivo(s), ação e aceite. Para migração sistêmica, sugerir adicionar/ajustar contrato, migrar lote piloto, testar, ampliar, retirar deprecated e impedir regressão. Documentar achados não corrigidos por exceção aprovada, achados sem recheck e recomendações opcionais separadamente.
