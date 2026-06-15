def inicializar_fixture(archivo, lista_partidos):
    # Abrimos en modo exclusivo para evitar pisar un archivo existente
    try:
        with open(archivo, "x", encoding="utf-8") as f:
            f.writelines(lista_partidos)
        return True
    except FileExistsError:
        return False

def mostrar_partidos(archivo, solo_pendientes=False):
    # Leemos el historial completo en modo lectura
    with open(archivo, "r", encoding="utf-8") as f:
        lineas = f.readlines()
        
    print(f"\n{'ID':<4} | {'FASE/FECHA':<18} | {'LOCAL':<16} | {'GL':<3} | {'VISITANTE':<16} | {'GV':<3} | {'ESTADO'}")
    print("-" * 90)
    
    for linea in lineas:
        # Usamos strip() para quitar el salto de línea y separamos por el delimitador
        datos = linea.strip().split('|')
        
        # Filtramos si el usuario solo quiere ver los pendientes
        if solo_pendientes and datos[6] != "Pendiente":
            continue 
            
        print(f"{datos[0]:<4} | {datos[1]:<18} | {datos[2]:<16} | {datos[3]:<3} | {datos[4]:<16} | {datos[5]:<3} | {datos[6]}")

def actualizar_resultado(archivo, id_buscado, goles_l, goles_v):
    # 1. Leer todas las líneas existentes a la memoria
    with open(archivo, "r", encoding="utf-8") as f:
        lineas = f.readlines()
        
    encontrado = False
    # 2. Modificar la línea correspondiente
    for i in range(len(lineas)):
        datos = lineas[i].strip().split('|')
        if datos[0] == str(id_buscado):
            # Reemplazamos los guiones por los goles y cambiamos el estado
            datos[3] = str(goles_l)
            datos[5] = str(goles_v)
            datos[6] = "Jugado"
            
            # Volvemos a unir la cadena y agregamos el salto de línea
            lineas[i] = "|".join(datos) + "\n"
            encontrado = True
            break
            
    # 3. Sobrescribir el archivo completo con el modo 'w'
    if encontrado:
        with open(archivo, "w", encoding="utf-8") as f:
            f.writelines(lineas)
        return True
    return False