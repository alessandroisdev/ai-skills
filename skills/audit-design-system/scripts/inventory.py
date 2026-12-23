#!/usr/bin/env python3
"""Read-only inventory. Signals are candidates, never confirmed findings."""
import argparse, collections, hashlib, json, os, re
from pathlib import Path

EXCLUDED = {".git",".svn",".hg","node_modules","vendor","bower_components","dist","build",".next",".nuxt",".output","coverage",".cache",".venv","venv","__pycache__","target",".gradle","bin","obj","design-system-audit"}
EXTS = set("html htm css scss sass less styl js jsx ts tsx mjs cjs vue svelte php phtml twig liquid njk hbs mustache ejs pug jade cshtml razor erb haml slim jsp jspx aspx ascx xhtml xml xaml axaml qml dart kt kts java swift py rb go rs cs fs fsx clj cljs ex exs heex leex tpl tmpl jinja jinja2 json yaml yml toml md mdx txt svg ipynb coffee groovy scala lua pl pm r".split())
SPECIAL = {"package.json","composer.json","angular.json","Gemfile","Cargo.toml","go.mod","pyproject.toml","requirements.txt","mix.exs","pom.xml","AGENTS.md","Dockerfile","Makefile"}
SENSITIVE = re.compile(r'(^\.env($|\.)|secret|credentials|passwd|password|private[-_]?key|\.pem$|\.pfx$|\.p12$|\.key$)',re.I)
PATTERNS = {
    "hardcoded_color": re.compile(r'(?<![\w])#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|lab)\s*\('),
    "fixed_geometry": re.compile(r'\b-?\d+(?:\.\d+)?(?:px|rem|em)\b'),
    "inline_style": re.compile(r'\b(?:style\s*=|style\s*:\s*\{)'),
    "important": re.compile(r'!\s*important\b',re.I),
    "arbitrary_utility": re.compile(r'\b[\w-]+-\[[^\]\n]+\]'),
    "z_index": re.compile(r'\bz-index\s*:\s*[-\d]+|\bz-\d+\b',re.I),
    "custom_property": re.compile(r'(?:--[\w-]+\s*:|var\(\s*--[\w-]+)'),
    "button_or_action": re.compile(r'<(?:button|[\w.-]*[Bb]utton)\b|\bon(?:Click|click)\s*='),
    "form_or_input": re.compile(r'<(?:form|input|select|textarea|[\w.-]*[Ii]nput)\b'),
    "route_candidate": re.compile(r'\bRoute::|\b(?:router|app)\.(?:get|post|route|use)\(|\bpath\s*[:=(]|\b(?:urlpatterns|@(?:Get|Post|Request)Mapping)\b'),
    "theme_candidate": re.compile(r'prefers-color-scheme|data-theme|data-bs-theme|ThemeProvider|theme-provider|dark:'),
    "accessibility_candidate": re.compile(r'\baria-[\w-]+|\btabindex\b|\bfocus-visible\b|prefers-reduced-motion',re.I),
}
STACKS = {"blade":r"\.blade\.php$","vue":r"\.vue$","react":r"\.(jsx|tsx)$","svelte":r"\.svelte$","angular":r"angular\.json$|\.component\.ts$","razor":r"\.(cshtml|razor)$","django-jinja":r"\.(jinja2?|j2)$","rails":r"\.(erb|haml|slim)$","native-web":r"\.(html?|css|js)$","php":r"\.php$","desktop-mobile":r"\.(xaml|axaml|qml|dart|swift)$"}
MANIFEST_SIGNALS = {"bootstrap":r'["\']bootstrap["\']',"tailwind":r'["\']tailwindcss["\']',"react":r'["\']react["\']',"vue":r'["\']vue["\']',"laravel":r'laravel/framework',"angular":r'@angular/core',"svelte":r'["\']svelte["\']'}

