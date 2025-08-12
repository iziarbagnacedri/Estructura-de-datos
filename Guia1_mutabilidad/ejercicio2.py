#EJERCICIO 2
#Investigar 5 métodos que le permitan modificar una lista dada, implemente un ejemplo de código con cada
#uno de los métodos investigados y demuestre en cada uno de estos ejercicios que la lista es un tipo de dato
#mutable

lista = [1,2,3,4,5]
print(id(lista))
lista.append(9) # no tengo que volver a reasignar 
print(id(lista))

lista = ["a","b","c"]
print(id(lista))
print(lista)
lista.extend(["d","e"])
print(id(lista))
print(lista)


lista = [1, 2, 3]
print("Antes:", lista, "id:", id(lista))

lista.insert(1, 10)  # inserta 10 en índice 1
print("Después:", lista, "id:", id(lista))


lista = [1, 2, 3, 2]
print("Antes:", lista, "id:", id(lista))

lista.remove(3)
print("Después:", lista, "id:", id(lista))


lista = [1, 2, 3]
print("Antes:", lista, "id:", id(lista))

elemento = lista.pop()  # saca el último elemento
print("Después:", lista, "id:", id(lista))
print("Elemento eliminado:", elemento)

