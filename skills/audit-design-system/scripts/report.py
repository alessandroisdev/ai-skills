#!/usr/bin/env python3
"""Validate and score an evidence-based design-system assessment; export reports."""
import argparse, datetime, json, re, sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from html import escape
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
R=json.loads((ROOT/"references/rubric.json").read_text(encoding="utf-8"))
CRIT={c["id"]:c for d in R["dimensions"] for c in d["criteria"]}
SEV={"critical":0,"high":1,"medium":2,"low":3}
SEV_PT={"critical":"Crítica","high":"Alta","medium":"Média","low":"Baixa"}
STATUS_PT={"resolved":"Corrigido","persistent":"Persistente","reopened":"Reaberto","unverified":"Não verificado","out_of_scope":"Fora do escopo","new":"Novo"}
FIELDS=("pass","partial","fail","unknown")

def require(condition, msg):
    if not condition: raise ValueError(msg)

def string(o,key,allow_empty=False):
    v=o.get(key); require(isinstance(v,str) and (allow_empty or bool(v.strip())), f"{key}: texto obrigatório")
    return v

def strings(o,key,nonempty=False):
    v=o.get(key); require(isinstance(v,list) and all(isinstance(x,str) and x.strip() for x in v) and (not nonempty or v), f"{key}: lista de textos inválida")
    return v

def unique(items, key, context):
    require(isinstance(items,list),f"{context}: lista obrigatória")
    m={}
    for x in items:
        require(isinstance(x,dict),f"{context}: objeto obrigatório")
        k=string(x,key); require(k not in m,f"{context}: ID repetido {k}"); m[k]=x
    return m

def validate(a):
    require(isinstance(a,dict),"entrada precisa ser objeto")
    for k in ("project_id","scope_key","baseline_key","run_id","date","revision","scope","baseline","coverage_manifest"): string(a,k)
    require(a.get("rubric_version")==R["rubric_version"],"rubric_version incompatível")
    datetime.date.fromisoformat(a["date"])
    strings(a,"limitations")
    cs=unique(a.get("criteria"),"id","criteria"); require(set(cs)==set(CRIT),"critérios ausentes ou desconhecidos")
    fs=unique(a.get("findings"),"id","findings")
    for fid,f in fs.items():
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}",fid),f"ID inválido: {fid}")
        require(f.get("criterion") in CRIT,f"{fid}: criterion inválido")
        rel=strings(f,"related_criteria")
        require(all(x in CRIT and x!=f["criterion"] for x in rel) and len(set(rel))==len(rel),f"{fid}: related_criteria inválidos")
        require(f.get("severity") in SEV,f"{fid}: severity inválida")
        require(f.get("effort") in ("P","M","G"),f"{fid}: effort inválido")
        strings(f,"locations",True); deps=strings(f,"dependencies")
        require(all(x in fs and x!=fid for x in deps),f"{fid}: dependência deve apontar achado ativo distinto")
        for k in ("title","evidence","rule","impact","cause","recommendation","acceptance"): string(f,k)
        for k in ("before","after"): string(f,k,True)
    for cid,c in cs.items():
        require(c.get("status") in ("assessed","unknown","na"),f"{cid}: status inválido")
        for k in FIELDS: require(type(c.get(k)) is int and c[k]>=0,f"{cid}: {k} deve ser inteiro não negativo")
        ev=strings(c,"evidence"); notes=string(c,"notes",True); universe=string(c,"universe_key",True); manifest=string(c,"manifest",True)
        n=sum(c[k] for k in FIELDS); verified=n-c["unknown"]
        if c["status"]=="assessed":
            require(n>0 and universe.strip() and manifest.strip(),f"{cid}: assessed exige universo, contagens e manifesto")
            require(not verified or ev,f"{cid}: evidências ausentes")
            require(not (c["partial"] or c["unknown"]) or notes.strip(),f"{cid}: explicar parcial/desconhecido")
            if c["fail"] or c["partial"]:
                require(any(f["criterion"]==cid or cid in f["related_criteria"] for f in fs.values()),f"{cid}: falha/parcial sem achado vinculado")
        else:
            require(n==0 and notes.strip(),f"{cid}: unknown/na exige contagens zero e justificativa")
            if c["status"]=="na":
                require(ev,f"{cid}: NA sem evidência")
                require(not any(f["criterion"]==cid or cid in f["related_criteria"] for f in fs.values()),f"{cid}: NA com achado ativo")
                require(not CRIT[cid]["applies"].startswith("Sempre"), f"{cid}: critério sempre aplicável")
    for fid,f in fs.items():
        for cid in [f["criterion"],*f["related_criteria"]]:
            c=cs[cid]
            require(c["status"]=="unknown" or (c["status"]=="assessed" and (c["partial"] or c["fail"])),f"{fid}: achado ativo incompatível com resultado de {cid}")
    reviews=unique(a.get("rechecks"),"id","rechecks")
    for rid,r in reviews.items():
        require(r.get("status") in ("resolved","persistent","reopened","unverified","out_of_scope"),f"{rid}: status recheck inválido")
        string(r,"evidence")
    return cs,fs,reviews

