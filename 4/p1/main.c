#include <stdio.h>

#define ROWS 136
#define COLS 136

int isValid(int x, int y) {
  if (x >= ROWS || x < 0 || y >= COLS || y < 0) return 0;
  return 1;
}

int countNeigh(char grid[ROWS][COLS], int i, int j) {
  int count = 0;
  for (int x = -1; x <= 1; x++) {
    for (int y = -1; y <= 1; y++) {
      if (x == 0 && y == 0) continue;
      int p = x+i;
      int q = y+j;
      if (!isValid(p, q)) continue;
      if (grid[p][q] == '@') count++;
    }
  }
  if (count < 4) return 1;
  return 0;
}

int main(void) {
  char grid[ROWS][COLS];
  for (int i = 0; i < ROWS; i++) {
    int j = 0;
    while (j < ROWS) {
      char c;
      scanf("%c", &c);
      if (c == '\n') continue;
      grid[i][j] = c;
      j++;
    }
  }
  int count = 0;
  for (int i = 0; i < ROWS; i++) {
    for (int j = 0; j < COLS; j++) {
      if (grid[i][j] == '@') {
        if (countNeigh(grid, i, j)) {
          count++;
        }
      }
    }
  }
  printf("No. accesible positions: %d\n", count);
}
