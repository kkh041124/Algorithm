#include <stdio.h>
#include <string.h>
#define _CRT_SECURE_NO_WARNINGS

int main() {
	char n[11] = { NULL };
	int x;
	scanf("%s", n);
	for (int i = 0; i < strlen(n) - 1; i++) {
		for (int j=i;j < strlen(n);j++) {
			if (n[i] < n[j]) {
				x = n[i];
				n[i] = n[j];
				n[j] = x;
			}
		}
	}
	printf("%s",n);
	return 0;
}