class RankingSystem:
    def __init__(self):
        # 랭킹 데이터 구조: (누적 승리 횟수, 닉네임)
        self.rank = []

    def add_record(self, name, win_count):
        """닉네임과 누적 승리 횟수를 받아 랭킹에 등록하는 함수"""
        self.rank.append((win_count, name))
        
        # 💡 [정렬 로직 수정] 
        # x[0]은 승리 횟수, x[1]은 이름입니다.
        # -x[0] : 승리 횟수에 마이너스를 붙여 오름차순 정렬하면, 큰 숫자가 가장 앞으로 옵니다. (내림차순 효과)
        # x[1]  : 이름은 그대로 두어 가나다순(오름차순)으로 정렬합니다.
        self.rank.sort(key=lambda x: (-x[0], x[1]))
        
        print(f"✨ [랭킹 등록 완료] {name}님 : 누적 {win_count}승")

    def show_rank(self):
        """등록된 랭킹 리스트를 출력하는 함수"""
        print("\n=== 🏆 묵찌빠 누적 승리 랭킹 🏆 ===")
        if not self.rank:
            print("등록된 기록이 없습니다. 첫 번째 주인공이 되어보세요!")
            return
        
        for idx, (wins, name) in enumerate(self.rank, 1):
            print(f"{idx}등 - {name}: 총 {wins}승")
    