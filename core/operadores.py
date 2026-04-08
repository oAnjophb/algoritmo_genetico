import random
from typing import Callable

# =================================================
# CORRETO!


def selecao_natural(
    populacao: list[list[float]], funcao_fitness: Callable[[list[float]], float]
) -> list[float]:
    competidores: list[list[float]] = random.sample(populacao, 2)
    mais_apto: list[float] = competidores[0]
    melhor_fitness: float = funcao_fitness(mais_apto)

    for individuo in competidores[1:]:
        fitness_atual: float = funcao_fitness(individuo)
        if fitness_atual < melhor_fitness:
            melhor_fitness = fitness_atual
            mais_apto = individuo

    return mais_apto


# =================================================
# CORRETO!


def crossover(cromossomo_pai: list[float], cromossomo_mae: list[float]) -> list[float]:
    gene_filho_1: float = (cromossomo_pai[0] + cromossomo_mae[0]) / 2.0
    gene_filho_2: float = (cromossomo_pai[1] + cromossomo_mae[1]) / 2.0
    return [gene_filho_1, gene_filho_2]


# =================================================
# CORRETO!


def sofrer_mutacao_simples(
    cromossomo: list[float], lim_min: float, lim_max: float, taxa_mutacao: float = 0.50
) -> list[float]:
    if random.random() < taxa_mutacao:
        cromossomo[0] = random.uniform(lim_min, lim_max)
    if random.random() < taxa_mutacao:
        cromossomo[1] = random.uniform(lim_min, lim_max)
    return cromossomo


# =================================================
# CORRETO!


def sofrer_mutacao_perturbacao(
    cromossomo: list[float],
    lim_min: float,
    lim_max: float,
    taxa_mutacao: float = 0.50,
    perturbacao: float = 0.10,
) -> list[float]:
    amplitude: float = (lim_max - lim_min) * perturbacao

    if random.random() < taxa_mutacao:
        novo_valor = cromossomo[0] + random.uniform(-amplitude, amplitude)
        cromossomo[0] = min(max(novo_valor, lim_min), lim_max)
    if random.random() < taxa_mutacao:
        novo_valor = cromossomo[1] + random.uniform(-amplitude, amplitude)
        cromossomo[1] = min(max(novo_valor, lim_min), lim_max)

    return cromossomo
