#include <stdio.h>

// Function to compute (base^exp) % mod
int power(int base, int exp, int mod) {
    int result = 1;
    for(int i = 0; i < exp; i++) {
        result = (result * base) % mod;
    }
    return result;
}

int main() {
    int p = 23;   // Prime number
    int g = 5;    // Primitive root

    int a = 6;    // Private key of User A
    int b = 15;   // Private key of User B

    // Public keys
    int A = power(g, a, p);
    int B = power(g, b, p);

    // Secret keys
    int keyA = power(B, a, p);
    int keyB = power(A, b, p);

    printf("Public Key of A: %d\n", A);
    printf("Public Key of B: %d\n", B);

    printf("Secret Key for A: %d\n", keyA);
    printf("Secret Key for B: %d\n", keyB);

    return 0;
}