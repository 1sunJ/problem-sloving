N, M = map(int, input().split())
mtx = [list(input()) for _ in range(N)]

answer = 10000
for i in range(N - 7) :
    for j in range(M - 7) :
            
        # mtx[0][0] -> W
        result1 = 0
        for k in range(i, i + 8) :
            for l in range(j, j + 8) :
                if (k + l) % 2 == 0 and mtx[k][l] == 'B' :
                    result1 += 1
                elif (k + l) % 2 == 1 and mtx[k][l] == 'W' :
                    result1 += 1

        # mtx[0][0] -> B
        result2 = 0
        for k in range(i, i + 8) :
            for l in range(j, j + 8) :
                if (k + l) % 2 == 0 and mtx[k][l] == 'W' :
                    result2 += 1
                elif (k + l) % 2 == 1 and mtx[k][l] == 'B' :
                    result2 += 1

        answer = min(answer, result1, result2)

print(answer)