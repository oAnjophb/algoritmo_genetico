
# ==============================================
# CORRETO!

LIMITE_MIN_camel: float = -5.0
LIMITE_MAX_camel: float = 5.0

def calcular_fitness_camel(cromossomo: list[float]) -> float:
    x1: float = cromossomo[0]
    x2: float = cromossomo[1]
    
    # Quebrando a fórmula f(x) = 2x1^2 - 1.05x1^4 + (1/6)x1^6 + x1x2 + x2^2
    termo1: float = 2 * (x1**2)
    termo2: float = 1.05 * (x1**4)
    termo3: float = (1 / 6.0) * (x1**6)
    termo4: float = x1 * x2
    termo5: float = x2**2
    
    fitness: float = termo1 - termo2 + termo3 + termo4 + termo5
    
    return fitness