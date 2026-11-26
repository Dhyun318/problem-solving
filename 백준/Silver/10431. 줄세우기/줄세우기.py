# 키 순서대로 번호 부여, 항상 20명 같은 키 X
# 아무나 한명 맨 앞에 그 다음 맨 뒤에 줄세우면서 정렬 진행
# 자기 앞에 자기보다 작으면 그냥 그자리 유지 
# 앞에 큰 사람이 한명 이상 이면 그중 가장 앞으로 앞으로 쓰고 한칸씩 뒤로 미루기
# 

# 인풋 테스트 케이스 번호 
# T, 20개의 정수

#  케이스 번호 N

N = int(input())

for _ in range(N):
    tc, *heights = map(int, input().split())
    
    height_list = []
    cnt = 0

    for now_height in heights:
        

        # 앞에 큰 사람 있는지 확인
        # 앞에 큰 사람 없으면 유지
        if not height_list or max(height_list) < now_height:
            height_list.append(now_height)
            # 그대로 유지
            continue
        # 앞에 큰 사람 있으면 큰사람 가장 중 작은 사람 앞으로 보내기
        # cnt +1
        else:
            new_list = []
            for num in range(len(height_list)):
                if height_list[num] > now_height :
                    new_list = height_list[:num]
                    new_list.append(now_height)
                    new_list = new_list + height_list[num:]
                    break
            
            cnt = cnt + len(height_list) - num
            height_list = new_list
            

    print(tc, cnt)

