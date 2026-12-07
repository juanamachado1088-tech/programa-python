# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas semanales y clasificación de jornada laboral


def analizar_recurso(registro_recurso):
    """Calcula la suma total de horas semanales de un recurso y clasifica su jornada laboral."""
    # Inicializamos el acumulador de horas en 0
    total_horas = 0

    # Recorremos desde el índice 1 hasta el 5 (Lunes a Viernes)
    for i in range(1, len(registro_recurso)):
        total_horas += registro_recurso[i]

    # Lógica de negocio: clasificar jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion
def main():
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo = [
        ["Carlos Gómez", 8, 8, 9, 8, 9],  # Total: 42 -> Sobretiempo
        ["Laura Martínez", 8, 8, 8, 8, 8],  # Total: 40 -> Horario estándar
        ["Andrés Rojas", 7, 8, 7, 8, 6],  # Total: 36 -> Horario estándar
        ["Sofía Herrera", 9, 9, 8, 9, 8],  # Total: 43 -> Sobretiempo
    ]

    print("=" * 65)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y JORNADA LABORAL")
    print("=" * 65)

    # Estructura repetitiva para procesar cada fila (recurso) de la matriz
    for recurso in equipo:
        nombre = recurso[0]
        total_horas, jornada = analizar_recurso(recurso)

        print(f"Recurso: {nombre}")
        print(f"  - Total de horas semanales: {total_horas} horas")
        print(f"  - Clasificación de jornada: {jornada}")
        print("-" * 65)


# Punto de entrada del programa
if __name__ == "__main__":
    main()