def pct(x):
    return float((Decimal(x.numerator)*100/Decimal(x.denominator)).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))

def band(n):
    return None if n is None else next(b for b in reversed(R["bands"]) if n>=b["min"])

def rate(cs, ids):
    wtot=0; q=Fraction(0); h=Fraction(0); cov=Fraction(0)
    for cid in ids:
        c=cs[cid]; w=CRIT[cid]["weight"]
        if c["status"]=="na": continue
        wtot+=w
        if c["status"]=="unknown": h+=w; continue
        n=sum(c[k] for k in FIELDS)
        v=Fraction(2*c["pass"]+c["partial"],2*n)
        q+=w*v; h+=w*(v+Fraction(c["unknown"],n)); cov+=w*Fraction(n-c["unknown"],n)
    if not wtot: return {"applicable_weight":0,"score":None,"coverage":None,"upper":None,"observed":None,"band":None,"conclusive":False}
    score=pct(q/wtot)
    return {"applicable_weight":wtot,"score":score,"coverage":pct(cov/wtot),"upper":pct(h/wtot),"observed":pct(q/cov) if cov else None,"band":band(score),"conclusive":cov==wtot}

def history(a,cs,fs,reviews,previous):
    if previous is None:
        require(not reviews,"rechecks exige rodada anterior")
        return None,{fid:{"status":"new","title":f["title"],"criterion":f["criterion"],"evidence":f["evidence"]} for fid,f in fs.items()}
    require(previous.get("rubric_version")==R["rubric_version"],"rubrica anterior incompatível; não calcular delta; manter relatórios separados")
    require(previous.get("project_id")==a["project_id"],"projeto da rodada anterior difere")
    require(previous.get("run_id")!=a["run_id"],"run_id deve ser único")
    require(previous.get("date","")<=a["date"],"data anterior não pode ser posterior à atual")
    oldcs,oldfs,_=validate(previous)
    oldh=previous.get("finding_history"); require(isinstance(oldh,dict),"anterior deve ser assessment.json gerado")
    require(set(reviews)<=set(oldh),"recheck de ID desconhecido")
    require(set(oldfs)<=set(oldh),"histórico anterior inconsistente")
    newhist={}
    for fid,old in oldh.items():
        require(isinstance(old,dict) and old.get("status") in STATUS_PT,"histórico anterior inválido")
        r=reviews.get(fid)
        if fid in fs:
            expected="reopened" if old["status"] in ("resolved","out_of_scope") else "persistent"
            require(r and r["status"]==expected,f"{fid}: recheck {expected} obrigatório para achado atual")
            if old.get("criterion")!=fs[fid]["criterion"]:
                require(False,f"{fid}: critério primário alterado; preservar ID/critério ou documentar novo achado")
            newhist[fid]={"status":expected,"title":fs[fid]["title"],"criterion":fs[fid]["criterion"],"evidence":r["evidence"]}
        elif r:
            require(r["status"] in ("resolved","unverified","out_of_scope"),f"{fid}: status ativo sem achado atual")
            newhist[fid]={**old,"status":r["status"],"evidence":r["evidence"]}
        elif old["status"] in ("resolved","out_of_scope"):
            newhist[fid]=old.copy() # histórico encerrado; não afirmar recheck atual
        else:
            newhist[fid]={**old,"status":"unverified","evidence":"Sem reavaliação explícita nesta rodada; não presumir correção."}
    for fid,f in fs.items():
        if fid not in oldh: newhist[fid]={"status":"new","title":f["title"],"criterion":f["criterion"],"evidence":f["evidence"]}
    reasons=[]
    for k in ("scope_key","baseline_key"):
        if a[k]!=previous[k]: reasons.append(f"{k} alterado")
    for cid,c in cs.items():
        old=oldcs[cid]
        if (c["status"]=="na")!=(old["status"]=="na"): reasons.append(f"{cid}: aplicabilidade alterada")
        elif c["status"]=="na": continue
        elif c["status"]=="unknown" or old["status"]=="unknown": reasons.append(f"{cid}: universo não quantificado")
        elif c["universe_key"]!=old["universe_key"] or sum(c[k] for k in FIELDS)!=sum(old[k] for k in FIELDS): reasons.append(f"{cid}: universo alterado")
        elif c["unknown"] or old["unknown"]: reasons.append(f"{cid}: cobertura incompleta (unidades verificadas podem diferir)")
    if any(x["status"]=="unverified" for x in newhist.values()):
        reasons.append("Há achados anteriores sem reavaliação conclusiva")
    cur=rate(cs,CRIT); old=rate(oldcs,CRIT)
    dim=[]
    for d in R["dimensions"]:
        ids=[c["id"] for c in d["criteria"]]; x=rate(cs,ids); y=rate(oldcs,ids)
        dim.append({"id":d["id"],"name":d["name"],"previous":y["score"],"current":x["score"],"delta":None if x["score"] is None or y["score"] is None else round(x["score"]-y["score"],2)})
    change={"previous_run":previous["run_id"],"previous_score":old["score"],"current_score":cur["score"],"delta":round(cur["score"]-old["score"],2),"previous_coverage":old["coverage"],"current_coverage":cur["coverage"],"comparable":not reasons,"reasons":reasons,"dimensions":dim}
    return change,newhist

