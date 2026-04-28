# Problema Knapsack 0/1

def knapsack(valores, pesos, capacidad):
    n = len(valores)
    
    # Crear tabla DP
    dp = [[0]*(capacidad+1) for _ in range(n+1)]

    # Llenar la tabla
    for i in range(1, n+1):
        for w in range(capacidad+1):
            if pesos[i-1] <= w:
                dp[i][w] = max(
                    dp[i-1][w], 
                    dp[i-1][w - pesos[i-1]] + valores[i-1]
                )
            else:
                dp[i][w] = dp[i-1][w]

    return dp


# 🔹 Backtracking para encontrar solución
def obtener_seleccion(dp, pesos, valores, capacidad):
    i = len(valores)
    w = capacidad
    seleccion = []

    while i > 0 and w > 0:
        # Si cambió, el objeto fue incluido
        if dp[i][w] != dp[i-1][w]:
            seleccion.append(i-1)
            w -= pesos[i-1]
        i -= 1

    return seleccion


# 🔹 PROGRAMA PRINCIPAL
valores = [7, 9, 4, 6]
pesos = [3, 5, 2, 4]
capacidad = 10

dp = knapsack(valores, pesos, capacidad)

print("Valor máximo:", dp[len(valores)][capacidad])

seleccion = obtener_seleccion(dp, pesos, valores, capacidad)

print("Proyectos seleccionados:")
nombres = ["HealthTech", "AI", "GreenTech", "Fintech"]

for i in seleccion:
    print("-", nombres[i])