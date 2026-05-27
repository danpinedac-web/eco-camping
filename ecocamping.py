print ("gestion de eco-camping 'bosque vivo'")
capacodad-maxima = 15
sitios_ocupados = 0
ejecutadmno = true
while ejecutando:
    print("\n=== MENU DE CONTROL DE RESGISTROS ===")
    print("1.- VER sitios disponibles")
    print("2.-registro de nuevos vehiculos en el sitio(entrada)")
    print("3.- registro de salida de vehiculos(salida)")
    print("4.- estado acutual del camping")
    print("5. salir")
    try:
        opcion = int(input("seleccione una opcion(1-5): "))
        except valueerror:
            print("opcion no valida,por favor seleccione entre 1 y 5")
            continue
            #despliege de opciones
            if opcion ==1:
                disponibles = capacidad_maxima-sitios_ocupadospr    (f"\n[INFO] Sitios libres para recibir vehiculos: {disponibles}")
                elif opcion == 2:
                    sitios_libres = capacidad_maxima - sitios_ocupados
                    if sitios_libres == 0:
                        print("lo se sentimos, no quedan espacios en el camping")
                        else:
                            try:
                                ingreso = int(input("¿cuantos sitios o vehiculos van a ingresar?")  
                                if ingreso <= 0:
                                    print("error: la cantidad de ingreso debe ser mayor a 0")
                                    elif ingreso > sitios_libres:
                                        print(f"solo puede ingresar un maximo de {sitios_libres}sitios") 
                                        else:
                                            sitios_ocupados += ingreso
                                            print(f"ingreso resgitrado, se han ocupado {ingreso} de sitios")
                                            except valueerror:
                                                print ("error: debe ingrsar un numero valido")
                                                else:
                                                    print("opcion fuera de rango")