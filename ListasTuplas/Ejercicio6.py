#Ejercicio 6
#Escribir un programa que almacene las asignaturas de un curso
#(por ejemplo Matemáticas, Física, Química, Historia y Lengua)
#en una lista, pregunte al usuario la nota que ha sacado en cada
#asignatura y elimine de la lista las asignaturas aprobadas.

#Al final el programa debe mostrar por pantalla
#las asignaturas que el usuario tiene que repetir.

#curso=["Matemáticas", "Física", "Química", "Historia", "Lengua"]
curso=["Matemáticas", "Física", "Química", "Historia", "Lengua"]
print(len(curso))
print("="*20)
for i in curso:
    nota_usuario = input(f"Qué nota has sacado en {i}: ")
print("="*20)

