def solution(cards1, cards2, goal):
    k = 0
    n = 0
    for i in range(len(goal)):
        if len(cards1) > k and goal[i] == cards1[k]:
            k += 1
        elif len(cards2) > n and goal[i] == cards2[n]:
            n += 1
        else :
            return "No"
    return "Yes"