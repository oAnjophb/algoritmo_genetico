import math

# =============================================
# CORRETO!
LIMITE_MIN_boha: float = -50.0
LIMITE_MAX_boha: float = 50.0

def calcular_fitness_boha(cromossomo: list[float]) -> float:
    x1 = cromossomo[0]
    x2 = cromossomo[1]
    
    termo1 = x1**2
    termo2 = 2 * (x2**2)
    termo3 = 0.3 * math.cos(3 * math.pi * x1)
    termo4 = 0.4 * math.cos(4 * math.pi * x2)
    
    return termo1 + termo2 - termo3 - termo4 + 0.7