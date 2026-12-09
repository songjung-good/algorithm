def solution(num_list):
    answer = [num_list[-1-n] for n in range(len(num_list))]
    return answer