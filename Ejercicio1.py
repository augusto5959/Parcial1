import random
import time

# ---------------- HeapSort ----------------
def heapSort(arr):
    n = len(arr)

    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

def heapify(arr, n, i):
    mayor = i
    izq = 2*i + 1
    der = 2*i + 2

    if izq < n and arr[izq] > arr[mayor]:
        mayor = izq
    if der < n and arr[der] > arr[mayor]:
        mayor = der
    if mayor != i:
        arr[i], arr[mayor] = arr[mayor], arr[i]
        heapify(arr, n, mayor)


# ------- QuickSort ------------
def quickSort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivote = arr[len(arr)//2]
        izq = [x for x in arr if x < pivote]
        medio = [x for x in arr if x == pivote]
        der = [x for x in arr if x > pivote]
        return quickSort(izq) + medio + quickSort(der)


# ------- CountingSort ------------
def countingSort(arr):
    if not arr:
        return arr
    maximo = max(arr)
    contador = [0] * (maximo + 1)

    for num in arr:
        contador[num] += 1

    resultado = []
    for i in range(len(contador)):
        resultado.extend([i] * contador[i])

    return resultado


# ------------ Main ----------
if __name__ == "__main__":
    # generar lista de 12,000 números aleatorios
    datos = [random.randint(0, 20000) for _ in range(12000)]

    # QuickSort
    copia = list(datos)
    inicio = time.time()
    quickSort(copia)
    fin = time.time()
    print("QuickSort:", round(fin - inicio, 6), "segundos")

    # HeapSort
    copia = list(datos)
    inicio = time.time()
    heapSort(copia)
    fin = time.time()
    print("HeapSort:", round(fin - inicio, 6), "segundos")

    # CountingSort
    copia = list(datos)
    inicio = time.time()
    countingSort(copia)
    fin = time.time()
    print("CountingSort:", round(fin - inicio, 6), "segundos")
