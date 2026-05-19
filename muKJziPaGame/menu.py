from .login import LoginSystem
from .ranking import RankingSystem  # 새롭게 만든 랭킹 모듈을 가져옵니다.
from .rspgame import MukJziPaGame

class GameManager:
    def __init__(self):
        self.login = LoginSystem("kda5", "kda4")
        self.ranking = RankingSystem()

    def print_menu(self):
        return int(input("\n1 : 게임시작\n2 : 기록보기\n3 : 게임종료\n 입력하세요 : "))

    def run(self):
        if not self.login.login():
            return

        while True:
            x = self.print_menu()
            if x == 1:
                win_count = 0  # 이번 게임에서 얻은 누적 승리 수 초기화
                
                while True:
                    game = MukJziPaGame()
                    # game = WordGame()
                    result = game.play()
                    
                    if result == "success":
                        win_count += 1  # 이겼을 때만 승리 카운트 증가
                    
                    # 💡 사용자에게 다시 할지 직접 물어보기
                    retry = input("\n🔄 게임을 한 판 더 하시겠습니까? (y/n) : ").strip().lower()
                    if retry != 'y':
                        print(f"\n게임이 끝났습니다. 당신은 오늘 총 [{win_count}승]을 거두었습니다!")
                        break
                
                # 최소 1승이라도 챙겨야 명예의 전당(랭킹)에 등록시켜 줍니다.
                if win_count > 0:
                    name = input("🏅 랭킹에 등록할 닉네임을 입력하세요 : ")
                    self.ranking.add_record(name, win_count)
                else:
                    print("아쉽게도 1승도 거두지 못해 랭킹에 등록되지 않습니다. 훈련하고 오세요!")

            elif x == 2:
                self.ranking.show_rank()
            elif x == 3:
                print("프로그램을 종료합니다. 다음에 또 봐요!")
                break
            else:
                print("잘못된 입력입니다. 다시 선택해주세요.")
