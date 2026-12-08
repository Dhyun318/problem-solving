# 어떤 과학자가 발표한 논문 n
# h번 이상 인용된 논문이 h편 이상인 h의 최대값이 H-Index다 

# 논문 인용 횟수
def solution(citations):
    answer = []
    
    citations.sort()
    n = len(citations)
    
    # h: h 이상 논문 개수
    for h in range(len(citations) + 1):
        
        count = 0
        
        # h기준 모든 경우의 수 i 이상인지
        for i in citations:
            
            # h번 이상 인용된 논문이 h개
            if i >= h:
                count = count + 1
        
        # h번 이상 인용된 논문이 h편 이상이면 최댓값 갱신
        if count >= h:
            answer.append(h)
        

    return max(answer)

