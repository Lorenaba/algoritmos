import heapq

# Clase para nodos del árbol
class Nodo:
    def __init__(self, palabra, frecuencia):
        self.palabra = palabra
        self.frecuencia = frecuencia
        self.izq = None
        self.der = None

    # Para que heapq pueda comparar nodos
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia


# Función para construir el árbol de Huffman
def construir_huffman(frecuencias):
    heap = []

    # Crear nodos iniciales
    for palabra, freq in frecuencias.items():
        heapq.heappush(heap, Nodo(palabra, freq))

    # Construcción del árbol
    while len(heap) > 1:
        nodo1 = heapq.heappop(heap)
        nodo2 = heapq.heappop(heap)

        nuevo = Nodo(None, nodo1.frecuencia + nodo2.frecuencia)
        nuevo.izq = nodo1
        nuevo.der = nodo2

        heapq.heappush(heap, nuevo)

    return heap[0]


# Generar códigos
def generar_codigos(nodo, codigo="", codigos={}):
    if nodo is None:
        return

    # Si es hoja
    if nodo.palabra is not None:
        codigos[nodo.palabra] = codigo

    generar_codigos(nodo.izq, codigo + "0", codigos)
    generar_codigos(nodo.der, codigo + "1", codigos)

    return codigos


# 🔹 PROGRAMA PRINCIPAL
frecuencias = {
    "ERROR": 45,
    "INFO": 120,
    "WARN": 30,
    "DEBUG": 80,
    "TRACE": 15
}

arbol = construir_huffman(frecuencias)
codigos = generar_codigos(arbol)

print("Códigos Huffman:")
for palabra, codigo in codigos.items():
    print(palabra, ":", codigo)