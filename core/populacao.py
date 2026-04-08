import random

# =================================================
# CORRETO!

def gerar_populacao_inicial(lim_min: float, lim_max: float, tamanho_da_populacao: int) -> list[list[float]]:
    populacao: list[list[float]] = []
    
    for _ in range(tamanho_da_populacao):
        gene_x1: float = random.uniform(lim_min, lim_max)
        gene_x2: float = random.uniform(lim_min, lim_max)
        
        cromossomo: list[float] = [gene_x1, gene_x2] 
        populacao.append(cromossomo)
        
    return populacao