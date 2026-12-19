from collections import deque

DIR = ((-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R'))

N, M = map(int, input().split())
mtx = [list(input()) for _ in range(N)]

ri, rj, bi, bj = None, None, None, None
dest = None
for i in range(N) :
    for j in range(M) :
        if mtx[i][j] == 'R' :
            ri = i
            rj = j
        if mtx[i][j] == 'B' :
            bi = i
            bj = j
        if mtx[i][j] == 'O' :
            dest = (i, j)

que = deque([(ri, rj, bi, bj, 0, [])]) # ()
visited = set() # (ri, rj, bi, bj) 좌표 셋
visited.add((ri, rj, bi, bj))

isFound = False
answer = 15
answer2 = None
while que :
    rri, rrj, bbi, bbj, cnt, dirList = que.popleft()

    # 기울임 탐색 -> 4 ways
    for di, dj, dir in DIR :
        
        # 레드 이동, 블루 이동 -> 이동 후 조정
        rDist, bDist = 0, 0
        nri, nrj = rri, rrj
        nbi, nbj = bbi, bbj
        while True :
            if mtx[nri + di][nrj + dj] == '#' :
                break

            nri, nrj = nri + di, nrj + dj
            rDist += 1
            if mtx[nri][nrj] == 'O' :
                break
        
        while True :
            if mtx[nbi + di][nbj + dj] == '#' :
                break

            nbi, nbj = nbi + di, nbj + dj
            bDist += 1
            if mtx[nbi][nbj] == 'O' :
                break

        if (nbi, nbj) == dest :
            continue

        if (nri, nrj) == dest :
            isFound = True
            answer = min(answer, cnt + 1)
            answer2 = dirList[::] + [dir]

        if nri == nbi and nrj == nbj :
            if rDist > bDist :
                nri -= di
                nrj -= dj
            else :
                nbi -= di
                nbj -= dj

        if not (nri, nrj, nbi, nbj) in visited and cnt < 9 :
             visited.add((nri, nrj, nbi, nbj))
             que.append((nri, nrj, nbi, nbj, cnt + 1, dirList[::] + [dir]))

    if isFound :
        break

if not isFound :
    print(-1)
else :
    print(answer)
    print(*answer2, sep = '')