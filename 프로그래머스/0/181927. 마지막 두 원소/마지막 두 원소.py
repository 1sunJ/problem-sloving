def solution(arr):
    a = arr[-1]
    b = arr[-2]
    return arr + [a - b if a > b else a * 2]