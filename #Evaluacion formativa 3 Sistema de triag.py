#Evaluacion formativa 3 Sistema de triage y monitoreo de urgencias
# Lista para guardar los pacientes
pacientes = []

while True:
    print("\n1.Reg 2.Riesgo 3.Triage 4.Buscar 5.Edit 6.Alta 7.Ver 8.Salir")
    op = input("Opcion: ")

    # Guardar nuevo paciente con datos basicos
    if op == "1":
        nom = input("Nombre: ").lower()
        edad = int(input("Edad: "))
        ritmo = int(input("Ritmo: "))
        pacientes.append([nom, edad, ritmo, 0, "Pendiente"])
    
    # Calcular riesgo segun el ritmo cardiaco
    elif op == "2":
        nom = input("Nombre: ").lower()
        for p in pacientes:
            if p[0] == nom:
                if p[2] < 60:
                    p[3] = (60 - p[2]) * 1.5
                elif p[2] > 100:
                    p[3] = (p[2] - 100) * 2
                else:
                    p[3] = 0
                print("Riesgo:", p[3])

    # Asignar categoria de triage usando el riesgo
    elif op == "3":
        nom = input("Nombre: ").lower()
        for p in pacientes:
            if p[0] == nom:
                if p[3] == 0:
                    p[4] = "Normal"
                elif p[3] <= 30:
                    p[4] = "Observacion"
                else:
                    p[4] = "Critico"
                print("Triage:", p[4])

    # Buscar si el nombre esta en la lista
    elif op == "4":
        nom = input("Buscar: ").lower()
        for p in pacientes:
            if nom in p[0]: 
                print(p)

    # Modificar el ritmo usando la posicion (indice)
    elif op == "5":
        i = int(input("Posicion: "))
        if i < len(pacientes):
            pacientes[i][2] = int(input("Nuevo ritmo: "))
            pacientes[i][3] = 0
            pacientes[i][4] = "Pendiente"

    # Borrar al paciente de la lista
    elif op == "6":
        nom = input("Alta: ").lower()
        for p in pacientes:
            if p[0] == nom:
                pacientes.remove(p)
                print("Dado de alta")
                break

    # Mostrar todos los pacientes guardados
    elif op == "7":
        for i in range(len(pacientes)): 
            print(i, pacientes[i])

    # Cerrar el programa
    elif op == "8":
        break