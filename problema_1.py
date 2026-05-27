# -------------------------------------------------------------------------
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso en sesiones de clientes
# Paradigma: Programación Estructurada
# -------------------------------------------------------------------------

def clasificar_compromiso(duracion, clics):
    """
    Módulo (función) encargado de aplicar la lógica de negocio para
    determinar el nivel de compromiso basándose en la duración y los clics.
    """
    # Clasificación "Alto": Duración > 180 segundos Y Clics > 8
    if duracion > 180 and clics > 8:
        return "Alto"
    # Clasificación "Bajo": Duración < 60 segundos O Clics < 3
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Clasificación "Medio": Todos los demás casos
    else:
        return "Medio"

def generar_informe_sesiones():
    """
    Función principal que actúa como el módulo de control.
    Define la matriz de datos, procesa cada sesión y genera la salida.
    """
    # Matriz inicial con los datos de las sesiones [ID Cliente, Duración, Eventos Clics]
    # Se incluyen 5 filas cumpliendo el requerimiento mínimo del problema
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Cumple Alto (>180 y >8)
        ["CLI-002", 45,  2],   # Cumple Bajo (<60 o <3)
        ["CLI-003", 120, 5],   # Cumple Medio (Demás casos)
        ["CLI-004", 200, 2],   # Cumple Bajo (Clics < 3, aunque duración sea alta)
        ["CLI-005", 90,  10]   # Cumple Medio (Demás casos)
    ]
    
    # Encabezado estético del informe solicitado
    print("=" * 45)
    print("INFORME DE EVALUACIÓN DE COMPROMISO DE CLIENTES")
    print("=" * 45)
    print(f"{'ID Cliente':<15}{'Clasificación Final':<20}")
    print("-" * 45)
    
    # Recorrido de la matriz (Estructura repetitiva)
    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        
        # Llamado al módulo de lógica de negocio para obtener la clasificación
        clasificacion = clasificar_compromiso(duracion, clics)
        
        # Salida de datos en formato de lista formateada
        print(f"{id_cliente:<15}{clasificacion:<20}")
        
    print("=" * 45)

# Bloque principal para ejecutar la solución
if __name__ == "__main__":
    generar_informe_sesiones()