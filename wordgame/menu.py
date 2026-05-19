from .login import LoginSystem
from .wordgame import WordGame
from .ranking import RankingSystem  # 새롭게 만든 랭킹 모듈을 가져옵니다.


class GameManager:
    def __init__(self):
        self.login = LoginSystem("kda5", "kda4")
        self.ranking = RankingSystem()  # 랭킹 시스템 객체를 생성하여 조립합니다.

    def print_menu(self):
        return int(input("\n1 : 게임시작\n2 : 기록보기\n3 : 게임종료\n 입력하세요 : "))

    def run(self):
        if not self.login.login():
            return

        while True:
            x = self.print_menu()
            if x == 1:
                game = WordGame()
                result, life = game.play()
                # 랭킹 등록 책임을 RankingSystem 객체에게 넘깁니다.
                self.ranking.add_record(result, life)
            elif x == 2:
                # 랭킹 출력 책임도 RankingSystem 객체에게 넘깁니다.
                self.ranking.show_rank()
            elif x == 3:
                print("게임 종료")
                break





