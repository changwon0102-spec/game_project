import random

def get_choice():
    choices= ["가위","바위","보"]
    user = input("가위/바위/보 중 하나를 입력하세요 :")
    return random.choice(choices), user 


def play(computer,user) :      #공격권 결정 가위바위보
    while True :
        if user == computer :
            print("무승부입니다.")

        elif (user,computer) == ('가위','바위') or (user, computer) == ('보','가위') or (user, computer) == ('바위', '보') :
            print("컴퓨터 공격")
            return 'lose'
        
        else :
            print('사용자 공격')
            return 'win'
        
def me_win() : #묵찌빠 내가 이길때 함수
        while True :
            computer, user = get_choice()
            result = play(computer, user) #win or lose
            if user == computer :
                print('승리')
             
            
    
def com_win() : #묵찌빠 내가 이길때 함수
        while True :
            computer, user = get_choice()
            result = play(computer, user) #win or lose
            if user == computer :
                print('승리')
        

def run() :     #실행함수
     
