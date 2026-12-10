# 1번: 임티플 가입자 최대 + 2번: 판매액 최대 (1번 우선)
# n명의 사용자들에게 이모티콘 m개를 할인 판매
# 할인율은 10%, 20%, 30%, 40% 
# 이모티콘 구매 비용의 합 vs 임티플 가입

# 구입 할인율, 자본 # 이모지 정가 

import sys

sys.setrecursionlimit(100000)

def solution(users, emoticons):
    
    answer = [0, 0]
    
    # 할인률 리스트 # 할인률 조합을 담을 리스트
    discount = [10, 20, 30, 40]
    rate = []
    
    end_cnt = len(emoticons)
    
    # 백트래킹
    def back(cnt):
        
        # 마지막 재귀
        if cnt == end_cnt:
            
            # user_cnt # total 초기 값
            user_cnt = 0
            total = 0
            
            # 임티플 가입자 + 판매액 구하기
            for user in users:
                money = 0
                for i in range(end_cnt):
                    
                    # 할인율 높으면
                    if rate[i] >= user[0]: 
                        money = money + emoticons[i] * (100 - rate[i]) // 100
                    
                # user[1] 이상이면 임티플 카운트
                if money >= user[1]:
                    user_cnt = user_cnt + 1

                # user[1] 보다 작으면 total
                else:
                    total = total + money
            
            # 임티플 가입자 최대 + 판매액 최대 인지 확인
            if [user_cnt, total] > answer:  
                
                # 업데이트
                answer[0] = user_cnt
                answer[1] = total
            
            # 아니면 리턴
            return
        
        # 여러 할인 조합 구하기
        for d in discount:
            rate.append(d)
            back(cnt + 1)
            rate.pop()
        
    back(0)
    
    # 입티플 가입 자수 임티 매출액
    return answer