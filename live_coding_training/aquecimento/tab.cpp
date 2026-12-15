#include <bits/stdc++.h>

using namespace std;

#define endl '\n'

int main() {
  // Begin
  int N;

  cin >> N;

  for (int i = 1; i <= 10; i++) {
    printf("%d x %d = %d\n", i, N, i * N);
  }

  // End
  return 0;
}