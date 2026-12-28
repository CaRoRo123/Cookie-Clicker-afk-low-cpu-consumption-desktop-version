#include <stdio.h>
#include <windows.h>

int main(void) {
    POINT posicion;

    printf("Mueve el cursor para ver sus coordenadas. Pulsa Ctrl+C para salir.\n\n");

    for (;;) {
        if (GetCursorPos(&posicion)) {
            printf("\rCoordenadas actuales -> X: %ld  Y: %ld   ",
                   (long)posicion.x, (long)posicion.y);
            fflush(stdout);
        }
        Sleep(100);
    }

    return 0;
}
