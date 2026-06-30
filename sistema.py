import json
import os
import random
import time
from datetime import datetime
from config import *

# ========== GESTIÓN DE ARCHIVOS ==========
def cargar_datos():
    """Carga la base de datos desde archivos JSON"""
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Problemas por área
    if os.path.exists("data/problemas.json"):
        with open("data/problemas.json", "r", encoding="utf-8") as f:
            problemas = json.load(f)
    else:
        problemas = {area: [] for area in AREAS.keys()}
        guardar_problemas(problemas)
    
    # Alumnos y sus avances
    if os.path.exists("data/alumnos.json"):
        with open("data/alumnos.json", "r", encoding="utf-8") as f:
            alumnos = json.load(f)
    else:
        alumnos = {}
        guardar_alumnos(alumnos)
    
    # Ranking general
    if os.path.exists("data/ranking.json"):
        with open("data/ranking.json", "r", encoding="utf-8") as f:
            ranking = json.load(f)
    else:
        ranking = {"puntaje_total": {}, "medallas": {}, "niveles": {}}
        guardar_ranking(ranking)
    
    return problemas, alumnos, ranking

def guardar_problemas(problemas):
    with open("data/problemas.json", "w", encoding="utf-8") as f:
        json.dump(problemas, f, indent=2, ensure_ascii=False)

def guardar_alumnos(alumnos):
    with open("data/alumnos.json", "w", encoding="utf-8") as f:
        json.dump(alumnos, f, indent=2, ensure_ascii=False)

def guardar_ranking(ranking):
    with open("data/ranking.json", "w", encoding="utf-8") as f:
        json.dump(ranking, f, indent=2, ensure_ascii=False)

# ========== FUNCIONES DEL DOCENTE ==========
def menu_docente(problemas, alumnos, ranking):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("="*60)
        print("   👨‍🏫 PANEL DEL DOCENTE - INSTITUCIÓN EDUCATIVA")
        print("="*60)
        print("1. 📝 Agregar problema a un área")
        print("2. 📋 Ver todos los problemas")
        print("3. 👀 Ver progreso de alumnos")
        print("4. 🏆 Ranking institucional")
        print("5. 📊 Estadísticas por área")
        print("6. 🗑️ Eliminar problemas")
        print("7. 🔙 Volver al menú principal")
        
        opcion = input("\n👉 Elige una opción: ")
        
        if opcion == "1":
            agregar_problema(problemas)
        elif opcion == "2":
            ver_problemas(problemas)
        elif opcion == "3":
            ver_alumnos(alumnos)
        elif opcion == "4":
            ver_ranking(ranking)
        elif opcion == "5":
            estadisticas_areas(alumnos)
        elif opcion == "6":
            eliminar_problema(problemas)
        elif opcion == "7":
            guardar_problemas(problemas)
            guardar_alumnos(alumnos)
            guardar_ranking(ranking)
            break
        else:
            print("⚠️ Opción no válida")
            time.sleep(1)

