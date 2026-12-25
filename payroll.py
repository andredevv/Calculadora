"""Cálculos trabalhistas e de folha de pagamento (CLT - Brasil).

Todas as funções são puras: recebem valores e devolvem resultados,
sem efeitos colaterais. Use para estimativas; não substitui folha oficial.
"""
from __future__ import annotations

from dataclasses import dataclass

# Tabelas de referência aproximada (consulte a tabela oficial em vigor).
# INSS: (limite_da_faixa, alíquota)
INSS_BRACKETS = [
    (1412.00, 0.075),
    (2666.68, 0.09),
    (4000.03, 0.12),
    (7786.02, 0.14),
]
INSS_TETO_DESCONTO = 951.14
INSS_SALARIO_TETO = 7786.02

# IRRF: (base_de_calculo_minima, alíquota, parcela_a_deduzir)
IRRF_BRACKETS = [
    (0.00, 0.00, 0.00),
    (2259.21, 0.075, 169.44),
    (2826.66, 0.15, 381.44),
    (3751.06, 0.225, 662.77),
    (4664.69, 0.275, 896.00),
]
DEPENDENTE_IRRF = 189.59


def inss_desconto(salario_bruto: float) -> float:
    """Desconto do INSS sobre o salário bruto."""
    if salario_bruto <= 0:
        return 0.0
    if salario_bruto > INSS_SALARIO_TETO:
        return INSS_TETO_DESCONTO
    resultado = 0.0
    anterior = 0.0
    for limite, aliquota in INSS_BRACKETS:
        if salario_bruto <= anterior:
            break
        trecho = min(salario_bruto, limite) - anterior
        if trecho > 0:
            resultado += trecho * aliquota
        anterior = limite
    return round(resultado, 2)


def fgts_deposito(salario_base: float) -> float:
    """Depósito do FGTS feito pelo empregador (8% do salário base)."""
    return round(salario_base * 0.08, 2)


def hora_extra_valor(salario_base: float, horas: int, carga_semanal: int = 44) -> float:
    """Valor das horas extras com adicional de 50% sobre a hora normal."""
    if horas <= 0:
        return 0.0
    hora_normal = salario_base / (carga_semanal * 4.33)
    return round(hora_normal * horas * 1.5, 2)


def adicional_noturno_valor(salario_base: float, horas_noturnas: int,
                            carga_semanal: int = 44) -> float:
    """Adicional noturno de 25% sobre a hora normal para horas noturnas."""
    if horas_noturnas <= 0:
        return 0.0
    hora_normal = salario_base / (carga_semanal * 4.33)
    return round(hora_normal * horas_noturnas * 1.25, 2)


def vale_transporte_desconto(salario_base: float) -> float:
    """Desconto máximo de 6% do salário base para vale-transporte."""
    return round(salario_base * 0.06, 2)


def decimo_terceiro(salario_base: float, meses_trabalhados: int) -> float:
    """13º salário: 1/12 do salário por mês trabalhado."""
    if meses_trabalhados < 0 or meses_trabalhados > 12:
        raise ValueError("meses_trabalhados deve estar entre 0 e 12")
    return round(salario_base * meses_trabalhados / 12, 2)


def ferias_valor(salario_base: float) -> float:
    """Férias: salário mais 1/3 constitucional."""
    return round(salario_base * (1 + 1 / 3), 2)


def irrf_desconto(salario_bruto: float, dependentes: int = 0) -> float:
    """Desconto do IRRF sobre o salário bruto após INSS e dependentes."""
    base = salario_bruto - inss_desconto(salario_bruto) - dependentes * DEPENDENTE_IRRF
    if base <= 2259.20:
        return 0.0
    aliquota = 0.0
    parcela = 0.0
    for limite, ali, parc in IRRF_BRACKETS:
        if base > limite:
            aliquota = ali
            parcela = parc
    return max(0.0, round(base * aliquota - parcela, 2))


@dataclass
class FolhaResultado:
    salario_base: float
    horas_extra: int
    horas_noturnas: int
    dependentes: int
    bruto: float
    inss: float
    irrf: float
    vale_transporte: float
    fgts: float
    liquido: float
    custo_empregador: float


def calcular_folha(salario_base: float, horas_extra: int = 0,
                   horas_noturnas: int = 0, dependentes: int = 0,
                   vale_transporte: bool = True) -> FolhaResultado:
    """Calcula a folha de pagamento completa com base no salário."""
    he = hora_extra_valor(salario_base, horas_extra)
    hn = adicional_noturno_valor(salario_base, horas_noturnas)
    bruto_total = round(salario_base + he + hn, 2)
    inss = inss_desconto(bruto_total)
    irrf = irrf_desconto(bruto_total, dependentes)
    vt = vale_transporte_desconto(salario_base) if vale_transporte else 0.0
    descontos = inss + irrf + vt
    liquido = round(bruto_total - descontos, 2)
    fgts = fgts_deposito(salario_base)
    custo_empregador = round(bruto_total + fgts, 2)
    return FolhaResultado(
        salario_base=salario_base,
        horas_extra=horas_extra,
        horas_noturnas=horas_noturnas,
        dependentes=dependentes,
        bruto=bruto_total,
        inss=inss,
        irrf=irrf,
        vale_transporte=vt,
        fgts=fgts,
        liquido=liquido,
        custo_empregador=custo_empregador,
    )
