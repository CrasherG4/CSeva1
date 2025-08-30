def invertir_cadena(texto):
    if texto == "":
        return ""
    else:
        return invertir_cadena(texto[1:]) + texto[0]

print(invertir_cadena("Hola mundo"))

def sumar_lista(lista):
    if not lista:
        return 0
    else:
        return lista[0] + sumar_lista(lista[1:])

print(sumar_lista([1, 2, 3, 4, 5]))

# Las recursivas son más fáciles de entender, el problema es que ocupan más memoria por cada llamada que guarda

def invertir_cadena_iterativa(texto):
    resultado = ""
    for letra in texto:
        resultado = letra + resultado
    return resultado
  
def sumar_lista_iterativa(lista):
    total = 0
    for numero in lista:
        total += numero
    return total
  
# Las interacticas no guardan ninguna llamada asíq que consumen menos