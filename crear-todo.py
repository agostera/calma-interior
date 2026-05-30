import os
import zipfile
from pathlib import Path
from datetime import datetime

def crear_estructura_completa():
    print("🚀 Generando estructura de Calma Interior...")
    
    # Estructura de carpetas
    carpetas = [
        "CalmaInterior/01_EBOOK",
        "CalmaInterior/02_AUDIO",
        "CalmaInterior/03_VIDEO",
        "CalmaInterior/04_MARKETING",
        "CalmaInterior/05_LEGAL",
        "CalmaInterior/06_TEMPLATES",
        "CalmaInterior/07_INTERNATIONAL",
        "CalmaInterior/08_PRINT",
        "CalmaInterior/09_COVER"
    ]
    
    for carpeta in carpetas:
        Path(carpeta).mkdir(parents=True, exist_ok=True)
    
    # ==================== ARCHIVOS DE CONTENIDO ====================
    
    # 1. MANUSCRITO
    with open("CalmaInterior/01_EBOOK/Manuscrito_Completo.md", "w", encoding="utf-8") as f:
        f.write("""# CALMA INTERIOR
## Guía práctica de ejercicios para manejar el estrés y la ansiedad

**Autor:** [Tu Nombre]  
**Año:** 2026  

---

## ⚠️ DESCARGO DE RESPONSABILIDAD
Este libro tiene fines educativos. No sustituye asesoramiento profesional.

---

## 📑 ÍNDICE
1. Introducción
2. Entendiendo el estrés y la ansiedad
3. Respiración y relajación corporal
4. Mindfulness y atención plena
5. Movimiento consciente
6. Reestructuración cognitiva
7. Hábitos de fondo
8. Tu plan personalizado
9. Recursos
10. Conclusión

---

## 1. INTRODUCCIÓN
Bienvenido/a a Calma Interior. Este ebook ofrece herramientas prácticas para manejar el estrés en 2-10 minutos.

---

## 2. ENTENDIENDO EL ESTRÉS
**Estrés:** Respuesta a demanda externa.
**Ansiedad:** Respuesta a amenaza percibida.

---

## 3. RESPIRACIÓN 4-7-8
1. Inhala 4 segundos.
2. Retén 7 segundos.
3. Exhala 8 segundos.
4. Repite 4 veces.

---

## 4. MINDFULNESS
Escaneo corporal de 5 minutos para conectar con el presente.

---

## 5. MOVIMIENTO
Liberación de tensión en cuello y hombros.

---

## 6. COGNITIVO
Registro de pensamientos 3C: Captura, Cuestiona, Cambia.

---

## 7. HÁBITOS
Sueño, alimentación y límites digitales.

---

## 8. PLAN PERSONALIZADO
Elige 3 técnicas: Una para crisis, una para tensión, una para prevención.

---

## 9. RECURSOS
Apps: Insight Timer, Woebot.
Libros: El cuerpo lleva la cuenta.

---

## 10. CONCLUSIÓN
La calma se cultiva. Gracias por leer. 💙
""")

    # 2. AUDIOS
    with open("CalmaInterior/02_AUDIO/Scripts_Audio.txt", "w", encoding="utf-8") as f:
        f.write("""🎧 AUDIO 1 (1 min): "Respiro y Vuelvo"
Cierra los ojos. Inhala 1-2-3-4. Sostén 1-2. Exhala 1-2-3-4.

🎧 AUDIO 2 (3 min): "Pausa Activa"
Siéntate. Observa tu respiración. Escanea tu cuerpo.

🎧 AUDIO 3 (5 min): "Cierre del Día"
Acuéstate. Suelta preocupaciones. Descansa.
""")

    # 3. VIDEOS
    with open("CalmaInterior/03_VIDEO/Scripts_Video.txt", "w", encoding="utf-8") as f:
        f.write("""🎬 VIDEO 1: "Ansiedad 3 AM" (30s)
Hook: ¿Ansiedad 3 AM? Demo 4-7-8. CTA: Link en bio.

🎬 VIDEO 2: "Grounding Trabajo" (25s)
Hook: Grounding 20s. Demo 5-4-3-2-1.

🎬 VIDEO 3: "Error Común" (35s)
Hook: Deja de luchar. Alternativa: Observar.

🎬 VIDEO 4: "21 Días" (40s)
Hook: Antes vs Después. Transición. Rutina.
""")

    # 4. MARKETING
    with open("CalmaInterior/04_MARKETING/Copy_Redes.txt", "w", encoding="utf-8") as f:
        f.write("""📧 EMAIL: Asunto: Tu caja de herramientas contra el estrés.
📱 INSTAGRAM: Si 'solo respira' no funciona... Link en bio.
💼 LINKEDIN: Productividad sin regulación es insostenible.
""")

    # 5. LEGAL
    with open("CalmaInterior/05_LEGAL/Disclaimer.txt", "w", encoding="utf-8") as f:
        f.write("""⚠️ DESCARGO: Fines educativos. No sustituye terapia.
© 2026 [Tu Nombre].
""")

    # 6. TEMPLATES
    with open("CalmaInterior/06_TEMPLATES/Seguimiento.txt", "w", encoding="utf-8") as f:
        f.write("""📊 SEGUIMIENTO SEMANAL
| Día | Técnica | Antes | Después | Notas |
|-----|---------|-------|---------|-------|
| Lun |         |       |         |       |
""")

    # 7. INTERNATIONAL
    with open("CalmaInterior/07_INTERNATIONAL/English_Version.txt", "w", encoding="utf-8") as f:
        f.write("""📘 INNER CALM (English)
Practical toolkit for stress management.
Keywords: stress management, anxiety relief.
""")

    # 8. PRINT
    with open("CalmaInterior/08_PRINT/Configuracion.txt", "w", encoding="utf-8") as f:
        f.write(""" IMPRESIÓN
Tamaño: 6x9". Márgenes: Interior 0.375".
PDF, 300 DPI. Papel Crema.
""")

    # 9. COVER
    with open("CalmaInterior/09_COVER/Especificaciones.txt", "w", encoding="utf-8") as f:
        f.write("""🎨 PORTADA
1600x2560 px. JPG.
Título: Montserrat Bold. Colores: Verde/Arena.
""")

    # README
    with open("CalmaInterior/README.txt", "w", encoding="utf-8") as f:
        f.write(""" CALMA INTERIOR - INSTRUCCIONES
1. Edita el manuscrito en 01_EBOOK.
2. Graba audios y videos.
3. Diseña portada en Canva.
4. Publica en KDP.
¡Éxito! 🚀
""")

    print("✅ Archivos creados.")
    
    # CREAR ZIP
    nombre_zip = "CalmaInterior_Completo.zip"
    with zipfile.ZipFile(nombre_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk("CalmaInterior"):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, "CalmaInterior")
                zipf.write(file_path, arcname)
    
    # LIMPIAR CARPETA TEMPORAL
    import shutil
    shutil.rmtree("CalmaInterior")
    
    print(f"\n🎉 ¡LISTO!")
    print(f"📦 ZIP creado: {nombre_zip}")
    print("👉 Haz clic derecho en el archivo ZIP en la barra lateral izquierda y selecciona 'Download'.")

if __name__ == "__main__":
    crear_estructura_completa()
