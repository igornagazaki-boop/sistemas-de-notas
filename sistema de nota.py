import unittest
import sistema_academico


class TestSistemaAcademico(unittest.TestCase):

    def test_aprovacao_normal(self):
        """
        Testa o comportamento padrão para médias acima e abaixo do corte.
        Corte padrão explicitamente documentado: 6.0
        """
        self.assertEqual(sistema_academico.verificar_aprovacao(8.0), 'Aprovado')   # acima do corte
        self.assertEqual(sistema_academico.verificar_aprovacao(6.0), 'Aprovado')   # exatamente no corte
        self.assertEqual(sistema_academico.verificar_aprovacao(5.9), 'Reprovado')  # abaixo do corte

    def test_media_vazia(self):
        """
        Testa o caso extremo de uma lista de notas vazia.
        A função deve retornar 0.0 sem lançar ZeroDivisionError.
        """
        try:
            media = sistema_academico.calcular_media([])
            self.assertEqual(media, 0.0)
            self.assertEqual(sistema_academico.verificar_aprovacao(media), 'Reprovado')
        except ZeroDivisionError:
            self.fail(
                "calcular_media([]) lançou ZeroDivisionError — "
                "trate esse caso na implementação retornando 0.0."
            )

    def test_corte_zero(self):
        """
        Testa a estabilidade ao configurar a média mínima de corte como 0.
        Com corte 0, qualquer nota >= 0 deve resultar em Aprovado.
        O operador >= garante que 0.0 também seja aprovado.
        """
        self.assertEqual(sistema_academico.verificar_aprovacao(0.1, media_minima=0), 'Aprovado')
        self.assertEqual(sistema_academico.verificar_aprovacao(0.0, media_minima=0), 'Aprovado')  # fronteira inclusiva

    def test_calculo_media(self):
        """Testa a precisão matemática do cálculo da média."""
        notas = [10.0, 5.0, 7.5]
        esperado = (10.0 + 5.0 + 7.5) / 3
        self.assertAlmostEqual(sistema_academico.calcular_media(notas), esperado, places=2)

    def test_calculo_media_nota_unica(self):
        """Testa o cálculo com apenas uma nota — a média deve ser a própria nota."""
        self.assertAlmostEqual(sistema_academico.calcular_media([7.0]), 7.0, places=2)

    def test_corte_personalizado(self):
        """Testa aprovação com diferentes valores de corte explícitos."""
        self.assertEqual(sistema_academico.verificar_aprovacao(7.0, media_minima=7.0), 'Aprovado')
        self.assertEqual(sistema_academico.verificar_aprovacao(6.9, media_minima=7.0), 'Reprovado')


if __name__ == '__main__':
    unittest.main()
    