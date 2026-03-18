import random

# Configurações do Algoritmo
ALVO = "ALGORITMO GENETICO"
GENES = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"
TAMANHO_POPULACAO = 100
TAXA_MUTACAO = 0.01

def criar_individuo():
    return ''.join(random.choice(GENES) for _ in range(len(ALVO)))

def calcular_fitness(individuo):
    # Quanto mais letras iguais ao alvo, maior a pontuação
    return sum(1 for i, j in zip(individuo, ALVO) if i == j)

def mutacao(individuo):
    individuo_lista = list(individuo)
    for i in range(len(individuo_lista)):
        if random.random() < TAXA_MUTACAO:
            individuo_lista[i] = random.choice(GENES)
    return ''.join(individuo_lista)

# --- Execução Simples ---
populacao = [criar_individuo() for _ in range(TAMANHO_POPULACAO)]
geracao = 0

while True:
    populacao.sort(key=calcular_fitness, reverse=True)
    melhor = populacao[0]
    
    print(f"Geração {geracao} | Melhor: {melhor} | Fitness: {calcular_fitness(melhor)}")
    
    if melhor == ALVO:
        break
        
    # Cria nova geração baseada no melhor indivíduo (simplificado)
    proxima_geracao = [melhor] # Elitismo
    while len(proxima_geracao) < TAMANHO_POPULACAO:
        filho = mutacao(melhor)
        proxima_geracao.append(filho)
    
    populacao = proxima_geracao
    geracao += 1
