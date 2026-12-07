import unittest
from pathlib import Path

from app import (
    Grafo,
    calculaSobreposicao,
    carregar_sequencias_arquivo,
    validar_sequencia,
)

BASE_DIR = Path(__file__).parent


class TestMenorSuperstring(unittest.TestCase):
    def _executar_caso(self, sequencias: list[str]) -> tuple[list[int], int, str]:
        grafo = Grafo()
        for seq in sequencias:
            grafo.adicionarVertice(seq, verbose=False)
        grafo.inicializarMatrizPesos()
        caminho, custo = grafo.resolverCaixeiroViajanteIterativo()
        superstring = grafo.verificaSuperstring(caminho)
        return caminho, custo, superstring

    def test_validacao_sequencia(self):
        self.assertTrue(validar_sequencia("ATGC"))
        self.assertTrue(validar_sequencia("TAGGCTT"))
        self.assertFalse(validar_sequencia(""))
        self.assertFalse(validar_sequencia("AUGC"))  # Uracila (RNA) não permitida
        self.assertFalse(validar_sequencia("AT1C"))

    def test_calcula_sobreposicao(self):
        self.assertEqual(calculaSobreposicao("ACGTT", "GTTCA"), 3)
        self.assertEqual(calculaSobreposicao("GTTCA", "ACGTT"), 1)
        self.assertEqual(calculaSobreposicao("AAA", "TTT"), 0)
        # Sufixo próprio: a palavra inteira não conta como sobreposição
        self.assertEqual(calculaSobreposicao("ATG", "ATG"), 0)
        self.assertEqual(calculaSobreposicao("AAAA", "AAAA"), 3)

    def test_caso_exemplo(self):
        sequencias = carregar_sequencias_arquivo(BASE_DIR / "caso_teste_exemplo.txt")
        caminho, custo, superstring = self._executar_caso(sequencias)

        self.assertEqual(custo, 16)
        self.assertEqual(len(superstring), custo)
        self.assertEqual(superstring, "TAGGCTTAGTTGCTTA")
        self.assertEqual(caminho[0], 0)
        self.assertEqual(caminho[-1], 0)
        for seq in sequencias:
            self.assertIn(seq, superstring)

    def test_caso_sem_sobreposicao(self):
        sequencias = carregar_sequencias_arquivo(BASE_DIR / "caso_sem_sobreposicao.txt")
        _, custo, superstring = self._executar_caso(sequencias)

        self.assertEqual(custo, 12)
        self.assertEqual(len(superstring), custo)
        for seq in sequencias:
            self.assertIn(seq, superstring)

    def test_caso_teste_4(self):
        sequencias = carregar_sequencias_arquivo(BASE_DIR / "caso_teste_4.txt")
        _, custo, superstring = self._executar_caso(sequencias)

        self.assertEqual(custo, 15)
        self.assertEqual(len(superstring), custo)
        for seq in sequencias:
            self.assertIn(seq, superstring)

    def test_grafo_vazio_e_unitario(self):
        caminho_vazio, custo_vazio, superstring_vazia = self._executar_caso([])
        self.assertEqual(caminho_vazio, [0])
        self.assertEqual(custo_vazio, 0)
        self.assertEqual(superstring_vazia, "")

        _, custo_unit, superstring_unit = self._executar_caso(["ACGT"])
        self.assertEqual(custo_unit, 4)
        self.assertEqual(superstring_unit, "ACGT")


if __name__ == "__main__":
    unittest.main()
