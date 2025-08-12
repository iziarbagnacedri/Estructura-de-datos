#EJERCICIO 2
#Realizar una función que, dada una cadena de caracteres y un carácter como parámetros, encuentre la
#cantidad máxima de ocurrencias del carácter en la cadena

def cant_max_de_ocurrencias(cadena,caracter):
    cant_max = 0
    for letra in cadena:
        if letra == caracter:
            cant_max += 1
    return cant_max;

a = cant_max_de_ocurrencias("hhhhola","0")
print(a)
            