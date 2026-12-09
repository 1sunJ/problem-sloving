arr = []
for i in range(5) :
    N = list(input())
    arr.append(N)
for i in range(15) :
    for j in range(5) :
        if len(arr[j]) > i :
            print(arr[j][i], end = "")
    