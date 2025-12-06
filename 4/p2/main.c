#include <stdio.h>

#define ROWS 136
#define COLS 136

char grid[ROWS][COLS];

int isValid(int x, int y) {
  if (x >= ROWS || x < 0 || y >= COLS || y < 0) return 0;
  return 1;
}

int countNeigh(int i, int j) {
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

int toRemove() {
  int count = 0;
  int toBlank[ROWS*COLS][2];
  int z = 0;
  for (int i = 0; i < ROWS; i++) {
    for (int j = 0; j < COLS; j++) {
      if (grid[i][j] == '@') {
        if (countNeigh(i, j)) {
          toBlank[z][0] = i;
          toBlank[z][1] = j;
          z++;
          count++;
        }
      }
    }
  }
  for (int i = 0; i < z; i++) {
    grid[toBlank[i][0]][toBlank[i][1]] = 'x';
  }
  return count;
}

int main(void) {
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
  int total = 0;
  int r = toRemove();
  total = r;
  while (r != 0) {
    r = toRemove();
    total += r;
  }
  printf("Total: %d\n", total);
  return 0;
}
