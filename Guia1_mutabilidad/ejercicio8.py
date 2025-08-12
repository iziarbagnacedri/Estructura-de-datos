#EJERCICIO 8

#Utilice la misma función del ejercicio anterior, pero en vez de pasar como parámetro una lista, pase una
#cadena. ¿Obtiene el mismo resultado? ¿Por qué? ¿Cuál es la diferencia entre la lista y la cadena?

def funcion(cadena,elemento_a_eliminar):
    print(id(cadena))
    print(cadena)

    indice = cadena.find(elemento_a_eliminar)
    if indice != -1:
        nueva_cadena = cadena[:indice] + cadena[indice+1:]
    else:
        nueva_cadena= cadena
    print(nueva_cadena)  # "bnana"
    print(id(cadena))
    return;



#funcion("hola amigos como estan!!!","h")  #el id no cambia, no entiendo por qué

def probar():
    a = (1, 2, [1, 2, 3])
    a[2].append(4)
    print(a)
    
probar()
