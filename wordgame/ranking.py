# ranking.py

class RankingSystem:
    def __init__(self):
        # 랭킹 데이터는 이제 GameManager가 아니라 RankingSystem이 관리합니다.
        self.rank = []

    def add_record(self, result, life):
        """게임 결과를 받아 승리 시 랭킹에 등록하는 함수"""
        if result == "success" :
            print(f'정답입니다! 남은 횟수: {life}')
            name = input("닉네임을 입력하세요: ")
            self.rank.append((life, name))
            self.rank.sort(reverse=True)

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