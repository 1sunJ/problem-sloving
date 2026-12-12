N = int(input())

new = 0
if N < 10 :
    N *= 10

new = (N % 10) * 10 + (N // 10 + N % 10) % 10
answer = 1

while new != N :
    answer += 1
    new = (new % 10) * 10 + (new // 10 + new % 10) % 10
    # print("!!", answer, new)
    # if answer == 10 : break

print(answer)