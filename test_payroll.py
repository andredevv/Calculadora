import unittest
from payroll import (
    inss_desconto,
    fgts_deposito,
    hora_extra_valor,
    adicional_noturno_valor,
    vale_transporte_desconto,
    decimo_terceiro,
    ferias_valor,
    irrf_desconto,
    calcular_folha,
)


class InssTests(unittest.TestCase):
    def test_isento_zero(self):
        self.assertEqual(inss_desconto(0), 0.0)

    def test_primeira_faixa(self):
        self.assertAlmostEqual(inss_desconto(1412.00), round(1412.00 * 0.075, 2))

    def test_teto(self):
        self.assertEqual(inss_desconto(10000.00), 951.14)

    def test_faixa_intermediaria(self):
        # R$ 3.000,00: 7,5% até 1412 + 9% de 1412,01 a 2666,68 + 12% do restante
        esperado = (1412.00 * 0.075) + ((2666.68 - 1412.00) * 0.09) + ((3000.00 - 2666.68) * 0.12)
        self.assertAlmostEqual(inss_desconto(3000.00), round(esperado, 2), places=1)


class FgtsTests(unittest.TestCase):
    def test_oitocentos_porcento(self):
        self.assertEqual(fgts_deposito(1000.00), 80.00)

    def test_zero(self):
        self.assertEqual(fgts_deposito(0), 0.0)


class HoraExtraTests(unittest.TestCase):
    def test_hora_extra_50_porcento(self):
        # salário 4400, carga 44/semana => hora = 4400/(44*4.33) ≈ 23.09
        # 10h extra * 23.09 * 1.5 ≈ 346.42
        resultado = hora_extra_valor(4400.00, 10)
        self.assertAlmostEqual(resultado, 346.42, places=1)

    def test_zero_horas(self):
        self.assertEqual(hora_extra_valor(4400.00, 0), 0.0)


class AdicionalNoturnoTests(unittest.TestCase):
    def test_noturno_25_porcento(self):
        # salário 4400, carga 44/semana => hora ≈ 23.09
        # 10h noturna * 23.09 * 1.25 ≈ 288.68
        resultado = adicional_noturno_valor(4400.00, 10)
        self.assertAlmostEqual(resultado, 288.68, places=1)

    def test_zero_horas(self):
        self.assertEqual(adicional_noturno_valor(4400.00, 0), 0.0)


class ValeTransporteTests(unittest.TestCase):
    def test_seis_porcento(self):
        self.assertEqual(vale_transporte_desconto(1000.00), 60.00)


class DecimoTerceiroTests(unittest.TestCase):
    def test_um_ano_inteiro(self):
        self.assertEqual(decimo_terceiro(3000.00, 12), 3000.00)

    def test_seis_meses(self):
        self.assertEqual(decimo_terceiro(3000.00, 6), 1500.00)

    def test_invalido(self):
        with self.assertRaises(ValueError):
            decimo_terceiro(3000.00, 13)


class FeriasTests(unittest.TestCase):
    def test_mais_um_terco(self):
        self.assertAlmostEqual(ferias_valor(3000.00), 4000.00)


class IrrfTests(unittest.TestCase):
    def test_isento(self):
        self.assertEqual(irrf_desconto(2000.00), 0.0)

    def test_com_dependentes(self):
        self.assertGreaterEqual(irrf_desconto(5000.00, 2), 0.0)


class FolhaCompletaTests(unittest.TestCase):
    def test_resultado_positivo(self):
        folha = calcular_folha(4000.00, horas_extra=5, horas_noturnas=3, dependentes=1)
        self.assertGreater(folha.liquido, 0)
        self.assertGreater(folha.fgts, 0)
        self.assertGreater(folha.custo_empregador, folha.bruto)

    def test_fgts_nao_desconta_do_funcionario(self):
        folha = calcular_folha(4000.00)
        # FGTS é custo do empregador, não desconto do funcionário
        self.assertEqual(folha.fgts, round(4000.00 * 0.08, 2))


if __name__ == "__main__":
    unittest.main()
