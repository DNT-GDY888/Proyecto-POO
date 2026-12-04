# ============================================
# PROYECTO UNIDAD I - PROGRAMACIÓN III
# Estudiante: Aron Salazar
# Cédula: V-31.993.277
# Enunciado: #4
# ============================================

# Configura aquí los últimos 2 dígitos de tu cédula:
ULTIMOS_DOS_CEDULA = 77 # <-- Cambia este número por los últimos 2 dígitos de tu cédula
PRIORIDAD_MAXIMA = (ULTIMOS_DOS_CEDULA % 5) + 1


# Definición de Clases
class Tarea:
    def __init__(self, descripcion, prioridad, fecha, completada=False):
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.fecha = fecha
        self.completada = completada  # bool

    def marcar_completada(self):
        self.completada = True

    def coincide_prioridad(self, prioridad_buscada):
        return self.prioridad == prioridad_buscada


# Funciones
def contar_estados(lista_tareas):
    completadas = 0
    pendientes = 0
    for t in lista_tareas:
        if t.completada:
            completadas += 1
        else:
            pendientes += 1
    porcentaje_avance = (completadas / len(lista_tareas) * 100) if len(lista_tareas) > 0 else 0.0
    return completadas, pendientes, porcentaje_avance


def listar_tareas(lista_tareas, solo_pendientes=False, prioridad_filtro=None):
    if not lista_tareas:
        print("No hay tareas registradas.")
        return

    for idx, t in enumerate(lista_tareas, start=1):
        if solo_pendientes and t.completada:
            continue
        if prioridad_filtro is not None and not t.coincide_prioridad(prioridad_filtro):
            continue

        estado = "Completada" if t.completada else "Pendiente"
        print(f"{idx}. [{estado}] {t.descripcion} | Prioridad: {t.prioridad} | Fecha: {t.fecha}")


# Programa Principal
if __name__ == "__main__":
    tareas = []
    historial_acciones = []
    activo = True

    while activo:
        print("\n--- GESTOR DE TAREAS ---")
        print("1. Agregar tarea")
        print("2. Completar tarea")
        print("3. Mostrar pendientes")
        print("4. Mostrar por prioridad")
        print("5. Ver resumen y salir")
        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "1":
            desc = input("Descripción: ").strip()
            fecha = input("Fecha (ej. 10/12/2026): ").strip()
            prio_texto = input(f"Prioridad (1 a {PRIORIDAD_MAXIMA}): ").strip()

            if prio_texto.isdigit():
                prio = int(prio_texto)
                if 1 <= prio <= PRIORIDAD_MAXIMA and desc != "":
                    nueva = Tarea(desc, prio, fecha)
                    tareas.append(nueva)
                    historial_acciones.append(f"Agregada: {desc}")
                    print("Tarea guardada.")
                else:
                    print(f"Datos inválidos. La prioridad debe estar entre 1 y {PRIORIDAD_MAXIMA}.")
            else:
                print("Debes ingresar un número entero para la prioridad.")

        elif opcion == "2":
            listar_tareas(tareas, solo_pendientes=True)
            num_texto = input("Número de tarea a completar: ").strip()
            if num_texto.isdigit():
                indice = int(num_texto) - 1
                if 0 <= indice < len(tareas):
                    tareas[indice].marcar_completada()
                    historial_acciones.append(f"Completada: {tareas[indice].descripcion}")
                    print("Tarea marcada como completada.")
                else:
                    print("Número fuera de rango.")
            else:
                print("Entrada no válida.")

        elif opcion == "3":
            listar_tareas(tareas, solo_pendientes=True)

        elif opcion == "4":
            p_texto = input(f"Prioridad a filtrar (1 a {PRIORIDAD_MAXIMA}): ").strip()
            if p_texto.isdigit():
                p_val = int(p_texto)
                if 1 <= p_val <= PRIORIDAD_MAXIMA:
                    listar_tareas(tareas, prioridad_filtro=p_val)
                else:
                    print("Prioridad fuera del rango permitido.")
            else:
                print("Ingresa un número válido.")

        elif opcion == "5":
            comp, pend, avance = contar_estados(tareas)
            print(f"\nCompletadas: {comp} | Pendientes: {pend} | Avance: {avance:.1f}%")
            print(f"Total de acciones registradas en historial: {len(historial_acciones)}")
            activo = False

        else:
            print("Opción no válida. Intenta de nuevo.")
