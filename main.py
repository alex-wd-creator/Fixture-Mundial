from gestor_fixture import inicializar_fixture, mostrar_partidos, actualizar_resultado

# Anexo: Estructura base de los primeros partidos a cargar (Los alumnos deben usar la lista completa de 104 partidos proporcionada por el docente).
PARTIDOS_BASE = [
    "1|Grupo A - 11/06|México|-|Sudáfrica|-|Pendiente\n",
    "2|Grupo A - 11/06|Corea del Sur|-|UEFA 4|-|Pendiente\n",
    "3|Grupo A - 18/06|UEFA 4|-|Sudáfrica|-|Pendiente\n",
    "4|Grupo A - 18/06|México|-|Corea del Sur|-|Pendiente\n"
]

def main():
    archivo_txt = "fixture.txt"
    
    while True:
        print("\n--- GESTOR DE FIXTURE DEPORTIVO ---")
        print("1. Inicializar Fixture")
        print("2. Ver todos los partidos")
        print("3. Ver solo partidos pendientes")
        print("4. Cargar resultado de un partido")
        print("5. Salir")
        
        op = input("Opción: ")
        
        if op == "1":
            if inicializar_fixture(archivo_txt, PARTIDOS_BASE):
                print("Fixture inicializado correctamente con los partidos base.")
            else:
                print("Error: El fixture ya existe. No se puede sobrescribir con la inicialización.")
                
        elif op == "2":
            try:
                mostrar_partidos(archivo_txt, solo_pendientes=False)
            except FileNotFoundError:
                print("Error: El fixture aún no ha sido inicializado (Opción 1).")
                
        elif op == "3":
            try:
                mostrar_partidos(archivo_txt, solo_pendientes=True)
            except FileNotFoundError:
                 print("Error: El fixture aún no ha sido inicializado.")
                 
        elif op == "4":
            id_partido = input("Ingrese el ID del partido a actualizar: ")
            goles_l = input("Goles del equipo Local: ")
            goles_v = input("Goles del equipo Visitante: ")
            
            try:
                if actualizar_resultado(archivo_txt, id_partido, goles_l, goles_v):
                    print(f"¡Resultado del partido {id_partido} actualizado con éxito!")
                else:
                    print(f"No se encontró un partido con el ID {id_partido}.")
            except FileNotFoundError:
                 print("Error: El fixture aún no ha sido inicializado.")
                 
        elif op == "5":
            print("Cerrando sistema...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()