def scan(root, out, max_bytes, max_hits, extra_exclude):
    files=[]; excluded=[]; skipped=[]; counts=collections.Counter(); stacks=collections.defaultdict(set)
    for base, dirs, names in os.walk(root, followlinks=False, onerror=lambda e: skipped.append({"path":str(e.filename),"reason":"walk_error"})):
        base=Path(base)
        for d in sorted(dirs):
            p=base/d; rel=p.relative_to(root).as_posix()
            if d in EXCLUDED or d in extra_exclude or p.is_symlink():
                dirs.remove(d); excluded.append({"path":rel,"reason":"symlink" if p.is_symlink() else "configured_directory"})
        dirs.sort()
        for name in sorted(names):
            p=base/name; rel=p.relative_to(root).as_posix()
            if p==out: continue
            if p.is_symlink() or SENSITIVE.search(name):
                skipped.append({"path":rel,"reason":"symlink_or_sensitive"}); continue
            ext=p.suffix.lower().lstrip(".")
            if ext not in EXTS and name not in SPECIAL:
                counts["unrecognized_or_binary"]+=1
                skipped.append({"path":rel,"reason":"unknown_extension_or_binary"}); continue
            if name.endswith((".min.js",".min.css",".map")) or name in {"package-lock.json","composer.lock","yarn.lock","pnpm-lock.yaml"}:
                skipped.append({"path":rel,"reason":"generated_or_lock_review_metadata_manually"}); continue
            try:
                if not p.is_file(): continue
                size=p.stat().st_size
                if size>max_bytes:
                    skipped.append({"path":rel,"reason":"size_limit","bytes":size}); continue
                data=p.read_bytes()
                if b"\0" in data: skipped.append({"path":rel,"reason":"binary"}); continue
                content=data.decode("utf-8-sig")
            except (OSError,UnicodeError):
                skipped.append({"path":rel,"reason":"unreadable_or_encoding"}); continue
            for stack, pattern in STACKS.items():
                if re.search(pattern,rel,re.I): stacks[stack].add(rel)
            if name in SPECIAL:
                for stack, pattern in MANIFEST_SIGNALS.items():
                    if re.search(pattern,content,re.I): stacks[stack].add(rel)
            hits=collections.defaultdict(list); totals=collections.Counter()
            for line_no,line in enumerate(content.splitlines(),1):
                for k,pattern in PATTERNS.items():
                    if pattern.search(line):
                        totals[k]+=1
                        if len(hits[k])<max_hits: hits[k].append(line_no)
            counts.update(totals)
            files.append({"path":rel,"bytes":size,"sha256":hashlib.sha256(data).hexdigest(),"lines":len(content.splitlines()),"candidate_line_counts":dict(totals),"candidate_line_samples":dict(hits)})
    return {"root_name":root.name,"warning":"Heurísticas de linhas, não defeitos nem cobertura final. Rever exclusões, arquivos não reconhecidos, truncamentos e fluxo real. Nenhum trecho de código foi exportado.","settings":{"max_bytes":max_bytes,"max_sample_lines_per_pattern_per_file":max_hits},"stacks":{k:sorted(v) for k,v in sorted(stacks.items())},"scanned_files":len(files),"excluded_directories":excluded,"skipped_files":skipped,"aggregate_candidate_lines":dict(counts),"files":files}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root",type=Path); ap.add_argument("--out",required=True,type=Path)
    ap.add_argument("--max-bytes",type=int,default=2_000_000); ap.add_argument("--max-hits",type=int,default=100)
    ap.add_argument("--exclude-dir",action="append",default=[])
    a=ap.parse_args(); root=a.root.resolve(); out=a.out.resolve()
    if not root.is_dir() or a.max_bytes<1 or a.max_hits<1: ap.error("raiz ou limites inválidos")
    if out.exists(): ap.error("saída já existe; use diretório de nova rodada")
    data=scan(root,out,a.max_bytes,a.max_hits,set(a.exclude_dir))
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"{data['scanned_files']} arquivos lidos; {len(data['skipped_files'])} omitidos; {len(data['excluded_directories'])} diretórios excluídos. Revisão contextual obrigatória.")
if __name__=="__main__": main()
