"""SPECTION Kit: diagnóstico local, somente leitura e só com a biblioteca padrão."""
from __future__ import annotations

import datetime
import json
import os
import re
import subprocess
import unicodedata
from pathlib import Path

SCHEMA = 1
SEVERITIES = ("alta", "media", "baixa")
LABELS = {"alta": "Alta", "media": "Média", "baixa": "Baixa"}
# Relação com a classificação do AGENTS.md. A decisão final é humana.
PROPOSED = {"alta": "BLOQUEIO", "media": "ADIADO", "baixa": "ADIADO"}
MAX_BYTES = 1_000_000
SKIP_DIRS = {".git", "node_modules", "dist", "build", "out", "coverage", "vendor", "target",
             "__pycache__", ".venv", "venv", ".next", ".angular", ".pytest_cache"}
CODE = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".cs", ".go", ".rb", ".php",
        ".kt", ".dart", ".rs", ".vue", ".svelte", ".c", ".cpp", ".h"}
LOCKFILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "poetry.lock", "uv.lock", "composer.lock", "Cargo.lock", "go.sum"}
SECRETS = (
    ("chave privada", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----\s*\r?\n?[A-Za-z0-9+/=]{20}")),
    ("chave de acesso da AWS", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("token do GitHub", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{60,})\b")),
    ("token do Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{20,}")),
    ("chave secreta do Stripe", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{20,}")),
    ("conta de serviço do Google", re.compile(r'"type"\s*:\s*"service_account"[\s\S]{0,400}?"private_key"\s*:\s*"-----BEGIN')),
    ("endereço de banco com senha", re.compile(r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^\s:/@'\"<>${}]+:[^\s@'\"<>${}]{4,}@(?!localhost|127\.0\.0\.1|db\b|postgres\b)")),
)
UNSAFE = (
    ("HTML inserido sem tratamento", re.compile(r"dangerouslySetInnerHTML\s*[=:]|\.innerHTML\s*=|\bv-html=")),
    ("execução dinâmica de código", re.compile(r"(?<![\w.])eval\s*\(|new Function\s*\(")),
    ("verificação de TLS desligada", re.compile(r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false")),
)
OPEN_RULES = re.compile(r"allow\s+[a-z,\s]*(?:write|create|update|delete)[a-z,\s]*:\s*if\s+true")
CPF = re.compile(r"(?<!\d)(\d{3})\.(\d{3})\.(\d{3})-(\d{2})(?!\d)")
UI_FILES = {".tsx", ".jsx", ".vue", ".svelte"}
AREAS = (
    ("Requisitos e escopo", "Os requisitos essenciais têm critério de aceitação e evidência?"),
    ("Arquitetura e dados", "Limites, contratos, concorrência e migrações estão claros e adequados ao risco?"),
    ("Segurança", "O acesso é verificado no servidor? Entradas, sessões e permissões foram testadas?"),
    ("Privacidade e LGPD", "Há finalidade, base legal, minimização, retenção e canal para o titular?"),
    ("Experiência e acessibilidade", "O fluxo principal funciona no celular, no teclado e com erro ou lista vazia?"),
    ("Operação e recuperação", "Existe backup independente, e a restauração foi testada?"),
)


def plain(text: str) -> str:
    """Minúsculas e sem acento, para comparar nomes escritos de formas diferentes."""
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")


def valid_cpf(digits: str) -> bool:
    if len(digits) != 11 or len(set(digits)) == 1:
        return False
    for size in (9, 10):
        total = sum(int(d) * (size + 1 - i) for i, d in enumerate(digits[:size]))
        if (total * 10) % 11 % 10 != int(digits[size]):
            return False
    return True


def git(project: Path, *args: str) -> bytes | None:
    # Sem travas, sem monitor e sem programas externos: a configuração do projeto analisado não é confiável.
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0"}
    command = ["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=" + os.devnull, "-C", str(project), *args]
    try:
        done = subprocess.run(command, capture_output=True, env=env, timeout=300)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout if done.returncode == 0 else None


def decode(data: bytes) -> str | None:
    return None if b"\0" in data[:8000] else data.decode("utf-8", "replace")


def list_files(project: Path) -> tuple[list[str], bool]:
    """Arquivos do projeto. Com Git, os versionados e os novos que ele não ignora."""
    top = git(project, "rev-parse", "--show-toplevel")
    if top is not None and Path(os.fsdecode(top.rstrip(b"\r\n"))).resolve() == project:
        out = git(project, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
        if out is not None:
            return sorted({os.fsdecode(p).replace("\\", "/") for p in out.split(b"\0") if p}), True
    found = []
    for base, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        found += [(Path(base) / f).relative_to(project).as_posix() for f in files]
    return sorted(found), False


def read_files(project: Path, paths: list[str]) -> tuple[dict[str, str], list[str]]:
    texts, skipped = {}, []
    for rel in paths:
        path = project / rel
        try:
            if path.is_symlink() or not path.is_file():
                continue
            if path.stat().st_size > MAX_BYTES:
                skipped.append(rel)
                continue
            text = decode(path.read_bytes())
        except OSError:
            skipped.append(rel)
            continue
        if text is not None:
            texts[rel] = text
    return texts, skipped


def history_blobs(project: Path):
    """(caminho, texto) de cada versão de arquivo em qualquer ramo ou etiqueta."""
    out = git(project, "rev-list", "--all", "--objects")
    if out is None:
        return
    names = {}
    for line in out.splitlines():
        sha, _, rel = line.partition(b" ")
        if rel:
            names.setdefault(sha, os.fsdecode(rel))
    command = ["git", "-C", str(project), "cat-file", "--batch"]
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as process:
        for sha, rel in names.items():
            process.stdin.write(sha + b"\n")
            process.stdin.flush()
            header = process.stdout.readline().split()
            if len(header) != 3:
                continue
            data = process.stdout.read(int(header[2]))
            process.stdout.read(1)
            if header[1] != b"blob" or len(data) > MAX_BYTES:
                continue
            text = decode(data)
            if text is not None:
                yield rel, text
        process.stdin.close()


def sensitive(text: str, terms: list[str]) -> set[tuple[str, str]]:
    """Tipos encontrados. O valor nunca sai daqui."""
    found = {("segredo", label) for label, pattern in SECRETS if pattern.search(text)}
    if any(valid_cpf("".join(m.groups())) for m in CPF.finditer(text)):
        found.add(("pessoal", "CPF válido"))
    if terms:
        folded = plain(text)
        found |= {("pessoal", f"termo {i}") for i, term in enumerate(terms, 1) if term in folded}
    return found


def is_test(rel: str) -> bool:
    name = rel.rsplit("/", 1)[-1]
    return bool(re.search(r"(?:\.|_)(?:test|spec)\.[a-z]+$|^test_.+\.py$|Tests?\.(?:java|cs|kt)$", name))


def places(paths, limit: int = 5) -> str:
    items = sorted(set(paths))
    return ", ".join(f"`{p}`" for p in items[:limit]) + (f" e mais {len(items) - limit}" if len(items) > limit else "")


def load_terms(path: Path | None) -> list[str]:
    if path is None:
        return []
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    return sorted({plain(" ".join(line.split())) for line in lines if len(line.strip()) >= 4 and not line.startswith("#")})


def diagnose(project: Path, terms: list[str] | None = None, history: bool = True) -> dict:
    project, terms = project.resolve(), terms or []
    if not project.is_dir():
        raise ValueError("Diretório do projeto não encontrado.")
    paths, has_git = list_files(project)
    texts, skipped = read_files(project, paths)
    names = {p.rsplit("/", 1)[-1] for p in paths}
    code = [p for p in texts if Path(p).suffix in CODE]
    tests = [p for p in code if is_test(p)]
    workflows = [p for p in texts if p.startswith(".github/workflows/") or p == ".gitlab-ci.yml"]
    findings, passed, unverified = [], [], []

    def add(rule: str, severity: str, area: str, title: str, evidence: str, action: str) -> None:
        findings.append({"id": rule, "gravidade": severity, "area": area, "titulo": title, "evidencia": evidence, "acao": action})

    # Segredos e dados pessoais, no código atual e no histórico
    now: dict[tuple[str, str], set[str]] = {}
    for rel, text in texts.items():
        for item in sensitive(text, terms):
            now.setdefault(item, set()).add(rel)
    past: dict[tuple[str, str], set[str]] = {}
    shallow = has_git and (git(project, "rev-parse", "--is-shallow-repository") or b"").strip() == b"true"
    if has_git and history:
        for rel, text in history_blobs(project):
            for item in sensitive(text, terms):
                if item not in now:
                    past.setdefault(item, set()).add(rel)
        if shallow:
            unverified.append("Histórico completo do Git: este clone é parcial. Rode em um clone completo.")
    else:
        unverified.append("Segredos e dados pessoais no histórico do Git: " + ("busca desligada." if has_git else "o projeto não tem repositório Git próprio."))
    for kind, area, word in (("segredo", "Segurança", "Segredo"), ("pessoal", "Privacidade", "Dado pessoal")):
        for where, found, code_id in (("no código atual", now, "ATUAL"), ("no histórico do Git", past, "HISTORICO")):
            hits = {label: files for (k, label), files in found.items() if k == kind}
            title = f"{word} {where}"
            if hits:
                personal = [x for x in hits if x.startswith("termo ")]
                labels = sorted(x for x in hits if x not in personal) + ([f"{len(personal)} de {len(terms)} termos da lista"] if personal else [])
                action = "Troque a credencial agora e depois remova-a." if kind == "segredo" else "Confirme se a divulgação é autorizada e retire o que não for."
                if where != "no código atual":
                    action += " Limpar o histórico reescreve o repositório: exige backup e aprovação."
                add(f"DIAG-{'SEG' if kind == 'segredo' else 'LGPD'}-{code_id}", "alta", area, title,
                    f"{', '.join(labels)} em {places(p for f in hits.values() for p in f)}", action)
            elif where == "no código atual" or (has_git and history and not shallow):
                passed.append(f"{title}: nada encontrado pelos padrões verificados.")
    if not terms:
        unverified.append("Nomes de pessoas: informe uma lista com --terms para procurá-los.")

    env_files = [p for p in paths if re.fullmatch(r"\.env(?:\..+)?", p.rsplit("/", 1)[-1]) and not p.endswith((".example", ".sample", ".template"))]
    if env_files:
        add("DIAG-SEG-ENV", "alta", "Segurança", "Arquivo de ambiente fora do .gitignore", places(env_files),
            "Tire do repositório, inclua no .gitignore e troque as credenciais que ele contém.")
    rules = [p for p in texts if p.endswith(".rules")]
    opened = [p for p in rules if OPEN_RULES.search(texts[p])]
    if opened:
        add("DIAG-SEG-REGRAS-ABERTAS", "alta", "Segurança", "Regra de banco permite gravação a qualquer pessoa", places(opened), "Exija identidade e papel para gravar.")
    if rules and not any(re.search(r"rules-unit-testing|assertFails", texts[p]) for p in tests):
        add("DIAG-SEG-REGRAS-TESTE", "media", "Segurança", "Regras de acesso sem teste automático", places(rules),
            "Teste cada papel, inclusive o acesso negado, com o emulador.")
    unsafe: dict[str, set[str]] = {}
    for rel in code:
        if not is_test(rel):
            for label, pattern in UNSAFE:
                if pattern.search(texts[rel]):
                    unsafe.setdefault(label, set()).add(rel)
    if unsafe:
        add("DIAG-SEG-PADROES", "media", "Segurança", "Trechos que pedem revisão de segurança",
            "; ".join(f"{label}: {places(where, 3)}" for label, where in sorted(unsafe.items())), "Revise cada trecho; pode ser uso legítimo.")

    # Testes, CI e dependências
    if code and not tests:
        add("DIAG-TST-AUSENTE", "alta", "Testes", "Nenhum teste automático encontrado", f"{len(code)} arquivos de código", "Comece pelos fluxos e regras de maior risco.")
    elif tests:
        passed.append(f"Testes automáticos: {len(tests)} arquivos encontrados (não executados).")
    ui = [p for p in code if Path(p).suffix in UI_FILES and not is_test(p)]
    e2e = any(re.search(r"playwright|cypress", p) for p in names) or any(Path(p).suffix in UI_FILES or "e2e" in p.lower() for p in tests)
    if ui and tests and not e2e:
        add("DIAG-TST-TELA", "baixa", "Testes", "Não encontrei testes de tela", f"{len(ui)} arquivos de interface", "Cubra o fluxo principal de ponta a ponta.")
    if code and not workflows:
        add("DIAG-ENT-CI", "media", "Entrega", "Nenhuma integração contínua encontrada", "Sem workflow do GitHub ou do GitLab", "Rode testes e build a cada mudança.")
    elif workflows and tests and not any(re.search(r"\btest\b|pytest|unittest|vitest|jest", texts[p]) for p in workflows):
        add("DIAG-ENT-CI-TESTES", "media", "Entrega", "A integração contínua parece não rodar os testes", places(workflows), "Inclua os testes antes da publicação.")
    elif workflows and tests:
        passed.append("Integração contínua: há workflow que menciona testes.")
    manifests = [p for p in paths if p.rsplit("/", 1)[-1] == "package.json"]
    if manifests and not names & LOCKFILES:
        add("DIAG-ENT-LOCK", "media", "Entrega", "Dependências sem arquivo de trava", places(manifests), "Versione o arquivo de trava para repetir a instalação.")
    lint = any(re.match(r"\.?(?:eslint|prettier|biome|ruff|flake8|pylintrc|golangci|rubocop|checkstyle|editorconfig)", n) for n in names) or "[tool.ruff" in texts.get("pyproject.toml", "")
    if code and not lint:
        add("DIAG-QLD-LINT", "baixa", "Manutenção", "Sem verificação automática de estilo", "Nenhuma configuração de lint conhecida", "Adote uma ferramenta padrão da linguagem e rode-a no CI.")
    if not any(n.lower().startswith(("readme", "leiame")) for n in names):
        add("DIAG-DOC-README", "media", "Documentação", "Projeto sem README", "Nenhum README encontrado", "Explique o que é, como instalar, testar e publicar.")
    long = sorted(((texts[p].count("\n") + 1, p) for p in code if not is_test(p) and "/migrations/" not in p), reverse=True)
    if long and long[0][0] > 600:
        add("DIAG-QLD-ARQUIVOS", "baixa", "Manutenção", "Arquivos de código muito longos", places(p for n, p in long if n > 600), "Avalie dividir por responsabilidade.")

    docs = plain("\n".join(t for p, t in texts.items() if p.lower().endswith((".md", ".txt"))))
    if not re.search(r"restaura|restore|recuperacao", docs):
        add("DIAG-OPE-RESTAURAR", "media", "Operação", "Restauração de backup não documentada", "Nenhuma menção nos documentos do projeto",
            "Documente e teste a restauração. Se não houver dados a preservar, marque como NÃO SE APLICA.")
    if skipped:
        unverified.append(f"{len(skipped)} arquivos grandes ou ilegíveis ignorados: {places(skipped, 3)}.")
    unverified += ["Execução de testes e build: o diagnóstico não roda código do projeto.",
                   "Vulnerabilidades das dependências: exigem consulta à internet (veja o comando `devsecops`).",
                   "Ambiente publicado: configurações e regras em uso podem diferir dos arquivos."]
    findings.sort(key=lambda f: (SEVERITIES.index(f["gravidade"]), f["id"]))
    commit = (git(project, "rev-parse", "--short", "HEAD") or b"").decode().strip() if has_git else ""
    return {"esquema": SCHEMA, "projeto": project.name, "data": datetime.date.today().isoformat(), "commit": commit or None,
            "medidas": {"arquivos": len(paths), "codigo": len(code), "testes": len(tests)},
            "achados": findings, "aprovados": passed, "nao_verificado": unverified}


def compare(current: dict, previous: dict) -> dict:
    if previous.get("esquema") != SCHEMA or not isinstance(previous.get("achados"), list):
        raise ValueError("O diagnóstico anterior não é um arquivo válido deste comando.")
    old, new = ({f["id"]: f["titulo"] for f in d["achados"]} for d in (previous, current))
    return {"data": previous.get("data"), "nao_aparecem_mais": sorted(old.keys() - new.keys()), "novos": sorted(new.keys() - old.keys()),
            "continuam": sorted(old.keys() & new.keys()), "titulos": {**old, **new}}


def to_markdown(result: dict, change: dict | None = None) -> str:
    def cell(value) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")

    f, m = result["achados"], result["medidas"]
    count = {s: sum(x["gravidade"] == s for x in f) for s in SEVERITIES}
    out = [f"# Diagnóstico: {result['projeto']}", "",
           f"**Data:** {result['data']} · **Commit:** {result['commit'] or 'não informado'} · **Status:** Rascunho, exige revisão humana", "",
           f"{len(f)} achados: {count['alta']} de gravidade alta, {count['media']} média e {count['baixa']} baixa. "
           f"Foram lidos {m['arquivos']} arquivos, {m['codigo']} de código e {m['testes']} de teste.", ""]
    if change:
        out += [f"## Desde {change['data']}", ""]
        for key, label in (("nao_aparecem_mais", "Não aparecem mais (confirme a correção)"), ("novos", "Novos"), ("continuam", "Continuam")):
            out.append(f"- **{label}:** " + (", ".join(f"{change['titulos'][i]} ({i})" for i in change[key]) or "nenhum"))
        out.append("")
    out += ["## Achados automáticos", ""]
    if f:
        out += ["| ID | Gravidade | Área | Achado | Evidência | Classificação proposta |", "|---|---|---|---|---|---|"]
        out += [f"| {x['id']} | {LABELS[x['gravidade']]} | {x['area']} | {cell(x['titulo'])} | {cell(x['evidencia'])} | {PROPOSED[x['gravidade']]} |" for x in f]
    else:
        out.append("Nenhum achado pelas verificações automáticas. Isso não comprova que o projeto está seguro ou correto.")
    out += ["", "## O que passou", "", *(f"- {x}" for x in result["aprovados"] or ["Nada a registrar."]),
            "", "## O que não foi verificado", "", *(f"- {x}" for x in result["nao_verificado"]),
            "", "## Análise humana ou assistida", "", "| Área | Pergunta | Conclusão | Evidência |", "|---|---|---|---|",
            *(f"| {a} | {q} | Não verificado | |" for a, q in AREAS),
            "", "## Plano", "", "| ID | Origem | Tarefa | Verificação | Esforço | Status |", "|---|---|---|---|---|---|",
            *(f"| TASK-{i:03d} | {x['id']} | {cell(x['acao'])} | Repetir o diagnóstico e revisar a evidência | [a estimar] | A fazer |" for i, x in enumerate(f, 1)),
            "", "## Decisão", "", "[GO, PILOT ou NO-GO, responsável e data]", ""]
    return "\n".join(out)


def run(project: Path, output: Path, terms: Path | None = None, baseline: Path | None = None,
        history: bool = True, fail_on: str | None = None) -> int:
    output = output.resolve()
    targets = {"md": output / "diagnostico.md", "json": output / "diagnostico.json"}
    for path in targets.values():
        if path.exists():
            raise FileExistsError(f"{path} já existe; escolha outra pasta de saída. Nada foi sobrescrito.")
    previous = json.loads(baseline.read_text(encoding="utf-8")) if baseline else None
    result = diagnose(project, load_terms(terms), history)
    change = compare(result, previous) if previous is not None else None
    output.mkdir(parents=True, exist_ok=True)
    for path, content in ((targets["md"], to_markdown(result, change)), (targets["json"], json.dumps(result, ensure_ascii=False, indent=2) + "\n")):
        with path.open("x", encoding="utf-8") as stream:
            stream.write(content)
    print(f"Diagnóstico criado: {targets['md']}")
    for severity in SEVERITIES:
        print(f"  {LABELS[severity]}: {sum(x['gravidade'] == severity for x in result['achados'])}")
    print("Próximo passo: complete a análise das áreas e peça revisão humana.")
    limit = SEVERITIES.index(fail_on) if fail_on else -1
    return 2 if any(SEVERITIES.index(x["gravidade"]) <= limit for x in result["achados"]) else 0
