#Tarea: Construye un programa que permita convertir de una temperatura en grados Celsius a grados Fahrenheit. Deberás investigar la fórmula adecuada y convertir tipos donde corresponde.
# input, sirve para que el usiario ingrese valores. 
#"INT" entiende el valor como un número ENTERO, entonces si quiere pedir un numero lo haría como int(type("la variable"))
#"FLOAT" entiende los valores con decimales
#string pARA TEXTOS
#Fecha para fechas

celsius = float(input("Ingrese la cantidad de grados celsius: "))
Farenheit = float((celsius * 9/5) + 32)
print(f"La cantidad de grados Fahrenheit es: {Farenheit}")
