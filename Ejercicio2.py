# ------- Permutaciones ---------
def permutaciones(lista, paso=0):
    if paso == len(lista):
        print(lista)
    else:
        for i in range(paso, len(lista)):
            # intercambiar posiciones
            lista[paso], lista[i] = lista[i], lista[paso]
            permutaciones(lista, paso + 1)
            # regresar al estado original (backtracking)
            lista[paso], lista[i] = lista[i], lista[paso]

# --------- Palíndromo ------------
def esPalindromo(palabra):
    if len(palabra) <= 1:
        return True
    if palabra[0] != palabra[-1]:
        return False
    return esPalindromo(palabra[1:-1])

# --------- Main -----------
if __name__ == "__main__":
    print("=== Permutaciones ===")
    elementos = ["A", "B", "C"]
    permutaciones(elementos)

    print("\n=== Palíndromos ===")
    palabras = ["oso", "python", "radar", "casa"]
    for p in palabras:
        print(p, "->", esPalindromo(p))
