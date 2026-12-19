#include <stdio.h>

int main() {
	int N;
	scanf("%d", &N);

	// 턴 첫 번째가 N/1 인지 1/N 인지 => 짝수 턴 : 1/N || 홀수 턴 : N/1
	int turn = 1;
	int turnN = 0;
	int i = 1;
	while (1) {
		if (N <= turnN + i)
			break;
		turn++;
		turnN += i;
		i++;
	}

	int reminderN = N - turnN-1;
	if (turn % 2 == 0) {
		printf("%d/%d", 1 + reminderN, turn - reminderN);
	}
	else {
		printf("%d/%d", turn - reminderN, 1 + reminderN);
	}
	
	return 0;
}