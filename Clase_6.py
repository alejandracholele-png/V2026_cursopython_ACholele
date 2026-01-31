# Una empresa necesita determinar el sueldo liquido que se debe pagar a sus empleados.
# El sueldo líquido se determina a partir del sueldo bruto menos el 21,5% de descuento
# en impuestos. Agregar un bono en base a los siguientes rangos de sueldo:
#  -  inferior a 600 mil el bono es de 20 mil
#  -  entre 600 y 900 mil el bono es de 25 mil
#  -  superior a 900 mil el bono es de 30 mil
# Mostrar el sueldo líquido para una cantidad inicialmente desconocida de empleados.

sueldo_bruto = int(input("Ingrese el sueldo bruto del empleado: "))

if sueldo_bruto < 600000:
    bono = 20000
elif 600000 <= sueldo_bruto <= 900000:
    bono = 25000
else:
    bono = 30000
sueldo1 = sueldo_bruto + bono
impuesto = sueldo1 * 0.215
sueldo_liquido = sueldo1 - impuesto 
print(f"Usted ingresó {sueldo_bruto:,}\nUsted recibirá un bono de {bono:,}\nEl descuento por concepto de impuesto fue {impuesto:,.0f}\nEl sueldo líquido del empleado es: {sueldo_liquido:,.0f}".replace(',', '.'))