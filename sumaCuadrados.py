# suma_cuadrados.py

import time


# Algoritmo de fuerza bruta (iterativa)

def suma_cuadrados_bruta(n):
    total = 0
    for i in range(1, n + 1):
        total += i**2
    return total


# Algoritmo óptimo (fórmula)

def suma_cuadrados_optimo(n):
    return n * (n + 1) * (2 * n + 1) // 6


# Medición de tiempo

n = 1000000  

# Fuerza bruta
inicio_bruta = time.time()
resultado_bruta = suma_cuadrados_bruta(n)
fin_bruta = time.time()
tiempo_bruta = fin_bruta - inicio_bruta

# Algoritmo óptimo
inicio_optimo = time.time()
resultado_optimo = suma_cuadrados_optimo(n)
fin_optimo = time.time()
tiempo_optimo = fin_optimo - inicio_optimo


print("*" * 50)
print("1. Algoritmo de Fuerza Bruta (Iterativa)")
print("*" * 50)
print("Descripción: Suma los cuadrados de los primeros n números recorriendo cada número.")
print("Resultado:", resultado_bruta)
print(f"Tiempo de ejecución: {fin_bruta - inicio_bruta:.6f} segundos")
print("\n" + "-" * 50)

print("*" * 50)
print("2. Algoritmo Óptimo (Fórmula )")
print("*" * 50)
print("Descripción: Calcula la suma usando una fórmula directa.")
print("Resultado:", resultado_optimo)
print(f"Tiempo de ejecución: {fin_optimo - inicio_optimo:.6f} segundos")
print("*" * 50)
