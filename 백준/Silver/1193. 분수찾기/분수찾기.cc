#include<stdio.h>
int main()
{
	int x;
	scanf("%d", &x);
	int line = 1;
	while (x > line)
	{
		x -= line;
		line += 1;
	}
	int up, down;
	if (line % 2 == 0)
	{
		up = x;
		down = line - x + 1;
	}
	else
	{
		up = line - x + 1;
		down = x;
	}
	printf("%d", up);
	printf("/");
	printf("%d", down);
    return 0;
}