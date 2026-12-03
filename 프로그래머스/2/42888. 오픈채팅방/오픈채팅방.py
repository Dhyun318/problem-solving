# 오픈 채팅방 닉네임 설정후 참여 or 채팅방에서 변경
# 닉변 하면 기존 닉네임으로 남은 기록도 새 닉으로 바뀜 # 중복 닉 허용
# Enter, Leave, Change 공백으로 구분 대소문자 + 숫자
# Enter uid1234 Muzi
# Leave uid1234
# Change uid1234 Muzi

# 닉네임 변경한 기록 record
def solution(record):
    answer = []
    
    records = []
    uid = {}
    # .split() 리스트에 저장 0 커맨드, 1 유저아이디, 2 닉네임
    for item in record:
        spilt_item = item.split()
        
        records.append(spilt_item)

    # for으로 해시로 uid와 닉네임 정의
    for item in records:
        
        if item[0] != "Leave":
            uid[item[1]] = item[2]
            
    # Enter, Leave, Change에 따른 출력 메시지
    for item in records:
        text = str()
        if item[0] == "Enter":
            
            text = uid[item[1]] + "님이 들어왔습니다."
            answer.append(text)
            
        if item[0] == "Leave":
            
            text = uid[item[1]] + "님이 나갔습니다."
            answer.append(text)
    
    # 방을 개설한 사람이 보는 메시지 
    return answer