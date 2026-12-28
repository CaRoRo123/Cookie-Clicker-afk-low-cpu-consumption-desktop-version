# Cookie Clicker AFK (Desktop)

A lightweight Cookie Clicker automation script for Windows. It repeatedly clicks the main cookie and searches a selected screen area for a golden cookie using an image template. Press **F6** to start or pause automation, and **Esc** to exit.

> Use it with the game open on your own desktop. Coordinates and image matching depend on your display resolution, scaling, window layout, and the game's appearance, so calibrate them for your setup.

## Files

- `cookie.py`: the automation script and settings to calibrate.
- `galleta.png`: reference image used to find the golden cookie.
- `coordenadas.c`: optional C utility that displays the current cursor position.
- `requirements.txt`: Python dependencies.

## Requirements

- Windows 10 or 11.
- Python 3.10 or later.
- To build the optional utility: GCC (such as MinGW-w64) or Visual Studio Build Tools.

## Installation

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

If PowerShell blocks environment activation, install the dependencies without activating it:

```powershell
py -m pip install -r requirements.txt
```

## Calibrate the coordinates

1. Open Cookie Clicker and arrange the game window as you plan to use it.
2. Build and run `coordenadas.c` (see below). Place the cursor over the center of the main cookie and note its **X, Y** coordinates.
3. Place the cursor at the top-left and bottom-right corners of the area where a golden cookie can appear. Note both positions.
4. Open `cookie.py` and update `GALLETA_X`, `GALLETA_Y`, `X1`, `Y1`, `X2`, and `Y2`. Coordinates are screen pixels, with `(0, 0)` at the top-left corner.
5. If the golden cookie is not detected, check that `galleta.png` matches its current appearance and that the search region includes its spawn area. Adjust `UMBRAL` gradually: lowering it can cause false positives, while raising it can miss matches.

The script currently has example coordinates from a dual-monitor setup. They may not work on your display. `X1`, `Y1`, `X2`, and `Y2` describe the region's corners, not its width and height.

## Run

```powershell
py cookie.py
```

- **F6**: start or pause; the current state is printed in the console.
- **Esc**: close the program.

Keep the console open while the script runs. The game must remain visible in the configured region. You can adjust the click interval, search interval, matching threshold, and image scales in the `Configuration` section of `cookie.py`.

## C coordinate utility (optional)

With GCC/MinGW-w64:

```powershell
gcc coordenadas.c -o coordenadas.exe
.\coordenadas.exe
```

With the Visual Studio Developer Command Prompt:

```bat
cl /W4 coordenadas.c user32.lib
coordenadas.exe
```

Move the cursor to read its X and Y coordinates. Press **Ctrl+C** to exit. You do not need to build this utility to run `cookie.py`.

## Troubleshooting

- **`galleta.png` cannot be found:** keep the PNG next to `cookie.py`.
- **Clicks miss the cookie:** measure the center again with the C utility and check your Windows display scaling.
- **The golden cookie is not detected:** check the search region and update the template with a matching screenshot; adjust `UMBRAL` gradually.
- **F6 does not respond:** keep the console focused and make sure the script is still running.

## Dependencies

OpenCV for Python, MSS, and NumPy. See `requirements.txt`.
