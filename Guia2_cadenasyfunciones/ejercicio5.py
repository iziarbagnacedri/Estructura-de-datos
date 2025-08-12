#EJERCICIO 5

#Realizar una función que, dada una cadena de caracteres encuentre y visualice la palabra más larga y la
#más pequeña dentro de esta


def palabra_corta_y_larga(cadena):
    palabras = cadena.split()
    palabra_larga = palabras[0]
    palabra_corta = palabras[0]
    
    for palabra in palabras:
        if len(palabra) > len(palabra_larga):
            palabra_larga = palabra
        if len(palabra) < len(palabra_corta):
            palabra_corta = palabra
    
    print("Palabra más corta:", palabra_corta)
    print("Palabra más larga:", palabra_larga)
    
palabra_corta_y_larga("Python es un lenguaje de programación poderoso")
