# mukjzipa.py
import random

class MukJziPaGame:
    def __init__(self):
        self.choices = ["가위", "바위", "보"]
        self.turn = ""  # 현재 공격권 ('user' 또는 'computer')

    def get_choice(self):
        while True:
            user = input("가위/바위/보 중 하나를 입력하세요 : ")
            if user in self.choices:
                return random.choice(self.choices), user
            print("❌ 잘못된 입력입니다. 다시 입력해주세요.")

    def check_rps(self, computer, user):
        """가위바위보 승패 판정"""
        if user == computer:
            return 'tie'
        elif (user, computer) in [('가위', '바위'), ('보', '가위'), ('바위', '보')]:
            return 'lose'
        else:
            return 'win'

    def play_stage_1(self):
        """[1단계] 최초 공격권 결정을 위한 가위바위보"""
        while True:
            computer, user = self.get_choice()
            print(f"👉 사용자: {user} VS 컴퓨터: {computer}")
            
            result = self.check_rps(computer, user)
            if result == 'tie':
                print("비겼습니다! 다시 가위바위보를 합니다.\n")
                continue
            elif result == 'win':
                print("🔥 사용자가 가위바위보를 이겼습니다! [사용자 공격]\n")
                self.turn = 'user'
                break
            else:
                print("💻 컴퓨터가 가위바위보를 이겼습니다! [컴퓨터 공격]\n")
                self.turn = 'computer'
                break

    def play_stage_2(self):
        """[2단계] 실제 묵찌빠 게임 진행"""
        while True:
            current_attacker = "사용자" if self.turn == 'user' else "컴퓨터"
            print(f"📢 현재 공격권: [{current_attacker}]")
            
            computer, user = self.get_choice()
            print(f"👉 사용자: {user} VS 컴퓨터: {computer}")
            
            round_result = self.check_rps(computer, user)
            
            # 묵찌빠 종료 조건 (서로 같은 것을 냈을 때)
            if round_result == 'tie':
                if self.turn == 'user':
                    print("\n🎉 묵찌빠 완료! 사용자의 최종 승리입니다!")
                    return "success"
                else:
                    print("\n💀 묵찌빠 완료! 컴퓨터의 최종 승리입니다!")
                    return "fail"
            
            # 다른 것을 냈다면 승자가 공격권을 가져옴
            elif round_result == 'win':
                print("⚔️ 사용자가 가위바위보를 이겼습니다! 공격권 유지/획득\n")
                self.turn = 'user'
            else:
                print("⚔️ 컴퓨터가 가위바위보를 이겼습니다! 공격권 넘어감\n")
                self.turn = 'computer'

    def play(self):
        print("\n--- 🎮 새로운 묵찌빠 판 시작 🎮 ---")
        self.play_stage_1()
        return self.play_stage_2()