import sqlite3
import unittest
from unittest.mock import Mock

from app import buscar, laboratorio, login


class LoginLocal(unittest.TestCase):
    def setUp(self):
        self.db = laboratorio("D'Ávila", "exemplo-local")
        self.addCleanup(self.db.close)

    def test_nome_com_apostrofo(self):
        self.assertTrue(login(self.db, "D'Ávila", "exemplo-local"))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.db, "D'Ávila", "outra"))

    def test_nome_ausente(self):
        self.assertFalse(login(self.db, "Ana", "exemplo-local"))

    def test_consulta_separa_dados(self):
        banco = Mock()
        buscar(banco, "D'Ávila")
        banco.execute.assert_called_once_with(
            "SELECT sal, resumo FROM usuarios WHERE nome = ?", ("D'Ávila",)
        )

    def test_antes_e_depois(self):
        # Reprodução mínima da versão antiga, com valor fixo e banco em memória.
        nome = "D'Ávila"
        antiga = "SELECT sal, resumo FROM usuarios WHERE nome = '" + nome + "'"
        with self.assertRaises(sqlite3.OperationalError):
            self.db.execute(antiga)
        self.assertIsNotNone(buscar(self.db, nome))
