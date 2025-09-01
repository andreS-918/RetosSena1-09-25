print("Ingrese la cantidad de pacientes")
n = int(input())

hombres_baja = 0
hombres_alta = 0
hombres_normal = 0
mujeres_baja = 0
mujeres_alta = 0
mujeres_normal = 0

for i in range (n) :
     print("Ingrese su genero (M para masculino, F para femenino)")
     genero = input()
     print("Ingrese su nivel de hemoglobina")
     hemoglobina = float(input())

     while genero != "M" and genero != "F":
      print("Ingrese su genero")
      genero = input()
     if genero == "M":  
        if hemoglobina < 12.2:
         hombres_baja +=1 
        elif hemoglobina <= 16.6:
            hombres_normal +=1
        else:
            hombres_alta +=1

     elif genero == "F":  
        if hemoglobina < 12.6:
         mujeres_baja +=1
        elif hemoglobina <= 15:
         mujeres_normal +=1
        else:
         mujeres_alta +=1
print(hombres_alta,hombres_baja,hombres_normal,mujeres_alta,mujeres_baja,mujeres_normal)     