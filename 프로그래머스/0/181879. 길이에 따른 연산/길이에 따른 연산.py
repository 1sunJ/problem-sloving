def solution(arr):
    if len(arr) >= 11 :
        return sum(arr)
    else :
        a = 1
        for x in arr :
            a *= x
        return a