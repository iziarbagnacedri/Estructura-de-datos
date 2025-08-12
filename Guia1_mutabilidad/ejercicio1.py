#EJERCICIO 1
# Complete la siguiente tabla de tipos de datos con su mutabilidad (mutable/inmutable) y un ejemplo de
#código que justifique su afirmación

#tipo de dato: int,inmutable, ejemplo: 
"""x = 5
print(id(x))
x = x + 1
print(id(x))"""

#tipo de dato: str,inmutable, ejemplo:

"""cadena = "Hola Mundo"
print(id(cadena))
cadena[0] = "h"
print(cadena)""" #esto va a dar un error

#tipo de dato: float, inmutable
#tipo de dato: lista, mutable

"""lista = [1,2,3]
print(id(lista))
lista[0] = 2
print(lista)
print(id(lista))"""

#tipo de dato: tuple; inmutable
"""t = (1, 2, 3)
# t[0] = 10   # ❌ Error: 'tuple' object does not support item assignment

# Lo único que podés hacer es crear una tupla nueva
t = (10, 2, 3)
print(t)  # (10, 2, 3)"""

#tipo de dato: complex, inmutable
"""z = 3 + 4j
print(id(z))
z = z + 1      # nuevo objeto
print(id(z))   # id distinto"""

#tipo de dato: dict; mutable

"""d = {"a": 1, "b": 2}
print(id(d))
d["c"] = 3     # modifica el mismo objeto
print(id(d))   # id igual """