def score(a,previous=None):
    cs,fs,reviews=validate(a); total=rate(cs,CRIT)
    require(total["applicable_weight"]>0,"nenhum critério aplicável")
    change,hist=history(a,cs,fs,reviews,previous)
    dims=[{"id":d["id"],"name":d["name"],**rate(cs,[c["id"] for c in d["criteria"]])} for d in R["dimensions"]]
    return {**a,"result":{"overall":total,"dimensions":dims,"comparison":change},"finding_history":hist}

def backlog(findings):
    remaining={f["id"]:f for f in findings}; output=[]
    while remaining:
        ready=[f for f in remaining.values() if not (set(f["dependencies"]) & set(remaining))]
        require(ready,"ciclo nas dependências de achados")
        f=min(ready,key=lambda f:(SEV[f["severity"]],{"P":0,"M":1,"G":2}[f["effort"]],f["id"]))
        output.append(f); del remaining[f["id"]]
    return output

def num(x):
    return "—" if x is None else f"{x:.2f}".replace(".",",")

def badge(v):
    b=v["band"]
    return "N/A" if b is None else f'{b["emoji"]} {num(v["score"])} — {b["label"]}'

def rows(result):
    for d in result["dimensions"]:
        yield [d["name"],badge(d),num(d["coverage"])+"%" if d["coverage"] is not None else "—",num(d["observed"]),num(d["upper"]),str(d["applicable_weight"])]

