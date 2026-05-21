import os
import sys
from markitdown import MarkItDown

def convertir_pdfs_a_markdown(carpeta_entrada, carpeta_salida):
    # Inicializamos la herramienta de Microsoft
    md = MarkItDown()
    
    # Nos aseguramos de que la carpeta de destino exista
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)
        print(f"📁 Carpeta de salida creada en: {carpeta_salida}")

    # Listamos los archivos de la carpeta de origen
    archivos = [f for f in os.listdir(carpeta_entrada) if f.lower().endswith('.pdf')]
    
    if not archivos:
        print(f"⚠️ No se encontraron archivos .pdf en '{carpeta_entrada}'.")
        return

    print(f"🚀 Se encontraron {len(archivos)} PDFs para procesar.\n")

    for index, archivo_pdf in enumerate(archivos, 1):
        ruta_pdf = os.path.join(carpeta_entrada, archivo_pdf)
        nombre_base = os.path.splitext(archivo_pdf)[0]
        ruta_md = os.path.join(carpeta_salida, f"{nombre_base}.md")
        
        print(f"[{index}/{len(archivos)}] Procesando: {archivo_pdf}...")
        
        try:
            # Realizamos la conversión mágica
            resultado = md.convert(ruta_pdf)
            
            # Guardamos el resultado en texto UTF-8
            with open(ruta_md, "w", encoding="utf-8") as f:
                f.write(resultado.text_content)
                
            print(f"  ✅ Guardado: {nombre_base}.md")
        except Exception as e:
            print(f"  ❌ Error al convertir {archivo_pdf}: {e}")

if __name__ == "__main__":
    # Puedes cambiar estas rutas por las que tú quieras
    # Por ejemplo: './pistas_unex' o tus carpetas de asignaturas
    CARPETA_ORIGEN = "./Input"
    CARPETA_DESTINO = "./Output"
    
    convertir_pdfs_a_markdown(CARPETA_ORIGEN, CARPETA_DESTINO)
    print("\n🎉 ¡Proceso finalizado!")