#EJERCICIO 7

#Realizar una función que reciba como parámetros una lista de elementos y un elemento que se desea
#eliminar de la lista y retorne la lista con los elementos eliminados si coinciden con el parámetro que paso el
#usuario. El id de la lista antes de eliminar elementos ¿Debería ser el mismo id luego de que se eliminen
#elementos? ¿Por qué sí o por qué no?

def funcion(lista,elemento_a_eliminar):
    print(id(lista))
    for i in lista:
        if i == elemento_a_eliminar:
            lista.remove(i)
    print(lista)
    print(id(lista))
    return;

funcion([1,2,3,4,5],3)  #el id no cambia porque las listas so mutables


            