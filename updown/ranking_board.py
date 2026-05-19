import os

class RankingSystem:
    def __init__(self, filename="ranking.txt"):
        # 랭킹 데이터는 이제 GameManager가 아니라 RankingSystem이 관리합니다.
        self.filename = filename
        self.rank = []
        self.load_rank()  # 클래스가 생성될 때 파일에서 기존 랭킹을 불러옵니다.

    def load_rank(self):
        """텍스트 파일에서 랭킹 데이터를 읽어와 리스트에 저장하는 함수"""
        if os.path.exists(self.filename):  # 파일이 존재하는지 확인
            with open(self.filename, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:  # 빈 줄이 아니라면
                        life, name = line.split(",")
                        self.rank.append((int(life), name))  # 횟수는 숫자로 변환하여 저장
            # 파일에서 불러온 후 혹시 모를 정렬을 수행합니다.
            self.rank.sort(reverse=True)

    def save_rank(self):
        """현재 리스트에 있는 랭킹 데이터를 파일에 저장하는 함수"""
        with open(self.filename, "w", encoding="utf-8") as f:
            for life, name in self.rank:
                f.write(f"{life},{name}\n")  # '횟수,이름' 형태로 한 줄씩 저장

    def add_record(self, result, life):
        """게임 결과를 받아 승리 시 랭킹에 등록하는 함수"""
        if result == "success":
            print(f'정답입니다! 남은 횟수: {life}')
            name = input("닉네임을 입력하세요: ")
            self.rank.append((life, name))
            self.rank.sort(reverse=True)
            self.save_rank()  # 랭킹이 추가되고 정렬된 후, 파일에 바로 저장합니다.

        elif result == "fail":
            print("횟수 초과입니다. 게임 오버!")
            
    def show_rank(self):
        """등록된 랭킹 리스트를 출력하는 함수"""
        print("\n=== RANKING ===")
        if not self.rank:
            print("기록이 없습니다.")
            return
        
        for i, (score, name) in enumerate(self.rank, 1):
            print(f"{i}등 - {name}: 남은 기회 {score}회")