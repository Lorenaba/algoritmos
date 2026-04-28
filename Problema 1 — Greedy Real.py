# Algoritmo avido para un cajero automático
def cajero(monto):
    # Lista de billetes disponibles (de mayor a menor)
    billetes = [50000, 20000, 10000, 5000, 1000]
    
    # Diccionario para guardar el resultado
    resultado = {}

    # Recorremos cada tipo de billete
    for b in billetes:
        # Calculamos cuántos billetes caben en el monto
        cantidad = monto // b
        
        # Si se puede usar al menos uno, lo guardamos
        if cantidad > 0:
            resultado[b] = cantidad
            
            # Restamos el valor usado al monto
            monto -= cantidad * b

    # Retornamos la distribución de billetes
    return resultado


# 🔹 PROGRAMA PRINCIPAL
monto = 87500

# Llamamos la función
resultado = cajero(monto)

# Mostramos el resultado
print("Distribución de billetes:")
for billete, cantidad in resultado.items():
    print(f"{cantidad} billete(s) de ${billete}")