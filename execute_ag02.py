from core.motor_ag import executar_experimento
from core.operadores import sofrer_mutacao_perturbacao
from problems.camel_back import LIMITE_MIN_camel, LIMITE_MAX_camel, calcular_fitness_camel

def executar_ag_2_camel_back():
    print("Lançando 100 indivíduos no método 'Camel Back' ...")
    executar_experimento(
        nome_problema="AG 2 (Problema Camel Back 3)",
        limite_min=LIMITE_MIN_camel, limite_max=LIMITE_MAX_camel,
        funcao_fitness=calcular_fitness_camel,
        tamanho_populacao=100, numero_de_geracoes=50,
        meta=0.0, tolerancia=1e-3, numero_execucoes=30,
        funcao_mutacao=lambda c: sofrer_mutacao_perturbacao(c, LIMITE_MIN_camel, LIMITE_MAX_camel, taxa_mutacao=0.35, perturbacao=0.25)
    )

if __name__ == "__main__":
    executar_ag_2_camel_back()