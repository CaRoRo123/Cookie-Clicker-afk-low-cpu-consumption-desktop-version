# Cookie Clicker AFK (escritorio)

Pequeño automatizador para Cookie Clicker en Windows. Hace clic repetidamente en la galleta principal y busca una galleta dorada en una zona de la pantalla mediante una plantilla de imagen. **F6** activa o pausa el automatizador; **Esc** lo cierra.

> Úsalo con el juego abierto en tu propio escritorio. Las coordenadas y la imagen dependen de tu resolución, escala de pantalla, posición de ventanas y aspecto del juego; tendrás que calibrarlas para tu equipo.

## Archivos

- `cookie.py`: automatizador y valores que debes calibrar.
- `galleta.png`: imagen de referencia usada para reconocer la galleta dorada.
- `coordenadas.c`: utilidad opcional en C que muestra la posición actual del cursor.
- `requirements.txt`: dependencias de Python.

## Requisitos

- Windows 10/11.
- Python 3.10 o posterior.
- Para compilar la utilidad opcional: GCC (por ejemplo, MinGW-w64) o Visual Studio Build Tools.

## Instalación

Abre PowerShell en esta carpeta y ejecuta:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno, puedes instalar las dependencias sin activarlo:

```powershell
py -m pip install -r requirements.txt
```

## Calibrar las coordenadas

1. Abre Cookie Clicker y coloca la ventana y el juego como los dejarás al usar el automatizador.
2. Compila y ejecuta `coordenadas.c` (pasos abajo). Pon el cursor sobre el centro de la galleta principal y apunta sus coordenadas **X, Y**.
3. Pon el cursor en las esquinas superior izquierda e inferior derecha del área donde puede aparecer la galleta dorada. Apunta ambas posiciones.
4. Abre `cookie.py` y actualiza `GALLETA_X`, `GALLETA_Y`, `X1`, `Y1`, `X2` y `Y2` con esos valores. Las coordenadas son píxeles de pantalla, con el origen `(0, 0)` en la esquina superior izquierda.
5. Si la detección no encuentra la galleta dorada, revisa que `galleta.png` corresponda a su aspecto actual y que la región incluya el área de aparición. Puedes ajustar `UMBRAL` con cuidado: bajarlo puede producir falsos positivos; subirlo puede omitir coincidencias.

El script trae coordenadas de ejemplo de una configuración de dos monitores. No se garantiza que funcionen en tu pantalla. La región se define con `X1`, `Y1`, `X2`, `Y2` como esquinas, no como ancho y alto.

## Ejecutar

```powershell
py cookie.py
```

- **F6**: activar o pausar. El estado aparece en la consola.
- **Esc**: cerrar el programa.

Deja la consola abierta mientras lo usas. El juego debe permanecer visible en la región configurada. El intervalo de clic y búsqueda, el umbral y las escalas de imagen se pueden ajustar en la sección `Configuración` de `cookie.py`.

## Utilidad de coordenadas en C (opcional)

Con GCC/MinGW-w64:

```powershell
gcc coordenadas.c -o coordenadas.exe
.\coordenadas.exe
```

Con el Developer Command Prompt de Visual Studio:

```bat
cl /W4 coordenadas.c user32.lib
coordenadas.exe
```

Mueve el cursor para leer X e Y. Pulsa **Ctrl+C** para salir. No hace falta compilar esta utilidad para ejecutar `cookie.py`.

## Solución de problemas

- **No se encuentra `galleta.png`:** conserva el PNG junto a `cookie.py`.
- **Hace clic fuera de la galleta:** vuelve a medir el centro con la utilidad C y comprueba la escala de pantalla de Windows.
- **No detecta la galleta dorada:** comprueba la región y actualiza la plantilla con una captura compatible; ajusta `UMBRAL` gradualmente.
- **No responde F6:** deja activa la consola y asegúrate de que el script sigue ejecutándose.

## Dependencias

OpenCV para Python, MSS y NumPy. Consulta `requirements.txt`.
