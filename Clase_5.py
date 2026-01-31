# Escriba un programa con Python que permita el ingreso de 3 notas de un estudiante
# y determine el promedio (media aritmética) final. Si el promedio es mayor o igual
# a 4,0 muestre el mensaje "Aprobado!", en caso contrario "Reprobado".

# Ejercicio 2

# Modifique el programa anterior de manera que se muestre el mensaje "Va a exámen"
# si el promedio se encuentra entre 4,0 y 5,0
nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))
promedio = (nota1 + nota2 + nota3) / 3
round(promedio, 2)
if promedio >= 6.0:
    print(f"El promedio es: {promedio:.1f}, Aprobado!")
elif promedio >= 4.0:
    print(f"El promedio es: {promedio:.1f}, Va a exámen")
else:
    print(f"El promedio es: {promedio:.1f}, Reprobado")
    