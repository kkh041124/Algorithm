#include <stdio.h>
int main()
{
	int t;
	scanf("%d", &t);
	for (int i = 0;i < t;i++)
	{
		int a, b;
		scanf("%d %d", &a, &b);
		int c = a;
		for (int j = 1;j < b;j++)
		{
			c = c*a%10;
		}
		if (c % 10 == 0)
			printf("%d\n",10);
		else
		{
			printf("%d\n", c % 10);
		}
	}
}