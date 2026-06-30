import json
import os
import random
import time
import shutil
from datetime import datetime
from collections import Counter

# ========== CONFIGURACIÓN ==========
AREAS = {
    "matematicas": {"emoji": "🔢", "nombre": "Matemáticas", "activo": True},
    "lenguaje": {"emoji": "📚", "nombre": "Lenguaje", "activo": True},
    "ciencias": {"emoji": "🔬", "nombre": "Ciencias Naturales", "activo": True},
    "sociales": {"emoji": "🌎", "nombre": "Ciencias Sociales", "activo": True},
    "ingles": {"emoji": "🇬🇧", "nombre": "Inglés", "activo": True},
    "arte": {"emoji": "🎨", "nombre": "Arte y Cultura", "activo": False},
    "educacion_fisica": {"emoji": "⚽", "nombre": "Educación Física", "activo": False}
}

DIFICULTADES = ["facil", "medio", "dificil", "experto"]
TIPOS_RESPUESTA = ["numero", "texto", "seleccion"]

# ========== GESTIÓN DE ARCHIVOS ==========
def cargar_datos():
    """Carga todos los datos del sistema"""
    if not os.path.exists("data"):
        os.makedirs("data")
        os.makedirs("data/backups")
    
    # Problemas
    if os.path.exists("data/problemas.json"):
        with open("data/problemas.json", "r", encoding="utf-8") as f:
            problemas = json.load(f)
    else:
        problemas = {area: [] for area in AREAS.keys()}
        guardar_problemas(problemas)
    
    # Alumnos
    if os.path.exists("data/alumnos.json"):
        with open("data/alumnos.json", "r", encoding="utf-8") as f:
            alumnos = json.load(f)
    else:
        alumnos = {}
        guardar_alumnos(alumnos)
    
    # Clases/Grados
    if os.path.exists("data/clases.json"):
        with open("data/clases.json", "r", encoding="utf-8") as f:
            clases = json.load(f)
    else:
        clases = {}
        guardar_clases(clases)
    
    # Configuración del sistema
    if os.path.exists("data/config.json"):
        with open("data/config.json", "r", encoding="utf-8") as f:
            config = json.load(f)
    else:
        config = {
            "puntos_por_acierto": 10,
            "puntos_por_racha": 5,
            "niveles": {
                "1": {"min_puntos": 0, "nombre": "Principiante"},
                "2": {"min_puntos": 50, "nombre": "Aprendiz"},
                "3": {"min_puntos": 150, "nombre": "Explorador"},
                "4": {"min_puntos": 300, "nombre": "Maestro"},
                "5": {"min_puntos": 500, "nombre": "Genio"}
            },
            "medallas": {
                "100%": {"nombre": "🏅 Perfecto", "condicion": "100% en una partida"},
                "racha_5": {"nombre": "🔥 Racha de 5", "condicion": "5 aciertos seguidos"},
                "experto_area": {"nombre": "🎓 Experto", "condicion": "80% en un área"}
            }
        }
        guardar_config(config)
    
    # Ranking
    if os.path.exists("data/ranking.json"):
        with open("data/ranking.json", "r", encoding="utf-8") as f:
            ranking = json.load(f)
    else:
        ranking = {"puntaje_total": {}, "medallas": {}, "niveles": {}, "areas": {}}
        guardar_ranking(ranking)
    
    return problemas, alumnos, clases, config, ranking

# ========== FUNCIONES DE GUARDADO ==========
def guardar_problemas(problemas):
    with open("data/problemas.json", "w", encoding="utf-8") as f:
        json.dump(problemas, f, indent=2, ensure_ascii=False)

def guardar_alumnos(alumnos):
    with open("data/alumnos.json", "w", encoding="utf-8") as f:
        json.dump(alumnos, f, indent=2, ensure_ascii=False)

def guardar_clases(clases):
    with open("data/clases.json", "w", encoding="utf-8") as f:
        json.dump(clases, f, indent=2, ensure_ascii=False)

