#EJERCICIO 3
#Realizar 3 ejemplos de cómo Python representa los números complejos.
#¿Los complejos son mutables o inmutables? ¡¡Demuéstralo!

z1 = 3 + 1j    #crear complejo literal
print(type(z1))

z2 = complex(4,5)  #usar función complex
print(type(z2))

z3 = 1 - 1j         #obtener parte real e imaginaria
print(z3.real)      # 1.0
print(z3.imag)      # -1.0