def agregar_problema(problemas):
    print("\n" + "="*50)
    print("   📝 AGREGAR NUEVO PROBLEMA")
    print("="*50)
    
    # Seleccionar área
    print("\nÁreas disponibles:")
    for clave, datos in AREAS.items():
        print(f"   {datos['emoji']} {clave.upper()} - {datos['nombre']}")
    
    area = input("\n🔍 Escribe el área (matematicas, lenguaje, ciencias, sociales, ingles): ").lower()
    while area not in AREAS:
        print("❌ Área no válida")
        area = input("Escribe un área válida: ").lower()
    
    # Datos del problema
    titulo = input("📌 Título del problema: ")
    enunciado = input("📝 Enunciado: ")
    
    # Según el área, pedir tipo de respuesta
    tipo = input("¿Qué tipo de respuesta? (numero/texto/seleccion): ").lower()
    
    if tipo == "seleccion":
        print("\nEscribe las opciones (3-4 opciones):")
        opciones = []
        for i in range(4):
            op = input(f"Opción {i+1} (deja vacío para terminar): ")
            if op:
                opciones.append(op)
            else:
                break
        correcta = input("🔑 ¿Cuál es la opción correcta? (escribe el texto exacto): ")
        respuesta = {"tipo": "seleccion", "opciones": opciones, "correcta": correcta}
    elif tipo == "numero":
        correcta = input("🔑 Respuesta numérica correcta: ")
        while not correcta.replace('-', '').isdigit():
            correcta = input("Debe ser un número: ")
        respuesta = {"tipo": "numero", "correcta": int(correcta)}
    else:  # texto
        correcta = input("🔑 Respuesta textual correcta: ")
        respuesta = {"tipo": "texto", "correcta": correcta.lower().strip()}
    
    # Dificultad
    dificultad = input("📊 Dificultad (facil/medio/dificil): ").lower()
    while dificultad not in DIFICULTADES:
        dificultad = input("Escribe facil, medio o dificil: ").lower()
    
    # Guardar
    problema = {
        "id": len(problemas[area]) + 1,
        "titulo": titulo,
        "enunciado": enunciado,
        "respuesta": respuesta,
        "dificultad": dificultad,
        "fecha": datetime.now().strftime("%d/%m/%Y"),
        "veces_usado": 0,
        "aciertos": 0
    }
    
    problemas[area].append(problema)
    guardar_problemas(problemas)
    print(f"\n✅ ¡Problema agregado al área {AREAS[area]['nombre']}!")
    time.sleep(1)

def ver_problemas(problemas):
    print("\n" + "="*50)
    print("   📋 LISTA DE PROBLEMAS POR ÁREA")
    print("="*50)
    
    for area, lista in problemas.items():
        if not lista:
            continue
        print(f"\n{AREAS[area]['emoji']} {AREAS[area]['nombre'].upper()} ({len(lista)} problemas):")
        for p in lista[:5]:  # Mostrar solo los primeros 5
            print(f"   {p['id']}. {p['titulo'][:30]}... (Dificultad: {p['dificultad']})")
        if len(lista) > 5:
            print(f"   ... y {len(lista)-5} más")
    
    input("\nPress Enter para continuar...")

def ver_alumnos(alumnos):
    print("\n" + "="*50)
    print("   👀 PROGRESO DE ALUMNOS")
    print("="*50)
    
    if not alumnos:
        print("📭 No hay alumnos registrados aún")
        input("Presiona Enter...")
        return
    
    # Ordenar por puntaje total
    ranking_alumnos = sorted(alumnos.items(), key=lambda x: x[1].get("puntaje_total", 0), reverse=True)
    
    for i, (nombre, datos) in enumerate(ranking_alumnos, 1):
        print(f"\n🏅 #{i} - {nombre}")
        print(f"   Puntaje total: {datos.get('puntaje_total', 0)} pts")
        print(f"   Nivel: {datos.get('nivel', 1)}")
        print(f"   Partidas jugadas: {datos.get('partidas', 0)}")
        
        # Mostrar avance por áreas
        if "areas" in datos:
            print("   📊 Avance por áreas:")
            for area, info in datos["areas"].items():
                if area in AREAS:
                    porcentaje = info.get("porcentaje", 0)
                    barra = "█" * int(porcentaje/10) + "░" * (10 - int(porcentaje/10))
                    print(f"      {AREAS[area]['emoji']} {area}: {barra} {porcentaje}%")
    
    input("\nPresiona Enter para continuar...")

