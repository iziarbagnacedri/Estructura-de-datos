#EJERCICIO 4 

#Realizar una función que dadas dos cadenas de caracteres de igual longitud N, verifique si existe alguna
#permutación posible en cualquiera de las cadenas, de modo que cada carácter de una cadena sea mayor o
#igual a cada carácter de la otra cadena, en el índice correspondiente. La función debe devolver verdadero
#si es posible la permutación en caso contrario devolverá falso.

def existe_permutacion_efficient(cadena1, cadena2):
    if len(cadena1) != len(cadena2):
        return False

    c1_ordenada = sorted(cadena1)
    c2_ordenada = sorted(cadena2)

    # Verificar si c1_ordenada >= c2_ordenada carácter a carácter
    mayor_o_igual_1 = all(c1 >= c2 for c1, c2 in zip(c1_ordenada, c2_ordenada))

    # Verificar si c2_ordenada >= c1_ordenada carácter a carácter
    mayor_o_igual_2 = all(c2 >= c1 for c1, c2 in zip(c1_ordenada, c2_ordenada))

    return mayor_o_igual_1 or mayor_o_igual_2

