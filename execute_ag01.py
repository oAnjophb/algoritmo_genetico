from core.motor_ag import executar_experimento
from core.operadores import sofrer_mutacao_simples
from problems.bohachevsky import LIMITE_MIN_boha, LIMITE_MAX_boha, calcular_fitness_boha

def executar_ag_1_bohachevsky():
    print("Lançando 200 indivíduos no método 'bohachevsky' ...")
    executar_experimento(
        nome_problema="AG 1 (Problema Bohachevsky 1)",
        limite_min=LIMITE_MIN_boha, limite_max=LIMITE_MAX_boha,
        funcao_fitness=calcular_fitness_boha,
        tamanho_populacao=200, numero_de_geracoes=50,
        meta=0.0, tolerancia=0.01, numero_execucoes=30,
        # Injetamos a mutação simples com os parâmetros específicos
        funcao_mutacao=lambda c: sofrer_mutacao_simples(c, LIMITE_MIN_boha, LIMITE_MAX_boha, taxa_mutacao=0.50)
    )

if __name__ == "__main__":
    executar_ag_1_bohachevsky()