def ver_ranking(ranking):
    print("\n" + "="*50)
    print("   🏆 RANKING INSTITUCIONAL")
    print("="*50)
    
    if not ranking.get("puntaje_total"):
        print("📭 No hay datos de ranking aún")
        input("Presiona Enter...")
        return
    
    # Top 10 por puntaje
    top = sorted(ranking["puntaje_total"].items(), key=lambda x: x[1], reverse=True)[:10]
    
    print("\n🥇 TOP 10 PUNTAJES:")
    for i, (nombre, puntos) in enumerate(top, 1):
        medalla = ["🥇", "🥈", "🥉"][i-1] if i <= 3 else f"#{i}"
        print(f"   {medalla} {nombre}: {puntos} pts")
    
    # Medallas especiales
    print("\n🏅 MEDALLAS ESPECIALES:")
    if ranking.get("medallas"):
        for nombre, medallas in ranking["medallas"].items():
            if medallas:
                print(f"   {nombre}: {', '.join(medallas)}")
    else:
        print("   No hay medallas otorgadas aún")
    
    input("\nPresiona Enter para continuar...")

def estadisticas_areas(alumnos):
    print("\n" + "="*50)
    print("   📊 ESTADÍSTICAS POR ÁREA")
    print("="*50)
    
    if not alumnos:
        print("📭 No hay datos de alumnos")
        input("Presiona Enter...")
        return
    
    areas_stats = {area: {"total": 0, "suma": 0, "mejor": 0, "peor": 100} for area in AREAS.keys()}
    total_alumnos = 0
    
    for nombre, datos in alumnos.items():
        total_alumnos += 1
        if "areas" in datos:
            for area, info in datos["areas"].items():
                if area in areas_stats:
                    porcentaje = info.get("porcentaje", 0)
                    areas_stats[area]["total"] += 1
                    areas_stats[area]["suma"] += porcentaje
                    if porcentaje > areas_stats[area]["mejor"]:
                        areas_stats[area]["mejor"] = porcentaje
                    if porcentaje < areas_stats[area]["peor"]:
                        areas_stats[area]["peor"] = porcentaje
    
    print(f"\n📚 Total de alumnos activos: {total_alumnos}\n")
    
    for area, stats in areas_stats.items():
        if stats["total"] > 0:
            promedio = stats["suma"] / stats["total"]
            print(f"{AREAS[area]['emoji']} {AREAS[area]['nombre']}:")
            print(f"   Promedio: {promedio:.1f}%")
            print(f"   Mejor nota: {stats['mejor']}%")
            print(f"   Peor nota: {stats['peor']}%")
            print(f"   Alumnos evaluados: {stats['total']}")
            print()
    
    input("Presiona Enter para continuar...")

def eliminar_problema(problemas):
    print("\n" + "="*50)
    print("   🗑️ ELIMINAR PROBLEMA")
    print("="*50)
    
    area = input("¿De qué área? (matematicas, lenguaje, ciencias, sociales, ingles): ").lower()
    if area not in AREAS or not problemas[area]:
        print("❌ Área no válida o sin problemas")
        time.sleep(1)
        return
    
    # Mostrar problemas del área
    print(f"\nProblemas en {AREAS[area]['nombre']}:")
    for p in problemas[area]:
        print(f"   ID {p['id']}: {p['titulo']}")
    
    id_problema = input("\n🔢 ID del problema a eliminar: ")
    try:
        id_problema = int(id_problema)
        problemas[area] = [p for p in problemas[area] if p['id'] != id_problema]
        guardar_problemas(problemas)
        print("✅ Problema eliminado")
    except:
        print("❌ ID no válido")
    time.sleep(1)

