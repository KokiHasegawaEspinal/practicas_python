#Ejercicio 7
#Escribir un programa que almacene el abecedario en una
#lista, elimine de la lista las letras que ocupen posiciones
#múltiplos de 3, y muestre por pantalla la lista resultante.

abecedario = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
print("Letras a eliminar:")
for i in range(len(abecedario)-1,-1,-1):
    if (i+1) % 3 == 0:
        print(f"Índice: {i}, Posición: {i+1}, Letra: {abecedario[i]} ")
        abecedario.pop(i)
print(abecedario)

#Índice: 23, Posición: 24, Letra: x