def guardar_config(config):
    with open("data/config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

def guardar_ranking(ranking):
    with open("data/ranking.json", "w", encoding="utf-8") as f:
        json.dump(ranking, f, indent=2, ensure_ascii=False)

def crear_backup():
    """Crea un backup de todos los datos"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = f"data/backups/backup_{timestamp}"
    os.makedirs(backup_dir)
    
    for archivo in ["problemas.json", "alumnos.json", "clases.json", "config.json", "ranking.json"]:
        if os.path.exists(f"data/{archivo}"):
            shutil.copy2(f"data/{archivo}", f"{backup_dir}/{archivo}")
    
    print(f"✅ Backup creado en: {backup_dir}")
    return backup_dir

# ========== MENÚ PRINCIPAL DEL ADMINISTRADOR ==========
def menu_admin(problemas, alumnos, clases, config, ranking):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=" * 70)
        print("   👨‍🏫 PANEL DE ADMINISTRACIÓN COMPLETA - INSTITUCIÓN")
        print("=" * 70)
        print("\n📊 ESTADÍSTICAS RÁPIDAS:")
        total_alumnos = len(alumnos)
        total_problemas = sum(len(p) for p in problemas.values())
        total_clases = len(clases)
        print(f"   👨‍🎓 Alumnos: {total_alumnos} | 📚 Problemas: {total_problemas} | 🏫 Clases: {total_clases}")
        
        print("\n" + "=" * 70)
        print("📚 GESTIÓN DE PROBLEMAS:")
        print("   1. 📝 Crear problema")
        print("   2. ✏️ Editar problema")
        print("   3. 🗑️ Eliminar problema")
        print("   4. 📋 Ver problemas")
        print("   5. 📤 Importar problemas (CSV)")
        print("   6. 📥 Exportar problemas (CSV)")
        print("   7. 🔄 Duplicar problema")
        
        print("\n👨‍🎓 GESTIÓN DE ALUMNOS:")
        print("   8. 👀 Ver todos los alumnos")
        print("   9. ✏️ Editar alumno")
        print("   10. 🔄 Resetear progreso de alumno")
        print("   11. 🗑️ Eliminar alumno")
        
        print("\n🏫 GESTIÓN DE CLASES:")
        print("   12. ➕ Crear clase/grado")
        print("   13. ✏️ Editar clase")
        print("   14. 👥 Asignar alumnos a clase")
        print("   15. 📚 Asignar problemas a clase")
        print("   16. 🗑️ Eliminar clase")
        
        print("\n⚙️ CONFIGURACIÓN DEL SISTEMA:")
        print("   17. 🎮 Configurar gamificación")
        print("   18. 🏷️ Gestionar áreas")
        print("   19. 💾 Crear backup")
        print("   20. 📊 Reportes avanzados")
        print("   21. 🔙 Volver al menú principal")
        
        opcion = input("\n👉 Elige una opción: ")
        
        if opcion == "1":
            crear_problema(problemas)
        elif opcion == "2":
            editar_problema(problemas)
        elif opcion == "3":
            eliminar_problema(problemas)
        elif opcion == "4":
            ver_problemas_admin(problemas)
        elif opcion == "5":
            importar_problemas(problemas)
        elif opcion == "6":
            exportar_problemas(problemas)
        elif opcion == "7":
            duplicar_problema(problemas)
        elif opcion == "8":
            ver_alumnos_admin(alumnos)
        elif opcion == "9":
            editar_alumno(alumnos, ranking)
        elif opcion == "10":
            resetear_alumno(alumnos, ranking)
        elif opcion == "11":
            eliminar_alumno(alumnos, ranking)
        elif opcion == "12":
            crear_clase(clases)
        elif opcion == "13":
            editar_clase(clases)
        elif opcion == "14":
            asignar_alumnos_clase(clases, alumnos)
        elif opcion == "15":
            asignar_problemas_clase(clases, problemas)
        elif opcion == "16":
            eliminar_clase(clases)
        elif opcion == "17":
            configurar_gamificacion(config)
        elif opcion == "18":
            gestionar_areas(config)
        elif opcion == "19":
            crear_backup()
            input("Presiona Enter para continuar...")
        elif opcion == "20":
            reportes_avanzados(problemas, alumnos, clases, ranking)
        elif opcion == "21":
            guardar_problemas(problemas)
            guardar_alumnos(alumnos)
            guardar_clases(clases)
            guardar_config(config)
            guardar_ranking(ranking)
            break
        else:
            print("⚠️ Opción no válida")
            time.sleep(1)

# ========== FUNCIONES DE GESTIÓN DE PROBLEMAS ==========
def crear_problema(problemas):
    print("\n" + "=" * 50)
    print("   📝 CREAR NUEVO PROBLEMA")
    print("=" * 50)
    
    # Seleccionar área
    print("\n📚 Áreas disponibles:")
    lista_areas = list(AREAS.keys())
    for i, clave in enumerate(lista_areas, 1):
        estado = "✅" if AREAS[clave]["activo"] else "❌"
        print(f"   {i}. {AREAS[clave]['emoji']} {AREAS[clave]['nombre']} {estado}")
    
    try:
        idx = int(input("\n🔢 Elige el número del área: ")) - 1
        if 0 <= idx < len(lista_areas):
            area = lista_areas[idx]
        else:
            print("❌ Opción no válida")
            return
    except:
        print("❌ Debes ingresar un número")
        return
    
    if not AREAS[area]["activo"]:
        print("⚠️ Esta área está desactivada. Actívala primero en configuración.")
        time.sleep(1)
        return
    
    # Datos del problema
    titulo = input("📌 Título: ")
    enunciado = input("📝 Enunciado: ")
    
    # Tipo de respuesta
    print("\n📝 Tipo de respuesta:")
    for i, tipo in enumerate(TIPOS_RESPUESTA, 1):
        print(f"   {i}. {tipo}")
    
    try:
        tipo_idx = int(input("Elige el tipo (1-3): ")) - 1
        tipo_respuesta = TIPOS_RESPUESTA[tipo_idx] if 0 <= tipo_idx < len(TIPOS_RESPUESTA) else "texto"
    except:
        tipo_respuesta = "texto"
    
    # Respuesta correcta según tipo
    if tipo_respuesta == "seleccion":
        print("\n🔹 Opciones (escribe 4 opciones):")
        opciones = []
        for i in range(4):
            op = input(f"Opción {i+1}: ")
            opciones.append(op)
        correcta = input("🔑 Opción correcta (escribe el texto exacto): ")
        respuesta = {"tipo": "seleccion", "opciones": opciones, "correcta": correcta}
    elif tipo_respuesta == "numero":
        correcta = input("🔑 Respuesta numérica correcta: ")
        while not correcta.replace('-', '').isdigit():
            correcta = input("Debe ser un número: ")
        respuesta = {"tipo": "numero", "correcta": int(correcta)}
    else:
        correcta = input("🔑 Respuesta textual correcta: ")
        respuesta = {"tipo": "texto", "correcta": correcta.lower().strip()}
    
    # Dificultad
    print("\n📊 Dificultad:")
    for i, diff in enumerate(DIFICULTADES, 1):
        print(f"   {i}. {diff}")
    try:
        diff_idx = int(input("Elige (1-4): ")) - 1
        dificultad = DIFICULTADES[diff_idx] if 0 <= diff_idx < len(DIFICULTADES) else "medio"
    except:
        dificultad = "medio"
    
    # Puntos extra
    puntos_extra = input("⭐ Puntos extra (opcional, presiona Enter para 0): ")
    puntos_extra = int(puntos_extra) if puntos_extra.isdigit() else 0
    
    # Guardar
    problema = {
        "id": len(problemas[area]) + 1,
        "titulo": titulo,
        "enunciado": enunciado,
        "respuesta": respuesta,
        "dificultad": dificultad,
        "puntos_extra": puntos_extra,
        "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "ultima_modificacion": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "veces_usado": 0,
        "aciertos": 0,
        "fallos": 0,
        "activo": True,
        "etiquetas": []
    }
    
    # Etiquetas opcionales
    etiquetas = input("🏷️ Etiquetas (separadas por coma, opcional): ")
    if etiquetas:
        problema["etiquetas"] = [e.strip() for e in etiquetas.split(",")]
    
    problemas[area].append(problema)
    guardar_problemas(problemas)
    
    print(f"\n✅ ¡Problema creado exitosamente en {AREAS[area]['nombre']}!")
    print(f"   ID: {problema['id']}")
    time.sleep(1.5)

def editar_problema(problemas):
    print("\n" + "=" * 50)
    print("   ✏️ EDITAR PROBLEMA")
    print("=" * 50)
    
    area = seleccionar_area(problemas)
    if not area:
        return
    
    # Mostrar problemas del área
    print(f"\n📚 Problemas en {AREAS[area]['nombre']}:")
    for p in problemas[area]:
        print(f"   ID {p['id']}: {p['titulo'][:40]}... ({p['dificultad']})")
    
    try:
        id_problema = int(input("\n🔢 ID del problema a editar: "))
        problema = next((p for p in problemas[area] if p['id'] == id_problema), None)
        if not problema:
            print("❌ Problema no encontrado")
            time.sleep(1)
            return
    except:
        print("❌ ID inválido")
        time.sleep(1)
        return
    
    print(f"\n📝 Editando: {problema['titulo']}")
    print("Deja en blanco para mantener el valor actual.\n")
    
    # Editar campos
    nuevo_titulo = input(f"Título [{problema['titulo']}]: ")
    if nuevo_titulo:
        problema['titulo'] = nuevo_titulo
    
    nuevo_enunciado = input(f"Enunciado [{problema['enunciado'][:30]}...]: ")
    if nuevo_enunciado:
        problema['enunciado'] = nuevo_enunciado
    
    nueva_dificultad = input(f"Dificultad [{problema['dificultad']}]: ")
    if nueva_dificultad in DIFICULTADES:
        problema['dificultad'] = nueva_dificultad
    
    # Editar respuesta según tipo
    if problema['respuesta']['tipo'] == "numero":
        nueva_respuesta = input(f"Respuesta correcta [{problema['respuesta']['correcta']}]: ")
        if nueva_respuesta:
            problema['respuesta']['correcta'] = int(nueva_respuesta)
    elif problema['respuesta']['tipo'] == "texto":
        nueva_respuesta = input(f"Respuesta correcta [{problema['respuesta']['correcta']}]: ")
        if nueva_respuesta:
            problema['respuesta']['correcta'] = nueva_respuesta.lower().strip()
    else:  # seleccion
        print("Opciones actuales:")
        for i, opt in enumerate(problema['respuesta']['opciones'], 1):
            print(f"   {i}. {opt}")
        modificar = input("¿Modificar opciones? (s/n): ").lower()
        if modificar == 's':
            nuevas_opciones = []
            for i in range(4):
                op = input(f"Nueva opción {i+1}: ")
                if op:
                    nuevas_opciones.append(op)
            if nuevas_opciones:
                problema['respuesta']['opciones'] = nuevas_opciones
                nueva_correcta = input("Nueva opción correcta: ")
                if nueva_correcta:
                    problema['respuesta']['correcta'] = nueva_correcta
    
    # Puntos extra
    nuevo_puntos = input(f"Puntos extra [{problema.get('puntos_extra', 0)}]: ")
    if nuevo_puntos.isdigit():
        problema['puntos_extra'] = int(nuevo_puntos)
    
    # Estado activo
    estado_actual = "activo" if problema.get('activo', True) else "inactivo"
    nuevo_estado = input(f"Estado [{estado_actual}] (activo/inactivo): ")
    if nuevo_estado == "activo":
        problema['activo'] = True
    elif nuevo_estado == "inactivo":
        problema['activo'] = False
    
    problema['ultima_modificacion'] = datetime.now().strftime("%d/%m/%Y %H:%M")
    guardar_problemas(problemas)
    print("✅ Problema actualizado exitosamente")
    time.sleep(1)

def eliminar_problema(problemas):
    print("\n" + "=" * 50)
    print("   🗑️ ELIMINAR PROBLEMA")
    print("=" * 50)
    
    area = seleccionar_area(problemas)
    if not area:
        return
    
    # Mostrar problemas
    print(f"\n📚 Problemas en {AREAS[area]['nombre']}:")
    for p in problemas[area]:
        print(f"   ID {p['id']}: {p['titulo']}")
    
    try:
        id_problema = int(input("\n🔢 ID del problema a eliminar: "))
        confirmar = input(f"⚠️ ¿Seguro que quieres eliminar el problema ID {id_problema}? (s/n): ")
        if confirmar.lower() == 's':
            problemas[area] = [p for p in problemas[area] if p['id'] != id_problema]
            guardar_problemas(problemas)
            print("✅ Problema eliminado")
        else:
            print("❌ Operación cancelada")
    except:
        print("❌ ID inválido")
    time.sleep(1)

def ver_problemas_admin(problemas):
    print("\n" + "=" * 60)
    print("   📋 LISTA COMPLETA DE PROBLEMAS")
    print("=" * 60)
    
    for area, lista in problemas.items():
        if not lista:
            print(f"\n{AREAS[area]['emoji']} {AREAS[area]['nombre']}: 📭 Sin problemas")
            continue
        
        print(f"\n{AREAS[area]['emoji']} {AREAS[area]['nombre']} ({len(lista)} problemas):")
        print("-" * 50)
        
        # Estadísticas del área
        total_usos = sum(p.get('veces_usado', 0) for p in lista)
        total_aciertos = sum(p.get('aciertos', 0) for p in lista)
        print(f"📊 Usos totales: {total_usos} | Aciertos: {total_aciertos}")
        
        for p in lista:
            estado = "✅" if p.get('activo', True) else "❌"
            usos = p.get('veces_usado', 0)
            aciertos = p.get('aciertos', 0)
            porcentaje = round((aciertos/usos*100) if usos > 0 else 0, 1)
            print(f"   {estado} ID:{p['id']:2d} | {p['titulo'][:30]:30} | {p['dificultad']:6} | "
                  f"Usos:{usos:3d} | {porcentaje:5.1f}%")
    
    input("\nPresiona Enter para continuar...")

def importar_problemas(problemas):
    print("\n" + "=" * 50)
    print("   📤 IMPORTAR PROBLEMAS (CSV)")
    print("=" * 50)
    print("\n📋 El archivo CSV debe tener este formato:")
    print("   area,titulo,enunciado,tipo_respuesta,respuesta_correcta,dificultad")
    print("   ejemplo: matematicas,Suma fácil,2+2=?,numero,4,facil")
    print("   Para selección: matematicas,Colores,¿Color del cielo?,seleccion,Azul,medio")
    print("   (Las opciones se separan con | ejemplo: Rojo|Azul|Verde|Amarillo)")
    
    archivo = input("\n📁 Nombre del archivo CSV: ")
    if not os.path.exists(archivo):
        print("❌ Archivo no encontrado")
        time.sleep(1)
        return
    
    try:
        import csv
        contador = 0
        with open(archivo, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                area = row.get('area', '').strip().lower()
                if area not in AREAS or not AREAS[area]["activo"]:
                    continue
                
                problema = {
                    "id": len(problemas[area]) + 1,
                    "titulo": row['titulo'],
                    "enunciado": row['enunciado'],
                    "dificultad": row.get('dificultad', 'medio').lower(),
                    "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "ultima_modificacion": datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "veces_usado": 0,
                    "aciertos": 0,
                    "fallos": 0,
                    "activo": True,
                    "puntos_extra": 0,
                    "etiquetas": []
                }
                
                tipo = row.get('tipo_respuesta', 'texto').lower()
                if tipo == "seleccion":
                    opciones = row.get('opciones', '').split('|')
                    if len(opciones) >= 3:
                        problema["respuesta"] = {
                            "tipo": "seleccion",
                            "opciones": opciones[:4],
                            "correcta": row['respuesta_correcta']
                        }
                    else:
                        continue
                elif tipo == "numero":
                    try:
                        problema["respuesta"] = {
                            "tipo": "numero",
                            "correcta": int(row['respuesta_correcta'])
                        }
                    except:
                        continue
                else:
                    problema["respuesta"] = {
                        "tipo": "texto",
                        "correcta": row['respuesta_correcta'].lower().strip()
                    }
                
                problemas[area].append(problema)
                contador += 1
        
        guardar_problemas(problemas)
        print(f"✅ ¡{contador} problemas importados exitosamente!")
    except Exception as e:
        print(f"❌ Error al importar: {e}")
    time.sleep(1.5)

def exportar_problemas(problemas):
    print("\n" + "=" * 50)
    print("   📥 EXPORTAR PROBLEMAS (CSV)")
    print("=" * 50)
    
    archivo = input("📁 Nombre del archivo CSV de salida: ")
    if not archivo.endswith('.csv'):
        archivo += '.csv'
    
    try:
        import csv
        with open(archivo, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['area', 'titulo', 'enunciado', 'tipo_respuesta', 'respuesta_correcta', 'dificultad', 'opciones'])
            
            for area, lista in problemas.items():
                for p in lista:
                    opciones = ""
                    if p['respuesta']['tipo'] == "seleccion":
                        opciones = "|".join(p['respuesta']['opciones'])
                    
                    writer.writerow([
                        area,
                        p['titulo'],
                        p['enunciado'],
                        p['respuesta']['tipo'],
                        p['respuesta']['correcta'],
                        p['dificultad'],
                        opciones
                    ])
        
        print(f"✅ Problemas exportados a {archivo}")
    except Exception as e:
        print(f"❌ Error al exportar: {e}")
    time.sleep(1.5)

def duplicar_problema(problemas):
    print("\n" + "=" * 50)
    print("   🔄 DUPLICAR PROBLEMA")
    print("=" * 50)
    
    area_origen = seleccionar_area(problemas)
    if not area_origen:
        return
    
    # Mostrar problemas
    print(f"\n📚 Problemas en {AREAS[area_origen]['nombre']}:")
    for p in problemas[area_origen]:
        print(f"   ID {p['id']}: {p['titulo']}")
    
    try:
        id_problema = int(input("\n🔢 ID del problema a duplicar: "))
        problema = next((p for p in problemas[area_origen] if p['id'] == id_problema), None)
        if not problema:
            print("❌ Problema no encontrado")
            time.sleep(1)
            return
    except:
        print("❌ ID inválido")
        time.sleep(1)
        return
    
    # Área destino
    area_destino = seleccionar_area(problemas, "Área destino: ")
    if not area_destino:
        return
    
    # Crear copia
    copia = problema.copy()
    copia['id'] = len(problemas[area_destino]) + 1
    copia['titulo'] = f"{copia['titulo']} (Copia)"
    copia['fecha_creacion'] = datetime.now().strftime("%d/%m/%Y %H:%M")
    copia['ultima_modificacion'] = datetime.now().strftime("%d/%m/%Y %H:%M")
    copia['veces_usado'] = 0
    copia['aciertos'] = 0
    copia['fallos'] = 0
    
    problemas[area_destino].append(copia)
    guardar_problemas(problemas)
    print(f"✅ Problema duplicado en {AREAS[area_destino]['nombre']} con ID {copia['id']}")
    time.sleep(1)

# ========== FUNCIONES AUXILIARES ==========
def seleccionar_area(problemas, mensaje="Elige un área: "):
    """Permite seleccionar un área de forma interactiva"""
    print("\n📚 Áreas disponibles:")
    lista_areas = [a for a in AREAS.keys() if AREAS[a]["activo"]]
    for i, clave in enumerate(lista_areas, 1):
        cant = len(problemas.get(clave, []))
        print(f"   {i}. {AREAS[clave]['emoji']} {AREAS[clave]['nombre']} ({cant} problemas)")
    
    try:
        idx = int(input(f"\n{mensaje}")) - 1
        if 0 <= idx < len(lista_areas):
            return lista_areas[idx]
        else:
            print("❌ Opción no válida")
            return None
    except:
        print("❌ Debes ingresar un número")
        return None

# ========== GESTIÓN DE ALUMNOS ==========
def ver_alumnos_admin(alumnos):
    print("\n" + "=" * 60)
    print("   👨‍🎓 LISTA COMPLETA DE ALUMNOS")
    print("=" * 60)
    
    if not alumnos:
        print("📭 No hay alumnos registrados")
        input("Presiona Enter...")
        return
    
    # Ordenar por puntaje
    alumnos_ordenados = sorted(alumnos.items(), key=lambda x: x[1].get('puntaje_total', 0), reverse=True)
    
    for i, (nombre, datos) in enumerate(alumnos_ordenados, 1):
        print(f"\n{i:2d}. {nombre}")
        print(f"   🏅 Puntaje: {datos.get('puntaje_total', 0)} | Nivel: {datos.get('nivel', 1)}")
        print(f"   🎮 Partidas: {datos.get('partidas', 0)}")
        
        # Medallas
        if datos.get('medallas'):
            print(f"   🏷️ Medallas: {', '.join(datos['medallas'][:3])}")
            if len(datos['medallas']) > 3:
                print(f"      ... y {len(datos['medallas'])-3} más")
        
        # Áreas
        if datos.get('areas'):
            areas_activas = [a for a, info in datos['areas'].items() if info.get('porcentaje', 0) > 0]
            if areas_activas:
                print(f"   📊 Áreas: {', '.join(areas_activas)}")
    
    input("\nPresiona Enter para continuar...")

def editar_alumno(alumnos, ranking):
    print("\n" + "=" * 50)
    print("   ✏️ EDITAR ALUMNO")
    print("=" * 50)
    
    if not alumnos:
        print("📭 No hay alumnos registrados")
        time.sleep(1)
        return
    
    # Mostrar alumnos
    print("\n👨‍🎓 Alumnos registrados:")
    for i, nombre in enumerate(sorted(alumnos.keys()), 1):
        print(f"   {i}. {nombre}")
    
    nombre = input("\n✏️ Nombre del alumno a editar: ").strip().capitalize()
    if nombre not in alumnos:
        print("❌ Alumno no encontrado")
        time.sleep(1)
        return
    
    datos = alumnos[nombre]
    print(f"\n📝 Editando a {nombre}:")
    print(f"   Puntaje actual: {datos.get('puntaje_total', 0)}")
    print(f"   Nivel: {datos.get('nivel', 1)}")
    print(f"   Partidas: {datos.get('partidas', 0)}")
    
    # Opciones de edición
    print("\n1. Cambiar nombre")
    print("2. Modificar puntaje")
    print("3. Modificar nivel")
    print("4. Agregar medalla")
    print("5. Quitar medalla")
    print("6. Cancelar")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        nuevo_nombre = input("Nuevo nombre: ").strip().capitalize()
        if nuevo_nombre and nuevo_nombre not in alumnos:
            alumnos[nuevo_nombre] = alumnos.pop(nombre)
            # Actualizar ranking
            if nombre in ranking.get('puntaje_total', {}):
                ranking['puntaje_total'][nuevo_nombre] = ranking['puntaje_total'].pop(nombre)
            if nombre in ranking.get('medallas', {}):
                ranking['medallas'][nuevo_nombre] = ranking['medallas'].pop(nombre)
            print(f"✅ Nombre actualizado a {nuevo_nombre}")
    
    elif opcion == "2":
        nuevo_puntaje = input("Nuevo puntaje total: ")
        if nuevo_puntaje.isdigit():
            alumnos[nombre]['puntaje_total'] = int(nuevo_puntaje)
            ranking['puntaje_total'][nombre] = int(nuevo_puntaje)
            print("✅ Puntaje actualizado")
    
    elif opcion == "3":
        nuevo_nivel = input("Nuevo nivel: ")
        if nuevo_nivel.isdigit():
            alumnos[nombre]['nivel'] = int(nuevo_nivel)
            ranking['niveles'][nombre] = int(nuevo_nivel)
            print("✅ Nivel actualizado")
    
    elif opcion == "4":
        medalla = input("🏅 Nombre de la medalla: ")
        if medalla:
            if 'medallas' not in alumnos[nombre]:
                alumnos[nombre]['medallas'] = []
            alumnos[nombre]['medallas'].append(medalla)
            if nombre not in ranking['medallas']:
                ranking['medallas'][nombre] = []
            ranking['medallas'][nombre].append(medalla)
            print("✅ Medalla agregada")
    
    elif opcion == "5":
        if not alumnos[nombre].get('medallas'):
            print("No tiene medallas")
        else:
            print("Medallas actuales:", ", ".join(alumnos[nombre]['medallas']))
            medalla_quitar = input("Medalla a quitar: ")
            if medalla_quitar in alumnos[nombre]['medallas']:
                alumnos[nombre]['medallas'].remove(medalla_quitar)
                if nombre in ranking['medallas'] and medalla_quitar in ranking['medallas'][nombre]:
                    ranking['medallas'][nombre].remove(medalla_quitar)
                print("✅ Medalla removida")
    
    guardar_alumnos(alumnos)
    guardar_ranking(ranking)
    time.sleep(1)

def resetear_alumno(alumnos, ranking):
    print("\n" + "=" * 50)
    print("   🔄 RESETEAR PROGRESO DE ALUMNO")
    print("=" * 50)
    
    if not alumnos:
        print("📭 No hay alumnos registrados")
        time.sleep(1)
        return
    
    nombre = input("👨‍🎓 Nombre del alumno: ").strip().capitalize()
    if nombre not in alumnos:
        print("❌ Alumno no encontrado")
        time.sleep(1)
        return
    
    confirmar = input(f"⚠️ ¿Resetear TODO el progreso de {nombre}? (s/n): ")
    if confirmar.lower() == 's':
        alumnos[nombre] = {
            "puntaje_total": 0,
            "nivel": 1,
            "partidas": 0,
            "areas": {},
            "medallas": [],
            "historial": []
        }
        # Actualizar ranking
        ranking['puntaje_total'][nombre] = 0
        ranking['niveles'][nombre] = 1
        ranking['medallas'][nombre] = []
        
        guardar_alumnos(alumnos)
        guardar_ranking(ranking)
        print("✅ Progreso reseteado completamente")
    else:
        print("❌ Operación cancelada")
    time.sleep(1)

def eliminar_alumno(alumnos, ranking):
    print("\n" + "=" * 50)
    print("   🗑️ ELIMINAR ALUMNO")
    print("=" * 50)
    
    if not alumnos:
        print("📭 No hay alumnos registrados")
        time.sleep(1)
        return
    
    nombre = input("👨‍🎓 Nombre del alumno a eliminar: ").strip().capitalize()
    if nombre not in alumnos:
        print("❌ Alumno no encontrado")
        time.sleep(1)
        return
    
    confirmar = input(f"⚠️ ¿Seguro que quieres eliminar a {nombre}? (s/n): ")
    if confirmar.lower() == 's':
        # Eliminar de todas las estructuras
        del alumnos[nombre]
        ranking['puntaje_total'].pop(nombre, None)
        ranking['medallas'].pop(nombre, None)
        ranking['niveles'].pop(nombre, None)
        
        guardar_alumnos(alumnos)
        guardar_ranking(ranking)
        print("✅ Alumno eliminado")
    else:
        print("❌ Operación cancelada")
    time.sleep(1)

# ========== GESTIÓN DE CLASES ==========
def crear_clase(clases):
    print("\n" + "=" * 50)
    print("   ➕ CREAR CLASE/GRADO")
    print("=" * 50)
    
    nombre = input("📛 Nombre de la clase (ej: 3ro Primaria): ")
    if not nombre:
        print("❌ Nombre requerido")
        return
    
    if nombre in clases:
        print("❌ Esta clase ya existe")
        time.sleep(1)
        return
    
    grado = input("📚 Grado: ")
    seccion = input("🔤 Sección: ")
    anio = input("📅 Año lectivo: ")
    
    clases[nombre] = {
        "grado": grado,
        "seccion": seccion,
        "anio": anio,
        "alumnos": [],
        "problemas_asignados": {},
        "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    guardar_clases(clases)
    print(f"✅ Clase {nombre} creada exitosamente")
    time.sleep(1)

def editar_clase(clases):
    print("\n" + "=" * 50)
    print("   ✏️ EDITAR CLASE")
    print("=" * 50)
    
    if not clases:
        print("📭 No hay clases creadas")
        time.sleep(1)
        return
    
    print("\n🏫 Clases existentes:")
    for i, nombre in enumerate(clases.keys(), 1):
        print(f"   {i}. {nombre}")
    
    nombre = input("\n✏️ Nombre de la clase a editar: ")
    if nombre not in clases:
        print("❌ Clase no encontrada")
        time.sleep(1)
        return
    
    clase = clases[nombre]
    print(f"\n📝 Editando: {nombre}")
    print(f"   Grado: {clase['grado']}")
    print(f"   Sección: {clase['seccion']}")
    print(f"   Alumnos: {len(clase['alumnos'])}")
    
    nuevo_nombre = input("Nuevo nombre (Enter para mantener): ")
    if nuevo_nombre and nuevo_nombre not in clases:
        clases[nuevo_nombre] = clases.pop(nombre)
        nombre = nuevo_nombre
    
    nuevo_grado = input(f"Nuevo grado [{clase['grado']}]: ")
    if nuevo_grado:
        clases[nombre]['grado'] = nuevo_grado
    
    nueva_seccion = input(f"Nueva sección [{clase['seccion']}]: ")
    if nueva_seccion:
        clases[nombre]['seccion'] = nueva_seccion
    
    guardar_clases(clases)
    print("✅ Clase actualizada")
    time.sleep(1)

def asignar_alumnos_clase(clases, alumnos):
    print("\n" + "=" * 50)
    print("   👥 ASIGNAR ALUMNOS A CLASE")
    print("=" * 50)
    
    if not clases:
        print("📭 Primero crea una clase")
        time.sleep(1)
        return
    
    if not alumnos:
        print("📭 No hay alumnos registrados")
        time.sleep(1)
        return
    
    # Seleccionar clase
    print("\n🏫 Clases disponibles:")
    for i, nombre in enumerate(clases.keys(), 1):
        print(f"   {i}. {nombre} ({len(clases[nombre]['alumnos'])} alumnos)")
    
    try:
        idx = int(input("\n🔢 Elige el número de la clase: ")) - 1
        clase_nombre = list(clases.keys())[idx] if 0 <= idx < len(clases) else None
        if not clase_nombre:
            print("❌ Clase no válida")
            return
    except:
        print("❌ Debes ingresar un número")
        return
    
    clase = clases[clase_nombre]
    
    # Mostrar alumnos disponibles
    alumnos_disponibles = [a for a in alumnos.keys() if a not in clase['alumnos']]
    if not alumnos_disponibles:
        print("✅ Todos los alumnos ya están asignados a esta clase")
        time.sleep(1)
        return
    
    print(f"\n👨‍🎓 Alumnos disponibles para {clase_nombre}:")
    for i, nombre in enumerate(alumnos_disponibles, 1):
        print(f"   {i}. {nombre}")
    
    print("\nOpciones:")
    print("1. Asignar un alumno")
    print("2. Asignar varios alumnos (separados por coma)")
    print("3. Asignar TODOS los alumnos")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        nombre = input("Nombre del alumno: ").strip().capitalize()
        if nombre in alumnos_disponibles:
            clase['alumnos'].append(nombre)
            print(f"✅ {nombre} asignado a {clase_nombre}")
        else:
            print("❌ Alumno no disponible")
    
    elif opcion == "2":
        nombres = input("Nombres (separados por coma): ").split(',')
        for nombre in nombres:
            nombre = nombre.strip().capitalize()
            if nombre in alumnos_disponibles:
                clase['alumnos'].append(nombre)
                print(f"✅ {nombre} asignado")
            else:
                print(f"❌ {nombre} no disponible")
    
    elif opcion == "3":
        for nombre in alumnos_disponibles:
            clase['alumnos'].append(nombre)
        print(f"✅ {len(alumnos_disponibles)} alumnos asignados")
    
    guardar_clases(clases)
    time.sleep(1)

def asignar_problemas_clase(clases, problemas):
    print("\n" + "=" * 50)
    print("   📚 ASIGNAR PROBLEMAS A CLASE")
    print("=" * 50)
    
    if not clases:
        print("📭 Primero crea una clase")
        time.sleep(1)
        return
    
    # Seleccionar clase
    print("\n🏫 Clases disponibles:")
    for i, nombre in enumerate(clases.keys(), 1):
        print(f"   {i}. {nombre}")
    
    try:
        idx = int(input("\n🔢 Elige el número de la clase: ")) - 1
        clase_nombre = list(clases.keys())[idx] if 0 <= idx < len(clases) else None
        if not clase_nombre:
            print("❌ Clase no válida")
            return
    except:
        print("❌ Debes ingresar un número")
        return
    
    clase = clases[clase_nombre]
    
    # Seleccionar área
    area = seleccionar_area(problemas)
    if not area:
        return
    
    if not problemas[area]:
        print(f"📭 No hay problemas en {AREAS[area]['nombre']}")
        time.sleep(1)
        return
    
    # Mostrar problemas del área
    print(f"\n📚 Problemas en {AREAS[area]['nombre']}:")
    for p in problemas[area]:
        estado = "✅" if p.get('activo', True) else "❌"
        print(f"   {estado} ID {p['id']}: {p['titulo']}")
    
    # Asignar problemas
    print("\nOpciones:")
    print("1. Asignar un problema específico")
    print("2. Asignar todos los problemas del área")
    print("3. Asignar por dificultad")
    print("4. Cancelar")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        try:
            id_problema = int(input("ID del problema: "))
            problema = next((p for p in problemas[area] if p['id'] == id_problema), None)
            if problema:
                if area not in clase['problemas_asignados']:
                    clase['problemas_asignados'][area] = []
                if id_problema not in clase['problemas_asignados'][area]:
                    clase['problemas_asignados'][area].append(id_problema)
                    print(f"✅ Problema asignado")
                else:
                    print("⚠️ El problema ya estaba asignado")
            else:
                print("❌ Problema no encontrado")
        except:
            print("❌ ID inválido")
    
    elif opcion == "2":
        for p in problemas[area]:
            if p.get('activo', True):
                if area not in clase['problemas_asignados']:
                    clase['problemas_asignados'][area] = []
                if p['id'] not in clase['problemas_asignados'][area]:
                    clase['problemas_asignados'][area].append(p['id'])
        print(f"✅ Todos los problemas de {AREAS[area]['nombre']} asignados")
    
    elif opcion == "3":
        print("Dificultades:")
        for i, diff in enumerate(DIFICULTADES, 1):
            print(f"   {i}. {diff}")
        try:
            diff_idx = int(input("Elige: ")) - 1
            dif = DIFICULTADES[diff_idx] if 0 <= diff_idx < len(DIFICULTADES) else None
            if dif:
                for p in problemas[area]:
                    if p['dificultad'] == dif and p.get('activo', True):
                        if area not in clase['problemas_asignados']:
                            clase['problemas_asignados'][area] = []
                        if p['id'] not in clase['problemas_asignados'][area]:
                            clase['problemas_asignados'][area].append(p['id'])
                print(f"✅ Problemas de dificultad {dif} asignados")
        except:
            print("❌ Opción inválida")
    
    guardar_clases(clases)
    time.sleep(1)

def eliminar_clase(clases):
    print("\n" + "=" * 50)
    print("   🗑️ ELIMINAR CLASE")
    print("=" * 50)
    
    if not clases:
        print("📭 No hay clases")
        time.sleep(1)
        return
    
    print("\n🏫 Clases:")
    for i, nombre in enumerate(clases.keys(), 1):
        print(f"   {i}. {nombre} ({len(clases[nombre]['alumnos'])} alumnos)")
    
    nombre = input("\n🔢 Nombre de la clase a eliminar: ")
    if nombre not in clases:
        print("❌ Clase no encontrada")
        time.sleep(1)
        return
    
    confirmar = input(f"⚠️ ¿Eliminar la clase {nombre}? (s/n): ")
    if confirmar.lower() == 's':
        del clases[nombre]
        guardar_clases(clases)
        print("✅ Clase eliminada")
    else:
        print("❌ Operación cancelada")
    time.sleep(1)

# ========== CONFIGURACIÓN DEL SISTEMA ==========
def configurar_gamificacion(config):
    print("\n" + "=" * 60)
    print("   🎮 CONFIGURACIÓN DE GAMIFICACIÓN")
    print("=" * 60)
    
    print("\n📊 CONFIGURACIÓN ACTUAL:")
    print(f"   Puntos por acierto: {config.get('puntos_por_acierto', 10)}")
    print(f"   Puntos por racha: {config.get('puntos_por_racha', 5)}")
    
    print("\n📈 NIVELES:")
    for nivel, info in config.get('niveles', {}).items():
        print(f"   Nivel {nivel}: {info['nombre']} (mínimo {info['min_puntos']} pts)")
    
    print("\n🏅 MEDALLAS:")
    for clave, info in config.get('medallas', {}).items():
        print(f"   {info['nombre']}: {info['condicion']}")
    
    print("\n" + "-" * 50)
    print("1. Modificar puntos por acierto")
    print("2. Modificar puntos por racha")
    print("3. Agregar/Editar nivel")
    print("4. Agregar/Editar medalla")
    print("5. Salir")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        nuevos_puntos = input("Nuevos puntos por acierto: ")
        if nuevos_puntos.isdigit():
            config['puntos_por_acierto'] = int(nuevos_puntos)
            print("✅ Actualizado")
    
    elif opcion == "2":
        nuevos_puntos = input("Nuevos puntos por racha: ")
        if nuevos_puntos.isdigit():
            config['puntos_por_racha'] = int(nuevos_puntos)
            print("✅ Actualizado")
    
    elif opcion == "3":
        nivel = input("Número de nivel: ")
        if nivel.isdigit():
            nombre = input("Nombre del nivel: ")
            min_puntos = input("Puntos mínimos: ")
            if nombre and min_puntos.isdigit():
                config['niveles'][nivel] = {"nombre": nombre, "min_puntos": int(min_puntos)}
                print("✅ Nivel agregado/actualizado")
    
    elif opcion == "4":
        clave = input("Identificador de la medalla (ej: 'medalla_oro'): ")
        nombre = input("Nombre de la medalla (ej: 🏅 Medalla de Oro): ")
        condicion = input("Condición (ej: 100% en una partida): ")
        if clave and nombre and condicion:
            config['medallas'][clave] = {"nombre": nombre, "condicion": condicion}
            print("✅ Medalla agregada/actualizada")
    
    guardar_config(config)
    time.sleep(1)

def gestionar_areas(config):
    print("\n" + "=" * 60)
    print("   🏷️ GESTIÓN DE ÁREAS")
    print("=" * 60)
    
    print("\n📚 Áreas actuales:")
    for clave, info in AREAS.items():
        estado = "✅ Activa" if info["activo"] else "❌ Inactiva"
        print(f"   {info['emoji']} {clave}: {info['nombre']} - {estado}")
    
    print("\n" + "-" * 50)
    print("1. Activar/Desactivar área")
    print("2. Agregar nueva área")
    print("3. Modificar nombre de área")
    print("4. Salir")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        clave = input("Clave del área (ej: matematicas): ").lower()
        if clave in AREAS:
            AREAS[clave]["activo"] = not AREAS[clave]["activo"]
            estado = "activada" if AREAS[clave]["activo"] else "desactivada"
            print(f"✅ Área {estado}")
        else:
            print("❌ Área no encontrada")
    
    elif opcion == "2":
        clave = input("Clave (ej: arte): ").lower()
        if clave in AREAS:
            print("❌ Esta clave ya existe")
        else:
            nombre = input("Nombre completo: ")
            emoji = input("Emoji (ej: 🎨): ")
            AREAS[clave] = {"emoji": emoji, "nombre": nombre, "activo": True}
            print(f"✅ Área {nombre} agregada")
    
    elif opcion == "3":
        clave = input("Clave del área: ").lower()
        if clave in AREAS:
            nuevo_nombre = input(f"Nuevo nombre para {clave}: ")
            if nuevo_nombre:
                AREAS[clave]["nombre"] = nuevo_nombre
                print("✅ Nombre actualizado")
        else:
            print("❌ Área no encontrada")
    
    # Guardar configuración
    with open("data/areas_config.json", "w", encoding="utf-8") as f:
        json.dump(AREAS, f, indent=2, ensure_ascii=False)
    time.sleep(1)

# ========== REPORTES AVANZADOS ==========
def reportes_avanzados(problemas, alumnos, clases, ranking):
    print("\n" + "=" * 60)
    print("   📊 REPORTES AVANZADOS")
    print("=" * 60)
    
    print("\n1. 📈 Estadísticas generales")
    print("2. 📊 Rendimiento por área")
    print("3. 🏫 Reporte por clase")
    print("4. 👨‍🎓 Top alumnos")
    print("5. 📚 Problemas más difíciles")
    print("6. 📅 Resumen ejecutivo")
    print("7. Salir")
    
    opcion = input("\n👉 Elige: ")
    
    if opcion == "1":
        print("\n" + "=" * 50)
        print("   📈 ESTADÍSTICAS GENERALES")
        print("=" * 50)
        print(f"👨‍🎓 Total alumnos: {len(alumnos)}")
        print(f"📚 Total problemas: {sum(len(p) for p in problemas.values())}")
        print(f"🏫 Total clases: {len(clases)}")
        
        total_partidas = sum(a.get('partidas', 0) for a in alumnos.values())
        print(f"🎮 Partidas jugadas: {total_partidas}")
        
        total_puntaje = sum(a.get('puntaje_total', 0) for a in alumnos.values())
        print(f"⭐ Puntaje total acumulado: {total_puntaje}")
        
        # Promedio por área
        print("\n📊 Promedio por área:")
        for area in AREAS.keys():
            puntajes = []
            for a in alumnos.values():
                if area in a.get('areas', {}):
                    puntajes.append(a['areas'][area].get('porcentaje', 0))
            if puntajes:
                promedio = sum(puntajes) / len(puntajes)
                print(f"   {AREAS[area]['emoji']} {AREAS[area]['nombre']}: {promedio:.1f}%")
    
    elif opcion == "2":
        print("\n" + "=" * 50)
        print("   📊 RENDIMIENTO POR ÁREA")
        print("=" * 50)
        
        for area, lista in problemas.items():
            if not lista:
                continue
            print(f"\n{AREAS[area]['emoji']} {AREAS[area]['nombre']}:")
            total_usos = sum(p.get('veces_usado', 0) for p in lista)
            total_aciertos = sum(p.get('aciertos', 0) for p in lista)
            porcentaje = (total_aciertos / total_usos * 100) if total_usos > 0 else 0
            print(f"   Usos: {total_usos} | Aciertos: {total_aciertos} | Efectividad: {porcentaje:.1f}%")
            
            # Dificultad más usada
            dificultades = [p['dificultad'] for p in lista]
            if dificultades:
                mas_usada = Counter(dificultades).most_common(1)[0][0]
                print(f"   Dificultad más usada: {mas_usada}")
    
    elif opcion == "3":
        print("\n" + "=" * 50)
        print("   🏫 REPORTE POR CLASE")
        print("=" * 50)
        
        if not clases:
            print("📭 No hay clases")
        else:
            for nombre, clase in clases.items():
                print(f"\n🏫 {nombre}")
                print(f"   Alumnos: {len(clase['alumnos'])}")
                print(f"   Problemas asignados: {sum(len(p) for p in clase.get('problemas_asignados', {}).values())}")
                
                # Rendimiento de la clase
                if clase['alumnos']:
                    puntajes_clase = [alumnos.get(a, {}).get('puntaje_total', 0) for a in clase['alumnos'] if a in alumnos]
                    if puntajes_clase:
                        print(f"   Promedio de puntaje: {sum(puntajes_clase) / len(puntajes_clase):.0f}")
    
    elif opcion == "4":
        print("\n" + "=" * 50)
        print("   👨‍🎓 TOP ALUMNOS")
        print("=" * 50)
        
        top = sorted(ranking.get('puntaje_total', {}).items(), key=lambda x: x[1], reverse=True)[:10]
        print("\n🏅 TOP 10:")
        for i, (nombre, puntos) in enumerate(top, 1):
            medalla = ["🥇", "🥈", "🥉"][i-1] if i <= 3 else f"#{i}"
            nivel = ranking.get('niveles', {}).get(nombre, 1)
            print(f"   {medalla} {nombre}: {puntos} pts (Nivel {nivel})")
    
    elif opcion == "5":
        print("\n" + "=" * 50)
        print("   📚 PROBLEMAS MÁS DIFÍCILES")
        print("=" * 50)
        
        problemas_todos = []
        for area, lista in problemas.items():
            for p in lista:
                if p.get('veces_usado', 0) > 0:
                    efectividad = (p.get('aciertos', 0) / p.get('veces_usado', 1)) * 100
                    problemas_todos.append({
                        'area': area,
                        'titulo': p['titulo'],
                        'efectividad': efectividad,
                        'usos': p.get('veces_usado', 0)
                    })
        
        if problemas_todos:
            dificiles = sorted(problemas_todos, key=lambda x: x['efectividad'])[:5]
            print("\n⚠️ Problemas con menor efectividad:")
            for p in dificiles:
                print(f"   {AREAS[p['area']]['emoji']} {p['titulo'][:40]} - {p['efectividad']:.1f}% ({p['usos']} usos)")
    
    elif opcion == "6":
        generar_resumen_ejecutivo(problemas, alumnos, clases, ranking)
    
    input("\nPresiona Enter para continuar...")

def generar_resumen_ejecutivo(problemas, alumnos, clases, ranking):
    print("\n" + "=" * 60)
    print("   📅 RESUMEN EJECUTIVO")
    print("=" * 60)
    
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    print(f"\n📅 Generado: {fecha}")
    
    # Resumen general
    print("\n📊 PANORAMA GENERAL:")
    print(f"   • Alumnos activos: {len(alumnos)}")
    print(f"   • Problemas disponibles: {sum(len(p) for p in problemas.values())}")
    print(f"   • Clases activas: {len(clases)}")
    
    # Rendimiento general
    total_partidas = sum(a.get('partidas', 0) for a in alumnos.values())
    print(f"   • Partidas jugadas: {total_partidas}")
    
    # Top 5
    top = sorted(ranking.get('puntaje_total', {}).items(), key=lambda x: x[1], reverse=True)[:5]
    if top:
        print("\n🏅 TOP 5 ALUMNOS:")
        for i, (nombre, puntos) in enumerate(top, 1):
            medalla = ["🥇", "🥈", "🥉"][i-1] if i <= 3 else f"#{i}"
            print(f"   {medalla} {nombre}: {puntos} pts")
    
    # Áreas más fuertes/débiles
    print("\n📚 ÁREAS CON MEJOR RENDIMIENTO:")
    rendimiento_areas = {}
    for area in AREAS.keys():
        aciertos = 0
        total = 0
        for a in alumnos.values():
            if area in a.get('areas', {}):
                aciertos += a['areas'][area].get('aciertos', 0)
                total += a['areas'][area].get('total', 0)
        if total > 0:
            rendimiento_areas[area] = (aciertos / total) * 100
    
    if rendimiento_areas:
        mejor_area = max(rendimiento_areas, key=rendimiento_areas.get)
        peor_area = min(rendimiento_areas, key=rendimiento_areas.get)
        print(f"   ✅ Mejor: {AREAS[mejor_area]['nombre']} ({rendimiento_areas[mejor_area]:.1f}%)")
        print(f"   ⚠️ Área a mejorar: {AREAS[peor_area]['nombre']} ({rendimiento_areas[peor_area]:.1f}%)")
    
    print("\n" + "-" * 50)
    print("💡 RECOMENDACIONES:")
    if total_partidas < len(alumnos) * 3:
        print("   • Incentivar más partidas entre los alumnos")
    
    if rendimiento_areas and rendimiento_areas.get(peor_area, 100) < 60:
        print(f"   • Reforzar el área de {AREAS[peor_area]['nombre']}")
    
    if len(alumnos) < 10:
        print("   • Motivar a más alumnos a participar")
    
    # Guardar reporte
    with open(f"data/reporte_{datetime.now().strftime('%Y%m%d')}.txt", "w", encoding="utf-8") as f:
        f.write(f"=== RESUMEN EJECUTIVO - {fecha} ===\n\n")
        f.write(f"Total alumnos: {len(alumnos)}\n")
        f.write(f"Total problemas: {sum(len(p) for p in problemas.values())}\n")
        f.write(f"Total partidas: {total_partidas}\n\n")
        f.write("Top 5 alumnos:\n")
        for i, (nombre, puntos) in enumerate(top, 1):
            f.write(f"{i}. {nombre}: {puntos} pts\n")
    
    print(f"\n✅ Reporte guardado en data/reporte_{datetime.now().strftime('%Y%m%d')}.txt")
    time.sleep(1)

# ========== FUNCIÓN PRINCIPAL ==========
def main():
    # Cargar configuración de áreas desde archivo si existe
    global AREAS
    if os.path.exists("data/areas_config.json"):
        with open("data/areas_config.json", "r", encoding="utf-8") as f:
            AREAS = json.load(f)
    
    problemas, alumnos, clases, config, ranking = cargar_datos()
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("🌈" * 30)
        print("   🧸 APRENDE CON AVENTURAS - SISTEMA COMPLETO")
        print("🌈" * 30)
        print("\n👋 BIENVENIDO ADMINISTRADOR")
        print("=" * 50)
        print("1. 👨‍🏫 Panel de Administración")
        print("2. 🧒 Modo Alumno (Jugar)")
        print("3. 🚪 Salir")
        
        opcion = input("\n👉 Elige una opción: ")
        
        if opcion == "1":
            menu_admin(problemas, alumnos, clases, config, ranking)
        elif opcion == "2":
            # Modo alumno (usar la función del sistema anterior)
            nombre = input("\n🧒 Escribe tu nombre: ").strip().capitalize()
            if nombre:
                # Aquí iría la función jugar() del sistema anterior
                print("🎮 Modo alumno (conectar con el sistema de juego)")
                time.sleep(1)
            else:
                print("❌ Debes escribir un nombre")
                time.sleep(1)
        elif opcion == "3":
            print("\n👋 ¡Hasta luego, administrador!")
            guardar_problemas(problemas)
            guardar_alumnos(alumnos)
            guardar_clases(clases)
            guardar_config(config)
            guardar_ranking(ranking)
            break
        else:
            print("⚠️ Opción no válida")
            time.sleep(1)

if __name__ == "__main__":
    main()