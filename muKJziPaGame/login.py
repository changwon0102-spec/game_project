class LoginSystem:
    def __init__(self, correct_id, correct_pw):
        self.correct_id = correct_id
        self.correct_pw = correct_pw

    def login(self):
        for i in range(3):
            user_id = input("ID를 입력하세요 : ")
            user_pw = input("PASSWORD를 입력하세요 : ")
            if user_id ==  self.correct_id and user_pw == self.correct_pw:
                print("로그인에 성공하였습니다.")
                return True
            else:
                print(f"ID 또는 PASSWORD가 일치하지 않습니다. 남은 기회 : {2-i}")
        print("계정이 잠금 되었습니다.\n고객센터로 문의 해주세요.")
        return False


