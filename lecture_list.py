# 빈 딕셔너리 초기화
subjects_dict = {}

# 사용자 입력 반복
while True:
    # 사용자로부터 과목 이름과 ID 입력 받기
    subject_name = input("과목 이름을 입력하세요(종료하려면 '종료' 입력): ")
    if subject_name == '종료':
        break
    subject_id = input(f"{subject_name}의 ID를 입력하세요: ")

    # 딕셔너리에 과목 이름과 ID 추가
    subjects_dict[subject_name] = subject_id

    print(f"{subject_name}이(가) 성공적으로 추가되었습니다.")

# 최종 딕셔너리 출력
print("\n최종 과목 리스트:")
for subject, id in subjects_dict.items():
    print(f"과목: {subject}, ID: {id}")
