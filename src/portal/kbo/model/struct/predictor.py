import math

class Predictor:
    """우승 확률 예측 엔진 - 근 10년 데이터 + 현시즌 성적 기반"""

    def __init__(self, struct):
        self.struct = struct
        self.team_db = struct.db("team")
        self.season_db = struct.db("team_season")
        self.pitcher_db = struct.db("pitcher_stat")
        self.hitter_db = struct.db("hitter_stat")
        self.player_db = struct.db("player")

    def championship_probability(self, current_year=2026):
        teams = self.team_db.rows(dump=100)
        if not teams:
            return []

        scores = {}
        for team in teams:
            tid = team["id"]
            score = 0.0

            # 1) 현재 시즌 성적 (가중치 40%)
            try:
                current = self.season_db.get(team_id=tid, year=current_year)
                win_rate = float(current.get("win_rate", 0))
                score += win_rate * 40
            except Exception:
                score += 20  # 데이터 없으면 중간값

            # 2) 최근 3년 평균 성적 (가중치 20%)
            recent_rates = []
            for y in range(current_year - 3, current_year):
                try:
                    s = self.season_db.get(team_id=tid, year=y)
                    recent_rates.append(float(s.get("win_rate", 0.5)))
                except Exception:
                    recent_rates.append(0.5)
            if recent_rates:
                score += (sum(recent_rates) / len(recent_rates)) * 20

            # 3) 근 10년 우승/상위권 횟수 (가중치 15%)
            top_count = 0
            for y in range(current_year - 10, current_year):
                try:
                    s = self.season_db.get(team_id=tid, year=y)
                    rank = int(s.get("rank", 10))
                    if rank <= 3:
                        top_count += 1
                except Exception:
                    pass
            score += (top_count / 10) * 15

            # 4) 팀 전력(투수력+타격력 WAR) (가중치 15%)
            try:
                pitcher_wars = self.pitcher_db.rows(team_id=tid, year=current_year, dump=100)
                total_p_war = sum(float(p.get("war", 0)) for p in pitcher_wars)
                hitter_wars = self.hitter_db.rows(team_id=tid, year=current_year, dump=100)
                total_h_war = sum(float(h.get("war", 0)) for h in hitter_wars)
                team_war = total_p_war + total_h_war
                score += min(team_war * 2, 15)  # 최대 15점
            except Exception:
                score += 7.5

            # 5) 변수 보정: 부상/이적 패널티 (가중치 10%)
            try:
                injured = self.player_db.rows(team_id=tid, status="injured", dump=100)
                injury_penalty = len(injured) * 0.5  # 부상자 1명당 0.5점 감소
                score += max(10 - injury_penalty, 0)
            except Exception:
                score += 5

            scores[tid] = max(score, 1)

        # 정규화: 합계 100%
        total = sum(scores.values())
        probabilities = []
        for team in teams:
            tid = team["id"]
            prob = round((scores[tid] / total) * 100, 1)
            probabilities.append({
                "team_id": tid,
                "team_name": team["name"],
                "short_name": team["short_name"],
                "probability": prob,
                "color": team.get("color", "#000000")
            })

        probabilities.sort(key=lambda x: x["probability"], reverse=True)

        # 반올림 오차 보정
        diff = 100.0 - sum(p["probability"] for p in probabilities)
        if probabilities:
            probabilities[0]["probability"] = round(probabilities[0]["probability"] + diff, 1)

        # 순위 부여
        for i, p in enumerate(probabilities):
            p["rank"] = i + 1

        return probabilities

Model = Predictor