def details(f):
    return [
        ("Critério",f["criterion"]+" — "+CRIT[f["criterion"]]["name"]+(" | Relacionados: "+", ".join(f["related_criteria"]) if f["related_criteria"] else "")),
        ("Severidade",SEV_PT[f["severity"]]),("Locais","\n".join(f["locations"])),("Evidência",f["evidence"]),("Regra",f["rule"]),("Impacto",f["impact"]),("Causa",f["cause"]),("Ajuste",f["recommendation"]),("Aceitação",f["acceptance"]),("Esforço",f["effort"]),("Dependências",", ".join(f["dependencies"]) or "Nenhuma"),
        ("Antes (evidência/exemplo)",f["before"] or "Não fornecido"),("Depois (proposta)",f["after"] or "Não fornecido")
    ]

def blocks(a):
    """Single semantic document model used for both standalone formats."""
    res=a["result"]; r=res["overall"]; ch=res["comparison"]; h=a["finding_history"]
    yield ("heading",1,"Auditoria de Design System")
    yield ("score",r)
    yield ("paragraph",f"Projeto: {a['project_id']} | Rodada: {a['run_id']} | Data: {a['date']} | Revisão: {a['revision']} | Rubrica: {a['rubric_version']}")
    yield ("paragraph","Nota observada entre unidades verificadas: "+num(r["observed"])+" | Cobertura ponderada: "+num(r["coverage"])+"% | Intervalo potencial: "+num(r["score"])+"–"+num(r["upper"]))
    yield ("paragraph","A nota é o limite inferior comprovado, e não certificação formal. Unidades desconhecidas não são falhas confirmadas. Severidade é independente da nota.")
    yield ("heading",2,"Escopo, referência e limitações")
    yield ("kv",[("Escopo",a["scope"]),("Baseline",a["baseline"]),("Manifesto de cobertura",a["coverage_manifest"]),("Limitações","\n".join(a["limitations"]) or "Nenhuma declarada")])
    yield ("heading",2,"Resultado por dimensão")
    yield ("table",["Dimensão","Nota e nível","Cobertura","Observada","Limite superior","Peso aplicável"],list(rows(res)))
    yield ("heading",2,"Classificação")
    ranges=["0–<40","40–<60","60–<75","75–<90","90–100"]
    yield ("bands",list(zip(ranges,R["bands"])))
    yield ("heading",2,"Evolução")
    if ch is None:
        yield ("paragraph","Primeira rodada; baseline para auditorias futuras.")
    else:
        yield ("paragraph",f"Anterior ({ch['previous_run']}): {num(ch['previous_score'])} → atual: {num(ch['current_score'])} | Δ {num(ch['delta'])} pontos | cobertura {num(ch['previous_coverage'])}% → {num(ch['current_coverage'])}%")
        yield ("paragraph","Comparável sob universo, escopo, referência e cobertura completos." if ch["comparable"] else "Não diretamente comparável; delta apenas descritivo. Motivos: "+"; ".join(ch["reasons"]))
        yield ("table",["Dimensão","Anterior","Atual","Δ pontos"],[[d["name"],num(d["previous"]),num(d["current"]),num(d["delta"])] for d in ch["dimensions"]])
    counts={v:sum(x["status"]==k for x in h.values()) for k,v in STATUS_PT.items()}
    yield ("paragraph"," | ".join(f"{k}: {v}" for k,v in counts.items()))
    if h:
        yield ("table",["ID","Status histórico","Título","Evidência/último registro"],[[fid,STATUS_PT[x["status"]],x["title"],x["evidence"]] for fid,x in sorted(h.items())])
    yield ("heading",2,"Plano de correções (ordem por dependências e severidade)")
    if a["findings"]:
        yield ("table",["Ordem","Achado","Severidade","Esforço","Ação recomendada","Aceite","Dependências"],[[str(i),f["id"]+" — "+f["title"],SEV_PT[f["severity"]],f["effort"],f["recommendation"],f["acceptance"],", ".join(f["dependencies"])] for i,f in enumerate(backlog(a["findings"]),1)])
    else:
        yield ("paragraph","Nenhum achado ativo registrado; verificar a cobertura antes de interpretar esse resultado.")
    yield ("heading",2,"Inconsistências e evidências")
    for f in sorted(a["findings"],key=lambda f:(SEV[f["severity"]],f["id"])):
        yield ("heading",3,f["id"]+" — "+f["title"])
        yield ("kv",details(f))
    yield ("heading",2,"Matriz detalhada de critérios")
    cs={c["id"]:c for c in a["criteria"]}
    for d in R["dimensions"]:
        yield ("heading",3,d["id"]+" — "+d["name"])
        for definition in d["criteria"]:
            c=cs[definition["id"]]; rate_c=rate(cs,[c["id"]])
            yield ("heading",4,f"{c['id']} — {definition['name']} (peso {definition['weight']})")
            yield ("kv",[("Teste",definition["test"]),("Unidade",definition["unit"]),("Modo",definition["mode"]),("Status",c["status"]),("Nota / cobertura",badge(rate_c)+" / "+num(rate_c["coverage"])+"%"),("Contagens",f"Conforme {c['pass']} | Parcial {c['partial']} | Falha {c['fail']} | Desconhecido {c['unknown']}"),("Evidências","\n".join(c["evidence"]) or "—"),("Notas",c["notes"] or "—"),("Manifesto",c["manifest"] or "—")])

