trabajadores = int(input("Introduzca el numero de trabajadores? "))
hora_referencia = int(input("Introduzca una hora de entrada como referencia (0-23): "))
print()

contador_empleados_puntuales = 0

empleado_salida_pronto = "Nadie"
hora_empleado_salida_pronto = 24

for i in range(trabajadores):
    nombre_empleado = input("Introduzca el nombre del empleado "+ str(i+1) + ": ")

    hora_entrada = int(input("Introduzca su hora de entrada (0-23): "))
    hora_salida = int(input("Introduzca su hora de salida (0-23): "))
        
    if hora_entrada > hora_salida:
        print("Error, la hora de entrada no puede ser mayor que la de salida. Saltando empleado.")
        print()
        continue

    if hora_entrada <= hora_referencia:
        contador_empleados_puntuales += 1
    
    if hora_salida < hora_empleado_salida_pronto:
        hora_empleado_salida_pronto = hora_salida
        empleado_salida_pronto = nombre_empleado
    print()

print("El numero de empleados puntuales es " + str(contador_empleados_puntuales) + 
      " y el empleado que mas temprano ha salido es " + str(empleado_salida_pronto))