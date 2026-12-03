# 숫자입력 왼손 엄지 * 오른손 엄지 '#' 시작
# 엄지손가락은 상하좌우 4가지 거리 1
# 1, 4, 7 왼손 3, 6, 9 오른손 2, 5, 8, 0은 가까운 손 같으면 메인 손

# 누를 번호 # 메인 손
def solution(numbers, hand):
    answer = ''
    
    # 시작 위치 left_loc
    left_loc = 10
    
    # 시작 위치 right_loc
    right_loc = 12
    
    L_move = 1
    R_move = 1
    
    # for 
    for num in numbers:
        
        # 147면 왼손 # 왼손 위치 업데이트 
        if num == 1 or num == 4 or num == 7:
            answer = answer + 'L'
            left_loc = num
            L_move = 1
    
        # 369면 오른손 # 오른손 위치 업데이트 
        elif num == 3 or num == 6 or num == 9:
            answer = answer + 'R'
            right_loc = num
            R_move = 1
            
        elif num == 2 or num == 5 or num == 8 or num == 0:
        # 2580은 거리 짧은손 # 가로는 한칸 고정 세로 길이 차이만 비교
        # 몫끼리 비교해서 거리 구하기
            if num == 0:
                num = 11

            if abs(left_loc // 3 - num // 3) + L_move > abs((right_loc - 1) // 3 - num // 3) + R_move:
                answer = answer + 'R'
                right_loc = num
                R_move = 0
                
            elif abs(left_loc // 3 - num // 3) + L_move < abs((right_loc - 1) // 3 - num // 3)+ R_move:
                answer = answer + 'L'
                left_loc = num
                L_move = 0
                
            # 같으면 hand
            else:
                if hand == 'right':
                    answer = answer + 'R'
                    right_loc = num
                    R_move = 0
                
                if hand == 'left':
                    answer = answer + 'L'
                    left_loc = num
                    L_move = 0

    return answer