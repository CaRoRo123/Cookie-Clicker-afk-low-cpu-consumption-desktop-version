import time
import ctypes
import threading
from pathlib import Path
import cv2
import mss
import numpy as np


try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

# Center coordinates of the main cookie (adjust these for your display).
GALLETA_X, GALLETA_Y = 2201, 465

# Top-left and bottom-right corners of the golden-cookie search area.
X1, Y1 = 1928, 31
X2, Y2 = 3506, 1035
region = {"left": X1, "top": Y1, "width": X2 - X1, "height": Y2 - Y1}

# Configuration
INTERVALO_CLIC = 0.01       # Short click interval; adjust it for your computer if needed.
INTERVALO_BUSQUEDA = 0.8    # Search for a golden cookie every 0.8 seconds.
UMBRAL = 0.40               # Lower this if the template is not detected; too low may cause false positives.
ESCALAS = [0.6, 0.75, 0.9, 1.0, 1.15, 1.3]

user32 = ctypes.windll.user32
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
VK_F6 = 0x75
VK_ESCAPE = 0x1B

def click_en(x, y):
    user32.SetCursorPos(int(x), int(y))
    user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)


RUTA_GALLETA = Path(__file__).resolve().with_name("galleta.png")
plantilla_raw = cv2.imread(str(RUTA_GALLETA), cv2.IMREAD_UNCHANGED)
if plantilla_raw is None:
    raise FileNotFoundError(f"Could not find the reference image: {RUTA_GALLETA}")

plantilla_bgr = plantilla_raw[:, :, :3] if (len(plantilla_raw.shape) == 3 and plantilla_raw.shape[2] == 4) else plantilla_raw
h_orig, w_orig = plantilla_bgr.shape[:2]

mascara_base = np.zeros((h_orig, w_orig), dtype=np.uint8)
radio = int(min(h_orig, w_orig) * 0.42)
cv2.circle(mascara_base, (w_orig // 2, h_orig // 2), radio, 255, -1)


plantillas_preparadas = []
for escala in ESCALAS:
    nw, nh = int(w_orig * escala), int(h_orig * escala)
    tpl = cv2.resize(plantilla_bgr, (nw, nh), interpolation=cv2.INTER_AREA)
    msk = cv2.resize(mascara_base, (nw, nh), interpolation=cv2.INTER_NEAREST)
    plantillas_preparadas.append((nw, nh, tpl, msk))

# Shared state for the search thread.
activo = False
ejecutando = True
dorada_encontrada = None
lock = threading.Lock()

def hilo_busqueda():
    global dorada_encontrada
    with mss.mss() as sct:
        while ejecutando:
            if not activo:
                time.sleep(0.1)
                continue

            captura = sct.grab(region)
            imagen_bgr = cv2.cvtColor(np.array(captura), cv2.COLOR_BGRA2BGR)

            mejor_val = -1
            mejor_loc = None
            mejor_tam = (w_orig, h_orig)

            for nw, nh, tpl, msk in plantillas_preparadas:
                if nw > imagen_bgr.shape[1] or nh > imagen_bgr.shape[0]:
                    continue
                res = cv2.matchTemplate(imagen_bgr, tpl, cv2.TM_CCOEFF_NORMED, mask=msk)
                res = np.nan_to_num(res, nan=0.0, posinf=0.0, neginf=0.0)
                _, max_val, _, max_loc = cv2.minMaxLoc(res)
                if max_val > mejor_val:
                    mejor_val = max_val
                    mejor_loc = max_loc
                    mejor_tam = (nw, nh)

            if mejor_val >= UMBRAL and mejor_loc is not None:
                cx = X1 + mejor_loc[0] + (mejor_tam[0] // 2)
                cy = Y1 + mejor_loc[1] + (mejor_tam[1] // 2)
                with lock:
                    dorada_encontrada = (cx, cy, mejor_val)

            time.sleep(INTERVALO_BUSQUEDA)


t = threading.Thread(target=hilo_busqueda, daemon=True)
t.start()

print("Ready. F6: START/PAUSE | ESC: EXIT\n")

# Main click loop.
f6_anterior = False
while ejecutando:
    if user32.GetAsyncKeyState(VK_ESCAPE) & 0x8000:
        ejecutando = False
        print("\nProgram closed.")
        break

    f6_pulsada = bool(user32.GetAsyncKeyState(VK_F6) & 0x8000)
    if f6_pulsada and not f6_anterior:
        activo = not activo
        print(f"\nStatus: {'ACTIVE' if activo else 'PAUSED'}")
    f6_anterior = f6_pulsada

    if not activo:
        time.sleep(0.02)
        continue

    objetivo = None
    with lock:
        if dorada_encontrada is not None:
            objetivo = dorada_encontrada
            dorada_encontrada = None

    if objetivo is not None:
        dx, dy, sim = objetivo
        print(f"Golden cookie found! ({sim:.2f}) -> Clicking at ({dx}, {dy})")
        click_en(dx, dy)
        time.sleep(0.03)
    else:
        click_en(GALLETA_X, GALLETA_Y)
        time.sleep(INTERVALO_CLIC)
