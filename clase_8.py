# Ejercicio de tarea:

# Determinar el promedio de las N notas de un estudiante. Las notas deben almacenarse
# en una lista y el programa debe soportar las operaciones: agregar nota, quitar notas,
# mostrar notas y mostrar promedio

# Menú de operaciones
# 1 - Agregar nota
# 2 - Quitar nota
# 3 - Mostrar notas
# 4 - Mostrar promedio
# 5 - Terminar

notas = []
def mostrar_menu():
    print("\nMenú de operaciones:")
    print("1 - Agregar nota")
    print("2 - Quitar nota")
    print("3 - Mostrar notas")
    print("4 - Mostrar promedio")
    print("5 - Terminar")

def agregar_nota(notas):
    try:
        nota = float(input("Ingrese la nota a agregar: "))
        if nota<1.0 or nota>7.0:
            print("Nota inválida. Debe estar entre 1.0 y 7.0.")
        else:
            notas.append(nota)
            print(f"Nota {nota} agregada.")
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número válido.")

def quitar_nota(notas):
    if len(notas) == 0:
        print("No hay notas para quitar.")
        return
    print("Notas actuales:")
    for i, n in enumerate(notas):
        print(f"  {i} -> {n}")
    try:
        indice = int(input("Ingrese el índice de la nota a quitar: "))
        if 0 <= indice < len(notas):
            nota_eliminada = notas.pop(indice)
            print(f"Nota {nota_eliminada} eliminada.")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número válido.") 
    
def mostrar_notas(notas):
    if len(notas) == 0:
        print("No hay notas para mostrar.")
    else:
        print("Notas actuales:")
        for i, n in enumerate(notas):
            print(f"{i}:{n}")

def mostrar_promedio(notas):
    if len(notas) == 0:
        print("No hay notas para calcular el promedio.")
    else:
        promedio = sum(notas) / len(notas)
        print(f"El promedio de las notas es: {promedio:.2f}")
        
def main():
    notas = []
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ")
        if opcion == '1':
            agregar_nota(notas)
        elif opcion == '2':
            quitar_nota(notas)
        elif opcion == '3':
            mostrar_notas(notas)
        elif opcion == '4':
            mostrar_promedio(notas)
        elif opcion == '5':
            print("Terminando el programa.")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")
            
#Ejecutar el programa
if __name__ == "__main__":
    main()
    