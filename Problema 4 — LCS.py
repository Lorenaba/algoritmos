# ---------------------------------------------
# ALGORITMO LCS (Subsecuencia Común Más Larga)
# ---------------------------------------------

# Función para construir la tabla dinámica
def lcs(X, Y):
    # Longitud de las cadenas
    m = len(X)
    n = len(Y)

    # Crear la matriz (m+1 x n+1) llena de ceros
    # Filas = caracteres de X
    # Columnas = caracteres de Y
    dp = [[0 for _ in range(n+1)] for _ in range(m+1)]

    # Llenar la tabla
    for i in range(1, m+1):
        for j in range(1, n+1):

            # Si los caracteres coinciden
            if X[i-1] == Y[j-1]:
                # Se suma 1 al valor diagonal
                dp[i][j] = dp[i-1][j-1] + 1

            else:
                # Si son diferentes, se toma el máximo
                # entre la celda de arriba o la de la izquierda
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # Retorna la tabla completa
    return dp


# Función para reconstruir la LCS (backtracking)
def obtener_lcs(dp, X, Y):
    # Empezamos desde la esquina inferior derecha
    i = len(X)
    j = len(Y)

    # Aquí iremos guardando la subsecuencia
    lcs = ""

    # Mientras no lleguemos al inicio
    while i > 0 and j > 0:

        # Si los caracteres coinciden
        if X[i-1] == Y[j-1]:
            # Agregamos el carácter a la LCS
            lcs = X[i-1] + lcs

            # Nos movemos en diagonal
            i -= 1
            j -= 1

        # Si no coinciden, nos movemos hacia el mayor valor
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1  # arriba
        else:
            j -= 1  # izquierda

    return lcs


# ---------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------

# Cadenas a comparar
v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

# Construir la tabla
dp = lcs(v1, v2)

# Obtener la subsecuencia común más larga
resultado = obtener_lcs(dp, v1, v2)

# Mostrar resultados
print("Cadena 1:", v1)
print("Cadena 2:", v2)
print("LCS encontrada:", resultado)
print("Longitud de la LCS:", len(resultado))