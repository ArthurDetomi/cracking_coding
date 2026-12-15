#include <bits/stdc++.h>

using namespace std;

#define MAX 47

int main() {
  array<unsigned int, MAX> arr = {0, 1};

  for (int i = 2; i < MAX; i++) {
    arr[i] = arr[i - 1] + arr[i - 2];
  }

  int N;

  scanf("%u", &N);

  for (int i = 0; i < N; i++) {

    printf("%u", arr[i]);

    if (i != N - 1) {
      printf(" ");
    }
  }
  printf("\n");

  return 0;
}