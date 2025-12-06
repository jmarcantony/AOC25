#include <stdio.h>

#define BANKS 200
#define SIZE 100

int main(void) {
  int total = 0;
  for (int i = 0; i < BANKS; i++) {
    int bank[SIZE];
    int j = 0;
    while (j < SIZE) {
      int c = getc(stdin)-48;
      if (c > 9 || c <0) continue;
      bank[j] = c;
      j++;
    }
    int x = bank[0];
    int xi = 0;
    for (int j = 0; j < SIZE-1; j++) {
      if (bank[j] > x) {
        x = bank[j];
        xi = j;
      }
    }
    int y = bank[xi+1];
    int yi = xi+1;
    for (int j = xi+1; j < SIZE; j++) {
      if (bank[j] > y) {
        y = bank[j];
        yi = j;
      }
    }
    total += (10*x)+y;
  }
  printf("Total joltage: %d\n", total);
  return 0;
}
