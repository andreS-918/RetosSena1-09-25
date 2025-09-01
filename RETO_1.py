print("Ingrese su genero (M para masculino, F para femenino)")
genero = input()

print("Ingrese su nivel de hemoglobina")
hemoglobina = float(input())

if genero == "M":  
    if hemoglobina < 12.2:
        print("Sus niveles de hemoglobina son bajos")
    elif hemoglobina <= 16.6:
        print("Sus niveles de hemoglobina son normales")
    else:
        print("Sus niveles de hemoglobina son altos")

elif genero == "F":  
    if hemoglobina < 12.6:
        print("Sus niveles de hemoglobina son bajos")
    elif hemoglobina <= 15:
        print("Sus niveles de hemoglobina son normales")
    else:
        print("Sus niveles de hemoglobina son altos")

else:
    print("No es posible generar la alerta")