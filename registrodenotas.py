# Registro y control academico
# 1. Registrar Estudiante
# 2. Salir

# Registro de Notas
# 1. Registrar nota proyecto
# 2. Registrar nota de examenes
# 3. Registrar Nota de Actividad
# 4. Devolverse al Menu Principal

# Estadisticas
# 1. Listar notas de un estudiante
# 2. Mostrar el promedio academico del grupo
# 3. Listar los estudiantes que perdieron el skill
# 4. Listar estudiantes con una calificacion alta
# 5. Devolverse al menu Principal

##  Proyecto: 60%  Examen: 25%  Actividades: 15%

import os
from pprint import pprint 

#diseño menu
menuPrincipal = "Digite la opcion que necesita\n 1. Registro y Control Academico\n 2. Registro de Notas\n 3. Estadisticas\n 4. Salir\n :"

# Diseño Registro y Control Academico 

# Diseño Diccionario atributos

estudiantes = {}
notaPorcentajes = { "proyecto":0.60, "examen":0.25, "actividad":0.15}


# Funcionamiento programa
def registrar_estudiante(nombre) -> str:
    if nombre not in estudiantes:
        estudiantes[nombre] = {"notaProyecto": 0, "notaExamen": 0, "notaActividad": 0}
        print (f"El estudiante {nombre} fue registrado con exito!")
    else:
        print ("Este estudiante ya existe! Vuelve a intentar")

def registrar_nota(nombre, tipo, nota):
    if nombre in estudiantes:
        if tipo in estudiantes[nombre]:
            estudiantes[nombre][tipo] = nota
            print (f"Nota de {tipo} registrada para {nombre}")
        else:
            print ("Tipo de nota no valido...")
    else:
        print ("Este estudiante no esta registrado...")

def calcular_nota_final(nombre):
    if nombre in estudiantes:
        notas = estudiantes[nombre]
        notaFinal = (notas["notaProyecto"] * notaPorcentajes["proyecto"] +
                     notas["notaExamen"] * notaPorcentajes["examen"] +
                     notas["notaActividad"] * notaPorcentajes["actividad"])
        return notaFinal
    else:
        None

def promedio_grupo():
    if not estudiantes:
        return 0
    total = sum(calcular_nota_final(nombre) for nombre in estudiantes)
    return total / len(estudiantes)

def listar_notas(nombre):
    if nombre in estudiantes:
        print (f"Las notas de {nombre} son: {estudiantes[nombre]}")
    else:
        print ("El estudiante no se encuentra registrado...")

def listar_estudiantes_reprobados():
    print("Estudiantes con nota final menor a 65:")
    for nombre in estudiantes:
        nota_final = calcular_nota_final(nombre)
        if nota_final < 65:
            print (f"{nombre}: {nota_final:.2f}")

def listar_calificaciones_altas():
    print("Estudiantes con calificacion mayor a 85:")
    for nombre in estudiantes:
        nota_final = calcular_nota_final(nombre)
        if nota_final > 85:
            print (f"{nombre}: {nota_final:.2f}")



os.system("cls" if os.name == "nt" else "clear" )
iniciar = bool(input("Bienvenido al programa de control academico, para iniciar ingrese (si) para SALIR presione (Enter): "))

