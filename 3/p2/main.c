#include <stdio.h>

#define BANKS 200
#define SIZE 100

long long int powr(int base, int exp) {
  long long int t = 1;
  if (exp == 0) return 1;
  while (exp != 0) {
    t *= base;
    exp--;
  }
  return t;
}

int main(void) {
  long long int total = 0;
  for (int i = 0; i < BANKS; i++) {
    int bank[SIZE];
    int joltage[12];
    int indexes[12];
    int z = 0;
    int j = 0;
    while (j < SIZE) {
      int c = getc(stdin)-48;
      if (c > 9 || c <0) continue;
      bank[j] = c;
      j++;
    }
    while (z != 12) {
      int x = bank[0];
      int xi = 0;
      if (z != 0) {
        x = bank[indexes[z-1]+1];
        xi = indexes[z-1]+1;
      }
      for (int j = xi; j < SIZE-(12-(z+1)); j++) {
        if (bank[j] > x) {
          x = bank[j];
          xi = j;
        }
      }
      joltage[z] = x;
      indexes[z] = xi;
      z++;
    }
    long long int fin = 0;
    int m = 0;
    for (int k = 11; k >= 0; k--) {
      fin += powr(10,k)*joltage[m];
      m++;
    }
    total += fin;
  }
  printf("Total joltage: %lld\n", total);
  return 0;
}
