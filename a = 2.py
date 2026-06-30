import random

def simulador_vehiculo():
    try:
        distancia = int(input("Ingrese la distancia al obstáculo (en metros): "))
    except ValueError:
        print("¡Error! Ingresa un número válido.")
        return

    velocidad = random.randint(10, 120)

    if distancia <= 20 and velocidad > 60:
        accion = "FRENADO DE EMERGENCIA"
    elif 21 <= distancia <= 50:
        accion = "DESACELERACIÓN PREVENTIVA"
    else:
        accion = "MANTENER CURSO NORMAL"

    
    print("\n======================================")
    print("REPORTE DEL VEHÍCULO AUTÓNOMO")
    print("======================================")
    print(f"Distancia ingresada: {distancia} metros")
    print(f"Velocidad simulada:  {velocidad} km/h")
    print(f"Acción del sistema:  {accion}")
    print("======================================\n")

def menu_principal():
    while True:
        print("--- SISTEMA DE CONTROL AUTOMOTRIZ ---")
        print("1. Ejecutar prueba de frenado")
        print("2. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            simulador_vehiculo()
        elif opcion == "2":
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

if __name__ == "__main__":
    menu_principal()
    