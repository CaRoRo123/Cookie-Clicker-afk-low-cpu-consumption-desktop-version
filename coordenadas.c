#include <stdio.h>
#include <windows.h>

int main(void) {
    POINT posicion;

    printf("Move the cursor to see its coordinates. Press Ctrl+C to exit.\n\n");

    for (;;) {
        if (GetCursorPos(&posicion)) {
            printf("\rCurrent coordinates -> X: %ld  Y: %ld   ",
                   (long)posicion.x, (long)posicion.y);
            fflush(stdout);
        }
        Sleep(100);
    }

    return 0;
}
