import heapq

def solution(k, score):
    answer = []
    king = []
    for s in score:
        heapq.heappush(king, s)
        if len(king) > k:
            heapq.heappop(king)      
        answer.append(king[0])
    return answer