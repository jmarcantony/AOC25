#include <stdio.h>

#define lines 496

int abs(int x) {
  if (x < 0) return -1*x;
  return x;
}

int main(void) {
  int coords[lines][2];
  for (int i = 0; i < lines; i++) {
    scanf("%d,%d", &coords[i][1], &coords[i][0]);
  }
  int max = 0;
  for (int i = 0; i < lines; i++) {
    for (int j = 0; j < lines; j++) {
      if (i == j) continue;
      int a = (abs(coords[i][0]-coords[j][0])+1)*(abs(coords[i][1]-coords[j][1])+1);
      if (max < a) max = a;
    }
  }
  printf("%d\n", max);
  return 1;
}
