import random

class WordGame:
    def __init__(self):
        self.words = ['python', 'apple', 'banana', 'school', 'computer']
        self.answer = random.choice(self.words)
        self.guess = ['-'] * len(self.answer)
        self.life = 0

    def select_level(self):
        while True:
            level = int(input("Hard : 1 Normal : 2 easy : 3\n 난이도를 입력해주세요 : "))
            if level == 1: self.life = 4; break
            elif level == 2: self.life = 6; break
            elif level == 3: self.life = 8; break
            else: print('잘못 입력하셨습니다. 다시 입력해주세요.')

    def play(self):
        self.select_level()
        # print(f"(정답 힌트: {self.answer})")    #정답확인 테스트용  
        
        while self.life > 0:
            input_user = input("알파벳을 입력하세요 : ")

            for i in range(len(self.answer)):
                if input_user == self.answer[i]: 
                    self.guess[i] = input_user

            if input_user not in self.answer :
                self.life -= 1

            current_result = "".join(self.guess)
            print(current_result)       
            print(f"남은횟수 : {self.life}")
            
            if current_result == self.answer:
                return "success", self.life
                
        return "fail", self.life