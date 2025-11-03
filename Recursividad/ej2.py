
""" def max_lista(lista, aux):
    if aux == len(lista):
        if max == None:
            max = lista[0]
        return max
    if lista[0] > lista[aux]:
        pass
    else:
        max = lista[aux]
        return max_lista(lista, aux+1)
    return max_lista(lista, aux+1)



lista = input("Ingrese una seria de números separados por comas:\n--> ")

print(max_lista(lista, 0))  """

def encontrar_maximo(lista):
    if len(lista) == 1:
        return lista[0]
    maximo_elemento = lista[0]
    maximo_del_resto = encontrar_maximo(lista[1:])
    if maximo_elemento > maximo_del_resto:
        return maximo_elemento
    else:
        return maximo_del_resto

lista = input("Ingrese una seria de números separados por comas:\n--> ")
lista = list(lista)
print(encontrar_maximo(lista))