def markdown(a):
    def cell(x): return escape(str(x),quote=False).replace("|","\\|").replace("\n","<br>")
    lines=[]
    for typ,*args in blocks(a):
        if typ=="heading": lines.append("#"*args[0]+" "+escape(args[1],quote=False))
        elif typ=="score":
            r=args[0]; lines.append("**"+badge(r)+" / 100 — "+("conclusiva" if r["conclusive"] else "provisória")+"**")
        elif typ=="paragraph": lines.append(escape(args[0],quote=False))
        elif typ=="bands": lines += [f"- {b['emoji']} {n}: {b['label']} ({b['color']})" for n,b in args[0]]
        elif typ=="kv":
            for k,v in args[0]:
                # Indented blocks preserve literal code, including templates containing HTML.
                lines.append(f"**{k}**")
                lines.append("\n".join("    "+s for s in str(v).splitlines()) or "    —")
        elif typ=="table":
            hdr,table=args; lines += ["| "+" | ".join(map(cell,hdr))+" |","| "+" | ".join(["---"]*len(hdr))+" |"]
            lines += ["| "+" | ".join(map(cell,row))+" |" for row in table]
        lines.append("")
    return "\n".join(lines)+"\n"

def html(a):
    esc=lambda x:escape(str(x),quote=True)
    body=[]
    for typ,*args in blocks(a):
        if typ=="heading": n,x=args; body.append(f"<h{n}>{esc(x)}</h{n}>")
        elif typ=="score":
            r=args[0]; b=r["band"]; label=esc(b["label"]); color=b["color"]; fg="#111827" if b["min"]==60 else "#fff"
            body.append(f'<section class="hero"><div class="score" style="background:{color};color:{fg}">{esc(num(r["score"]))}<small>/ 100</small><span>{label}</span></div><div><strong>{("Conclusiva" if r["conclusive"] else "Provisória")}</strong><p>Cobertura {esc(num(r["coverage"]))}%</p><div class="track" role="progressbar" aria-label="Cobertura" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{r["coverage"]}"><div style="width:{r["coverage"]}%"></div></div></div></section>')
        elif typ=="paragraph": body.append("<p>"+esc(args[0])+"</p>")
        elif typ=="bands": body.append('<div class="bands">'+''.join(f'<span style="border-left:6px solid {b["color"]}">{esc(n)} · {esc(b["label"])}</span>' for n,b in args[0])+"</div>")
        elif typ=="kv": body.append("<dl>"+''.join("<dt>"+esc(k)+"</dt><dd><pre>"+esc(v)+"</pre></dd>" for k,v in args[0])+"</dl>")
        elif typ=="table":
            hdr,table=args; body.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+esc(x)+'</th>' for x in hdr)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(x)+'</td>' for x in row)+'</tr>' for row in table)+'</tbody></table></div>')
    return """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Auditoria de Design System</title><style>
:root{color-scheme:light;--ink:#172033;--muted:#536174;--line:#d7dfe9;--surface:#fff;--base:#f2f5f9}
*{box-sizing:border-box}body{margin:0;background:var(--base);color:var(--ink);font:16px/1.55 system-ui,sans-serif}main{max-width:1180px;margin:0 auto;padding:clamp(16px,4vw,52px);background:var(--surface)}h1{font-size:clamp(1.8rem,4vw,2.8rem);line-height:1.15;letter-spacing:-.035em}h2{margin-top:2.4rem;border-top:1px solid var(--line);padding-top:1.4rem}h3{margin-top:1.6rem}h4{margin:1.2rem 0 .6rem;color:var(--muted)}p,td,dd{overflow-wrap:anywhere}.hero{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:24px;align-items:center;padding:18px;background:var(--base);border:1px solid var(--line);border-radius:14px}.score{font-size:clamp(2.4rem,6vw,4.5rem);line-height:1;font-weight:750;border-radius:10px;padding:24px}.score small{font-size:.35em;margin-left:6px}.score span{display:block;font-size:1.05rem;line-height:1.4;margin-top:12px}.track{height:12px;background:#cbd5e1;border-radius:20px;overflow:hidden}.track>div{height:100%;background:#1d4ed8}.bands{display:flex;flex-wrap:wrap;gap:8px}.bands span{padding:9px 12px;border-radius:4px;background:var(--base)}.table-wrap{overflow-x:auto;margin:12px 0 22px}table{border-collapse:collapse;width:100%;font-size:.93rem}th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line);min-width:80px}th{background:#e7edf5;color:#26364a;font-weight:700}td{white-space:pre-wrap}dl{display:grid;grid-template-columns:minmax(110px,180px) minmax(0,1fr);margin:0 0 20px;border:1px solid var(--line);border-radius:8px}dt,dd{padding:9px 12px;border-bottom:1px solid var(--line);margin:0}dt{font-weight:650;background:var(--base)}pre{font:inherit;white-space:pre-wrap;overflow-wrap:anywhere;margin:0}@media(max-width:620px){.hero,dl{grid-template-columns:1fr}.hero{gap:12px}dd{padding-top:5px}}@media print{body,main{background:#fff;padding:0}.hero,.bands,thead{-webkit-print-color-adjust:exact;print-color-adjust:exact}h2,h3,h4{break-after:avoid}tr{break-inside:avoid}}
</style></head><body><main>"""+''.join(body)+"</main></body></html>"

def main():
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8",errors="replace")
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input",type=Path); p.add_argument("--out",required=True,type=Path); p.add_argument("--previous",type=Path)
    args=p.parse_args()
    try:
        a=json.loads(args.input.read_text(encoding="utf-8-sig"))
        old=json.loads(args.previous.read_text(encoding="utf-8-sig")) if args.previous else None
        result=score(a,old); md=markdown(result); web=html(result)
        args.out.mkdir(parents=True,exist_ok=True)
        outputs={"assessment.json":json.dumps(result,ensure_ascii=False,indent=2)+"\n","relatorio.md":md,"relatorio.html":web}
        require(not any((args.out/k).exists() for k in outputs),"relatório já existe; usar diretório de nova rodada")
        for k,v in outputs.items():
            with (args.out/k).open("x",encoding="utf-8") as f: f.write(v)
        print(badge(result["result"]["overall"])+" / 100; cobertura "+num(result["result"]["overall"]["coverage"])+"%")
    except (ValueError,KeyError,TypeError,OSError) as e:
        p.exit(2,f"Erro: {e}\n")
if __name__=="__main__": main()
