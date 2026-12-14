"""Execute na raiz com o Python do ambiente do Hermes v1.0.4."""
from pathlib import Path

from agent.prompt_builder import _load_agents_md
from agent.skill_utils import parse_frontmatter

raiz = Path.cwd()
contexto = _load_agents_md(raiz)
caminho = "skills/vulnerability-analysis/SKILL.md"
if caminho not in contexto:
    raise RuntimeError("Registro da skill ausente no contexto")
print("OK | Hermes carregou AGENTS.md e encontrou", caminho)
meta, corpo = parse_frontmatter((raiz / caminho).read_text(encoding="utf-8"))
if meta.get("name") != "vulnerability-analysis" or not meta.get("description") or not corpo:
    raise RuntimeError("Metadados ou roteiro incompletos")
print("OK | Nome da skill:", meta["name"])
print("OK | Descrição:", meta["description"])
