def solution(n, k):
    k1 = n // 10
    k = max(k - k1, 0)
    answer = k * 2000 + n * 12000
    return answer