# Conversor PDF → Markdown

Este repositorio contiene un script sencillo para convertir archivos PDF a Markdown usando la herramienta `MarkItDown`.

Contenido:
- `Code/conversor.py`: script principal que procesa PDFs dentro de la carpeta `Input` y guarda los `.md` resultantes en `Output`.

Requisitos
- Python 3.8 o superior (recomendado 3.10+).
 - Paquetes de Python: `markitdown[all]` (el script importa `MarkItDown` desde este paquete).

Instalación (Windows / macOS / Linux)
1. Instala Python: descarga e instala desde https://www.python.org/ (asegúrate de marcar "Add Python to PATH" en Windows).
2. Abre una terminal en la raíz del proyecto.
3. Crear y activar un entorno virtual (recomendado):

   - Windows (PowerShell):

     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

   - Windows (cmd):

     ```cmd
     python -m venv .venv
     .\.venv\Scripts\activate.bat
     ```

   - macOS / Linux:

     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

4. Instalar dependencias:

  Recomendación general: usa `python -m pip` para garantizar que `pip` corresponde a la versión de `python` que ejecutarás.

  A) Con entorno virtual (recomendado)

  - Crear y activar el entorno (ejemplo PowerShell):

    ```powershell
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```

  - Instalar todas las dependencias de una vez:

    ```bash
    python -m pip install -r requirements.txt
    ```

  - O instalar sólo `markitdown[all]`:

    ```bash
    python -m pip install "markitdown[all]"
    ```

  B) Sin entorno virtual (instalación directa para usuarios que no usan entornos)

  - Instalar para el usuario actual (no requiere permisos de administrador):

    ```bash
    python -m pip install --user "markitdown[all]"
    ```

  - O instalar globalmente (puede requerir `sudo` en macOS/Linux):

    ```bash
    python -m pip install "markitdown[all]"
    ```

  Notas:
  - `requirements.txt` ya contiene `markitdown[all]`, por eso `pip install -r requirements.txt` instala la opción "all".
  - Instalar sin entorno virtual instala paquetes en tu instalación global o de usuario de Python: hazlo sólo si entiendes las implicaciones de versión y permisos.

Estructura de carpetas
- `Code/` — contiene `conversor.py`.
- `Input/` — coloca aquí los archivos `.pdf` que quieres convertir.
- `Output/` — destino donde se guardarán los archivos `.md` generados.

Uso
1. Coloca los PDFs dentro de la carpeta `Input` (una por proyecto o lote).
2. Ejecuta el script desde la raíz del repositorio:

   ```bash
   python Code/conversor.py
   ```

   - El script por defecto usa `./Input` y `./Output`. Puedes modificar las constantes `CARPETA_ORIGEN` y `CARPETA_DESTINO` dentro de `Code/conversor.py` si necesitas rutas distintas.

Posibles problemas y soluciones
- Error al importar `markitdown`: asegúrate de haber activado el entorno virtual y de instalar `markitdown` con `pip`.
- Si `markitdown` no está disponible en PyPI o es un módulo local, revisa si el paquete debería estar incluido en el proyecto o contacta al autor del script.
- Permisos/encoding: los archivos `.md` se guardan con UTF-8; si ves caracteres extraños, verifica la configuración de tu editor.

Notas
- `Code/conversor.py` utiliza internamente `MarkItDown.convert(ruta_pdf)` y escribe `resultado.text_content`. Si necesitas otro formato o más metadatos, edita el script.
- Este README explica cómo configurar y ejecutar el script; no modifica dependencias automáticamente.

 ---