while True:
    os.system("cls" if os.name == "nt" else "clear" )
    opcionMenuPrincipal = (input(menuPrincipal))
    match opcionMenuPrincipal:
        case "1": # Registro y Control Academico 
            while True:
                os.system("cls" if os.name == "nt" else "clear" )
                print ("Registro y Control Academico")
                funciones = input("Ingrese la funcion que necesita\n 1. Registrar Estudiante\n 2. Salir\n :")
                match funciones:
                    case "1":
                        while True:
                            os.system("cls" if os.name == "nt" else "clear" )
                            nombre = input("Ingrese el nombre del estudiante a registrar: ")
                            registrar_estudiante(nombre)
                            registrarDenuevo = bool(input("Desea registrar otro estudiante? Si(si) Salir(Enter): "))
                            if registrarDenuevo == True:
                                continue
                            elif registrarDenuevo == False:
                                break
                    case "2":
                        break

        case "2": # Registro de Notas
            os.system("cls" if os.name == "nt" else "clear" )
            print ("Registro de Notas")
            
            nombre = input("Ingrese el nombre del estudiante del cual desea ingresar/modificar notas: ")
            if nombre in estudiantes:
                pass
            if nombre not in estudiantes:
                print ("Ese estudiante no esta registrado...")
                continue
            while True:
                os.system("cls" if os.name == "nt" else "clear" )
                opcion = input(f"REGISTRANDO A ESTUDIANTE {nombre} Ingrese la funcion que necesita\n 1. Registrar nota PROYECTO\n 2. Registrar nota de EXAMEN\n 3. Registrar nota de ACTIVIDAD\n 4. Volver al Menu Principal\n :")
                match opcion:
                    case "1": # Registrar nota proyecto
                        while True:
                            os.system("cls" if os.name == "nt" else "clear" )
                            tipo = "notaProyecto"
                            nota = float(input(f"Ingrese la nota del estudiante {nombre} para PROYECTO: "))
                            registrar_nota(nombre, tipo, nota)
                            salir = bool(input("Presione ENTER para volver: "))
                            if salir == False:
                                break
                            else:
                                break
                    case "2": # Registrar nota Examen
                        while True:
                            os.system("cls" if os.name == "nt" else "clear" )
                            tipo = "notaExamen"
                            nota = float(input(f"Ingrese la nota del estudiante {nombre} para EXAMEN: "))
                            registrar_nota(nombre, tipo, nota)
                            salir = bool(input("Presione ENTER para volver: "))
                            if salir == False:
                                break
                            else:
                                break
                    case "3": # Registrar nota de Actividad
                        while True:
                            os.system("cls" if os.name == "nt" else "clear" )
                            tipo = "notaActividad"
                            nota = float(input(f"Ingrese la nota del estudiante {nombre} para ACTIVIDAD: "))
                            registrar_nota(nombre, tipo, nota)
                            salir = bool(input("Presione ENTER para volver: "))
                            if salir == False:
                                break
                            else:
                                break
                    case "4": # Salir
                        break
        case "3": # Estadisticas
            os.system("cls" if os.name == "nt" else "clear" )
            print ("Estadisticas")
            opcion = input("""Ingrese la opcion que desea consultar
  1. Listar notas de un Estudiante
  2. Mostrar Promedio Academico del Grupo
  3. Listar Estudiantes que perdieron el skill
  4. Listar Estudiantes con una Calificacion Alta
  5. Volver al Menu Principal
  : """)
            match opcion:
                case "1": # Consultar notas de determinado estudiante
                    while True:
                        os.system("cls" if os.name == "nt" else "clear" )
                        nombre = str(input("Ingrese el nombre del estudiante del cual desea consultar notas: "))
                        if nombre in estudiantes:
                            pass
                        if nombre not in estudiantes:
                            os.system("cls" if os.name == "nt" else "clear" )
                            print(f"El estudiante {nombre} no esta registrado...")
                            salir = bool(input("Si desea salir y volver al menu presione ENTER, si desea volver a ingresar el nombre escriba (si): "))
                            if salir == True:
                                continue
                            elif salir == False:
                                break
                        
                        listar_notas(nombre)
                        salir = bool(input("Presione ENTER para volver: "))
                        if salir == False:
                            break
                        else:
                            break
                case "2": # Mostrar promedio de grupo
                    while True:
                        os.system("cls" if os.name == "nt" else "clear" )
                        print(f"El promedio del grupo con {len(estudiantes)}estudiantes es: {promedio_grupo}")
                        salir = bool(input("Presione ENTER para volver: "))
                        if salir == False:
                            break
                        else:
                            break
                case "3": # Listar Calificaciones menores a 65
                    while True:
                        os.system("cls" if os.name == "nt" else "clear" )
                        print (listar_estudiantes_reprobados())
                        salir = bool(input("Presione ENTER para volver: "))
                        if salir == False:
                            break
                        else:
                            break
                case "4": # Listar Calificaciones mayores a 85
                    while True:
                        os.system("cls" if os.name == "nt" else "clear" )
                        print (listar_calificaciones_altas())
                        salir = bool(input("Presione ENTER para volver: "))
                        if salir == False:
                            break
                        else:
                            break
                case "5": # Salir
                    break
else: 
    print ("Gracias por usar el programa...")
    

# Estadisticas
# 1. Listar notas de un estudiante
# 2. Mostrar el promedio academico del grupo
# 3. Listar los estudiantes que perdieron el skill
# 4. Listar estudiantes con una calificacion alta
# 5. Devolverse al menu Principal
 
                    


