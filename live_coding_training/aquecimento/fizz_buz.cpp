#include <bits/stdc++.h>

using namespace std;

int main() {
  int A, B;

  cin >> A >> B;

  int maior = max(A, B);
  int menor = min(A, B);

  bool is_multiplo = maior % menor == 0;

  cout << (is_multiplo ? "Sao Multiplos\n" : "Nao sao Multiplos\n");

  return 0;
}