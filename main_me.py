from muKJziPaGame.menu import GameManager as MUKJZIPA
from wordgame.menu import GameManager as WORDGAME

while True :
    try :
        game_select = int(input("1:묵찌빠게임\n2:행맨게임 \n3:메뉴 종료\n게임을 선택하세요 : "))

        if game_select == 1 :
            manager = MUKJZIPA()
            
        elif game_select == 2 :
            manager = WORDGAME()

        elif game_select == 3:
            print("메뉴 종료")
            break

        else :
            print(" 잘못 입력하셨습니다. 다시 입력해주세요.")
            continue

        manager.run()

    except ValueError :
        print("숫자만 입력해주세요.")