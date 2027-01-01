"""Structural checks for the Anti-repetição skill."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"


class AntiRepeticaoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = SKILL.read_text(encoding="utf-8")

    def test_frontmatter(self):
        self.assertTrue(self.content.startswith("---\n"))
        self.assertIn("name: anti-repeticao", self.content)

    def test_protocolo_completo(self):
        for trecho in (
            "Inventário do reprovado",
            "lista proibida",
            "Troca de no mínimo 3 eixos",
            "Três conceitos divergentes",
            "Conferência lado a lado",
            "Declaração de troca",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, self.content)

    def test_excecao_padrao_aprovado_e_metrica(self):
        self.assertIn("padrão já aprovado", self.content)
        self.assertIn("zero entrega da mesma família", self.content)


    def test_diabo_audita(self):
        for trecho in ("O Diabo audita", "Teste de semelhança", "Nome não salva variação"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, self.content)


if __name__ == "__main__":
    unittest.main()
