import time
import random

lista = list(range(1, 20001))

#Búsqueda lineal la más lenta
def busqueda_lineal(lista, objetivo):
  
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1

# Búsqueda binaria en principio la más rápida
def busqueda_binaria(lista, objetivo):
  
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
  
tiempos_lineal = []
tiempos_binaria = []
objetivos = random.sample(lista, 10)

for objetivo in objetivos:
  
    inicio = time.time()
    busqueda_lineal(lista, objetivo)
    fin = time.time()
    tiempos_lineal.append(fin - inicio)

    inicio = time.time()
    busqueda_binaria(lista, objetivo)
    fin = time.time()
    tiempos_binaria.append(fin - inicio)

promedio_lineal = sum(tiempos_lineal) / len(tiempos_lineal)
promedio_binaria = sum(tiempos_binaria) / len(tiempos_binaria)

print(f"Tiempo promedio búsqueda lineal: {promedio_lineal} segundos")
print(f"Tiempo promedio búsqueda binaria: {promedio_binaria} segundos")