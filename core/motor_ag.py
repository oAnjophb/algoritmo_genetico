import random
from typing import Callable

from core.populacao import gerar_populacao_inicial
from core.operadores import crossover

def selecionar_por_torneio(populacao: list[list[float]], fitness_populacao: list[float], k: int = 10) -> list[float]:
    k = min(k, len(populacao))
    indices = random.sample(range(len(populacao)), k)
    melhor_indice = indices[0]
    melhor_fitness = fitness_populacao[melhor_indice]

    for indice in indices[1:]:
        fitness_atual = fitness_populacao[indice]
        if fitness_atual < melhor_fitness:
            melhor_fitness = fitness_atual
            melhor_indice = indice

    return populacao[melhor_indice]



def avaliar_populacao(
    populacao: list[list[float]], funcao_fitness: Callable[[list[float]], float]
) -> tuple[list[float], list[float], float]:
    fitness_populacao = []
    melhor_individuo = populacao[0]
    melhor_fitness = float("inf")

    for individuo in populacao:
        fitness_atual = funcao_fitness(individuo)
        fitness_populacao.append(fitness_atual)
        
        if fitness_atual < melhor_fitness:
            melhor_fitness = fitness_atual
            melhor_individuo = individuo

    return fitness_populacao, melhor_individuo, melhor_fitness



def gerar_filho(
    populacao: list[list[float]], fitness_populacao: list[float], 
    funcao_mutacao: Callable[[list[float]], list[float]]
) -> list[float]:
    pai = selecionar_por_torneio(populacao, fitness_populacao, 10)
    mae = selecionar_por_torneio(populacao, fitness_populacao, 10)
    
    filho = crossover(pai, mae)
    filho = funcao_mutacao(filho)
    return filho



def executar_uma_rodada(
    limite_min: float, limite_max: float, funcao_fitness: Callable[[list[float]], float],
    tamanho_populacao: int, numero_de_geracoes: int, meta: float, tolerancia: float,
    funcao_mutacao: Callable[[list[float]], list[float]]
) -> tuple[float, list[float], int, int, bool]:
    
    nfe = 0
    
    def fitness_contado(cromossomo: list[float]) -> float:
        nonlocal nfe
        nfe += 1
        return funcao_fitness(cromossomo)

    populacao = gerar_populacao_inicial(limite_min, limite_max, tamanho_populacao)
    fitness_populacao, melhor_ind, melhor_fit = avaliar_populacao(populacao, fitness_contado)

    """REVISAR ESSE TRECHO!!! ======================================="""
    if melhor_fit <= (meta + tolerancia):
        return melhor_fit, melhor_ind, nfe, 0, True
    """============================================================="""

    geracoes_executadas = 0
    
    for _ in range(numero_de_geracoes):
        geracoes_executadas += 1
        
        nova_populacao = [melhor_ind]
        nova_fitness = [melhor_fit]

        for _ in range(tamanho_populacao - 1):
            filho = gerar_filho(populacao, fitness_populacao, funcao_mutacao)
            
            fit_filho = fitness_contado(filho)
            nova_populacao.append(filho)
            nova_fitness.append(fit_filho)
            
            # Atualiza o melhor global caso o filho seja o novo campeão
            if fit_filho < melhor_fit:
                melhor_fit = fit_filho
                melhor_ind = filho
            
            # Condição de parada antecipada: achou a solução
            if melhor_fit <= (meta + tolerancia):
                return melhor_fit, melhor_ind, nfe, geracoes_executadas, True

        # Avança a geração
        populacao = nova_populacao
        fitness_populacao = nova_fitness

    return melhor_fit, melhor_ind, nfe, geracoes_executadas, False

# (Abaixo disso, mantém-se a função executar_experimento como estava antes)

def executar_experimento(
    nome_problema: str, limite_min: float, limite_max: float, funcao_fitness: Callable[[list[float]], float],
    tamanho_populacao: int, numero_de_geracoes: int, meta: float, tolerancia: float, numero_execucoes: int,
    funcao_mutacao: Callable[[list[float]], list[float]] # <--- Repassa para a rodada
) -> None:
    sucessos, soma_nfe, soma_nfe_sucesso = 0, 0, 0
    melhor_global_fitness = float("inf")
    melhor_global_individuo: list[float] = [0.0, 0.0]

    for _ in range(numero_execucoes):
        melhor_fitness, melhor_individuo, nfe, _, sucesso = executar_uma_rodada(
            limite_min, limite_max, funcao_fitness, tamanho_populacao,
            numero_de_geracoes, meta, tolerancia, funcao_mutacao
        )
        soma_nfe += nfe
        if sucesso:
            sucessos += 1
            soma_nfe_sucesso += nfe
        if melhor_fitness < melhor_global_fitness:
            melhor_global_fitness = melhor_fitness
            melhor_global_individuo = melhor_individuo

    sr = sucessos / numero_execucoes
    nfe_medio = soma_nfe / numero_execucoes
    nfe_medio_sucesso = (soma_nfe_sucesso / sucessos) if sucessos > 0 else 0.0

    print("=" * 50)
    print(f"RESULTADO FINAL DO {nome_problema}\n")
    print(f"Melhor coordenada global: x1 = {melhor_global_individuo[0]:.5f} | x2 = {melhor_global_individuo[1]:.5f}")
    print(f"Melhor fitness global: {melhor_global_fitness:.5f}\n")
    print(f"SR (taxa de acerto): {sr * 100:.2f}% ({sucessos}/{numero_execucoes})")
    print(f"NFE medio (todas as execucoes): {nfe_medio:.2f}")
    print(f"NFE medio (apenas sucessos): {nfe_medio_sucesso:.2f}")