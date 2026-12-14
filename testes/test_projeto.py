from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parents[1]


class Projeto(unittest.TestCase):
    def test_registro(self):
        skill = "skills/vulnerability-analysis/SKILL.md"
        texto = (RAIZ / skill).read_text(encoding="utf-8")
        self.assertRegex(texto, r"^---\nname: vulnerability-analysis\ndescription: .+\n---")
        for arquivo in ["AGENTS.md", "README.md", "agent/persona.md"]:
            self.assertIn(skill, (RAIZ / arquivo).read_text(encoding="utf-8"))
        self.assertIn("agent/knowledge/security-basics.md", texto)

    def test_links_locais(self):
        for arquivo in [RAIZ / "README.md", RAIZ / "skills/vulnerability-analysis/README.md"]:
            for link in re.findall(r'\]\(([^)]+)\)', arquivo.read_text(encoding="utf-8")):
                if link.startswith(("https:", "http:", "#")):
                    continue
                alvo = arquivo.parent / link.split("#")[0]
                self.assertTrue(alvo.is_file() and alvo.stat().st_size, link)