# ========== FUNCIONES DEL ALUMNO ==========
def jugar(problemas, alumnos, ranking, nombre):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"🎮 ¡Hola {nombre}! Bienvenido a 'Aprende con Aventuras'")
    print("="*50)
    
    # Inicializar datos del alumno si es nuevo
    if nombre not in alumnos:
        alumnos[nombre] = {
            "puntaje_total": 0,
            "nivel": 1,
            "partidas": 0,
            "areas": {},
            "medallas": [],
            "historial": []
        }
    
    # Seleccionar área
    print("\n📚 ELIGE UN MUNDO PARA JUGAR:")
    print("="*40)
    opciones = list(AREAS.keys())
    for i, clave in enumerate(opciones, 1):
        info = AREAS[clave]
        # Mostrar cuántos problemas hay disponibles
        cant = len(problemas.get(clave, []))
        print(f"{i}. {info['emoji']} {info['nombre']} ({cant} problemas)")
    
    print(f"{len(opciones)+1}. 🎲 Modo Sorpresa (mezcla todas las áreas)")
    print(f"{len(opciones)+2}. 🔙 Volver")
    
    opcion = input("\n👉 Elige un número: ")
    try:
        opcion = int(opcion)
        if opcion == len(opciones) + 2:
            return
        elif opcion == len(opciones) + 1:
            # Modo sorpresa: mezcla todas las áreas
            area_juego = "sorpresa"
            problemas_juego = []
            for area in AREAS.keys():
                problemas_juego.extend(problemas.get(area, []))
            if not problemas_juego:
                print("😅 No hay problemas disponibles en ninguna área")
                time.sleep(1)
                return
        elif 1 <= opcion <= len(opciones):
            area_juego = opciones[opcion-1]
            problemas_juego = problemas.get(area_juego, [])
            if not problemas_juego:
                print(f"😅 No hay problemas en {AREAS[area_juego]['nombre']}")
                time.sleep(1)
                return
        else:
            print("❌ Opción no válida")
            time.sleep(1)
            return
    except:
        print("❌ Opción no válida")
        time.sleep(1)
        return
    
    # ===== INICIA EL JUEGO =====
    # Filtrar por nivel de dificultad según el nivel del alumno
    nivel_alumno = alumnos[nombre].get("nivel", 1)
    
    if nivel_alumno <= 2:
        dificultades_permitidas = ["facil"]
    elif nivel_alumno <= 4:
        dificultades_permitidas = ["facil", "medio"]
    else:
        dificultades_permitidas = ["facil", "medio", "dificil"]
    
    problemas_filtrados = [p for p in problemas_juego if p["dificultad"] in dificultades_permitidas]
    
    # Si no hay problemas del nivel adecuado, coger todos
    if not problemas_filtrados:
        problemas_filtrados = problemas_juego
    
    # Seleccionar aleatoriamente 5-10 problemas
    cantidad = min(10, len(problemas_filtrados))
    if cantidad < 3:
        print("😅 No hay suficientes problemas. El docente debe agregar más.")
        time.sleep(1)
        return
    
    problemas_juego = random.sample(problemas_filtrados, cantidad)
    
    print(f"\n🎯 ¡Comienza la aventura! Tienes {cantidad} desafíos.")
    print(f"📊 Nivel del alumno: {nivel_alumno}")
    print("="*40)
    time.sleep(1)
    
    aciertos = 0
    puntaje_obtenido = 0
    respuestas = []
    
    for i, p in enumerate(problemas_juego, 1):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"🌟 DESAFÍO {i} de {cantidad}")
        print("="*40)
        print(f"📖 {p['titulo']}")
        print(f"📝 {p['enunciado']}")
        
        # Mostrar según tipo de respuesta
        if p["respuesta"]["tipo"] == "seleccion":
            print("\n🔹 Opciones:")
            for j, opt in enumerate(p["respuesta"]["opciones"], 1):
                print(f"   {j}. {opt}")
            opcion_user = input("\n👉 Elige el número de la opción correcta: ")
            try:
                opcion_user = int(opcion_user) - 1
                if 0 <= opcion_user < len(p["respuesta"]["opciones"]):
                    respuesta_user = p["respuesta"]["opciones"][opcion_user]
                else:
                    respuesta_user = ""
            except:
                respuesta_user = ""
            correcta = p["respuesta"]["correcta"]
            es_correcto = respuesta_user == correcta
            
        elif p["respuesta"]["tipo"] == "numero":
            try:
                respuesta_user = int(input("👉 Escribe tu respuesta numérica: "))
            except:
                respuesta_user = None
            correcta = p["respuesta"]["correcta"]
            es_correcto = respuesta_user == correcta
            
        else:  # texto
            respuesta_user = input("👉 Escribe tu respuesta: ").lower().strip()
            correcta = p["respuesta"]["correcta"]
            es_correcto = respuesta_user == correcta
        
        # ===== FEEDBACK =====
        if es_correcto:
            aciertos += 1
            puntaje_obtenido += PUNTOS_POR_ACIERTO
            reaccion = random.choice(REACCIONES["bien"])
            print(f"\n{reaccion} ¡CORRECTO! +{PUNTOS_POR_ACIERTO} puntos")
            # Actualizar estadísticas del problema
            for prob in problemas_juego:
                if prob["id"] == p["id"]:
                    prob["aciertos"] = prob.get("aciertos", 0) + 1
                    break
        else:
            reaccion = random.choice(REACCIONES["mal"])
            print(f"\n{reaccion} La respuesta correcta era: {correcta}")
        
        respuestas.append({
            "problema": p["titulo"],
            "tu_respuesta": respuesta_user,
            "correcta": correcta,
            "acertaste": es_correcto
        })
        
        time.sleep(1.5)
    
    # ===== CALIFICACIÓN FINAL =====
    porcentaje = round((aciertos / cantidad) * 100, 2)
    
    # Guardar en el historial del alumno
    alumnos[nombre]["partidas"] = alumnos[nombre].get("partidas", 0) + 1
    alumnos[nombre]["puntaje_total"] = alumnos[nombre].get("puntaje_total", 0) + puntaje_obtenido
    
    # Guardar por área
    if area_juego != "sorpresa":
        if area_juego not in alumnos[nombre]["areas"]:
            alumnos[nombre]["areas"][area_juego] = {"aciertos": 0, "total": 0, "porcentaje": 0}
        
        alumnos[nombre]["areas"][area_juego]["aciertos"] += aciertos
        alumnos[nombre]["areas"][area_juego]["total"] += cantidad
        antiguo_porcentaje = alumnos[nombre]["areas"][area_juego].get("porcentaje", 0)
        nuevo_porcentaje = (alumnos[nombre]["areas"][area_juego]["aciertos"] / 
                           alumnos[nombre]["areas"][area_juego]["total"]) * 100
        alumnos[nombre]["areas"][area_juego]["porcentaje"] = round(nuevo_porcentaje, 1)
    
    # Subir de nivel cada 100 puntos
    nuevo_nivel = 1 + (alumnos[nombre]["puntaje_total"] // 100)
    if nuevo_nivel > alumnos[nombre].get("nivel", 1):
        alumnos[nombre]["nivel"] = nuevo_nivel
        print(f"\n🎊 ¡SUBISTE DE NIVEL! Ahora eres nivel {nuevo_nivel}")
    
    # Medallas especiales
    if porcentaje == 100 and cantidad >= 5:
        if area_juego != "sorpresa":
            medalla = f"🏅 Genio de {AREAS[area_juego]['nombre']}"
            if medalla not in alumnos[nombre].get("medallas", []):
                alumnos[nombre]["medallas"].append(medalla)
                print(f"🌟 ¡MEDALLA ESPECIAL! {medalla}")
    
    if aciertos >= 8:
        medalla_racha = "🔥 Racha de Oro"
        if medalla_racha not in alumnos[nombre].get("medallas", []):
            alumnos[nombre]["medallas"].append(medalla_racha)
            print(f"🌟 ¡MEDALLA! {medalla_racha}")
    
    # Guardar en ranking
    ranking["puntaje_total"][nombre] = alumnos[nombre]["puntaje_total"]
    if "medallas" in alumnos[nombre]:
        ranking["medallas"][nombre] = alumnos[nombre]["medallas"]
    
    # Mostrar resultados
    os.system('cls' if os.name == 'nt' else 'clear')
    print("🏆" * 20)
    print(f"   📊 ¡PARTIDA FINALIZADA, {nombre}!")
    print("🏆" * 20)
    print(f"✅ Aciertos: {aciertos} de {cantidad}")
    print(f"📈 Porcentaje: {porcentaje}%")
    print(f"⭐ Puntos obtenidos: {puntaje_obtenido}")
    print(f"🏅 Puntaje total acumulado: {alumnos[nombre]['puntaje_total']}")
    print(f"📚 Nivel actual: {alumnos[nombre]['nivel']}")
    
    # Calificación cualitativa
    print("\n" + "="*40)
    if porcentaje == 100:
        print("🌟 ¡PERFECTO! Eres un genio absoluto 🎉")
    elif porcentaje >= 80:
        print("⭐ ¡Excelente! Muy buen trabajo 👏")
    elif porcentaje >= 60:
        print("👍 ¡Bien hecho! Sigue practicando 💪")
    elif porcentaje >= 40:
        print("📖 Puedes mejorar, repasa los temas 🤔")
    else:
        print("💪 No te rindas, pide ayuda al docente y vuelve a intentarlo 🤗")
    
    # Mostrar medallas obtenidas
    if alumnos[nombre].get("medallas"):
        print(f"\n🏅 Tus medallas: {', '.join(alumnos[nombre]['medallas'])}")
    
    # Guardar todo
    guardar_problemas(problemas)
    guardar_alumnos(alumnos)
    guardar_ranking(ranking)
    
    input("\nPresiona Enter para volver al menú...")

# ========== MENÚ PRINCIPAL ==========
def main():
    problemas, alumnos, ranking = cargar_datos()
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("🌈" * 25)
        print("   🧸 APRENDE CON AVENTURAS - INSTITUCIÓN EDUCATIVA")
        print("🌈" * 25)
        print("\n📚 Áreas disponibles:")
        for area, info in AREAS.items():
            cant = len(problemas.get(area, []))
            print(f"   {info['emoji']} {info['nombre']}: {cant} problemas")
        
        print("\n" + "="*50)
        print("1. 🧒 Soy Alumno (Jugar)")
        print("2. 👨‍🏫 Soy Docente (Gestionar)")
        print("3. 📊 Ver mi progreso (Alumnos)")
        print("4. 🏆 Ver Ranking institucional")
        print("5. 🚪 Salir")
        
        opcion = input("\n👉 Elige una opción: ")
        
        if opcion == "1":
            nombre = input("\n🧒 Escribe tu nombre: ").strip().capitalize()
            if nombre:
                jugar(problemas, alumnos, ranking, nombre)
            else:
                print("❌ Debes escribir un nombre")
                time.sleep(1)
                
        elif opcion == "2":
            menu_docente(problemas, alumnos, ranking)
            
        elif opcion == "3":
            nombre = input("🧒 Escribe tu nombre para ver tu progreso: ").strip().capitalize()
            if nombre in alumnos:
                print("\n" + "="*50)
                print(f"   📊 PROGRESO DE {nombre}")
                print("="*50)
                datos = alumnos[nombre]
                print(f"🏅 Puntaje total: {datos.get('puntaje_total', 0)} pts")
                print(f"📚 Nivel: {datos.get('nivel', 1)}")
                print(f"🎮 Partidas jugadas: {datos.get('partidas', 0)}")
                
                if "areas" in datos:
                    print("\n📊 Rendimiento por área:")
                    for area, info in datos["areas"].items():
                        if area in AREAS:
                            porcentaje = info.get("porcentaje", 0)
                            barra = "█" * int(porcentaje/10) + "░" * (10 - int(porcentaje/10))
                            print(f"   {AREAS[area]['emoji']} {area}: {barra} {porcentaje}%")
                
                if datos.get("medallas"):
                    print(f"\n🏅 Medallas: {', '.join(datos['medallas'])}")
                input("\nPresiona Enter...")
            else:
                print("❌ Alumno no encontrado. ¡Juega primero!")
                time.sleep(1)
                
        elif opcion == "4":
            ver_ranking(ranking)
            
        elif opcion == "5":
            print("\n👋 ¡Hasta luego! Sigue aprendiendo cada día.")
            guardar_problemas(problemas)
            guardar_alumnos(alumnos)
            guardar_ranking(ranking)
            break
        else:
            print("⚠️ Opción no válida")
            time.sleep(1)

if __name__ == "__main__":
    main()