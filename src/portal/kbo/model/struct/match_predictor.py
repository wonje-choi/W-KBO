import datetime

class MatchPredictor:
    """개별 경기 승부 예측 + 포인트 베팅"""

    def __init__(self, struct):
        self.struct = struct
        self.game_db = struct.db("game")
        self.season_db = struct.db("team_season")
        self.prediction_db = struct.db("prediction")
        self.orm = struct.orm

    def predict_match(self, game_id):
        try:
            game = self.game_db.get(id=game_id)
        except Exception:
            return None

        home_id = game["home_team_id"]
        away_id = game["away_team_id"]
        year = int(game.get("year", 2026))

        home_score = 50.0
        away_score = 50.0

        # 1) 현 시즌 승률 기반
        try:
            home_season = self.season_db.get(team_id=home_id, year=year)
            away_season = self.season_db.get(team_id=away_id, year=year)
            hw = float(home_season.get("win_rate", 0.5))
            aw = float(away_season.get("win_rate", 0.5))
            total = hw + aw
            if total > 0:
                home_score = (hw / total) * 60
                away_score = (aw / total) * 60
        except Exception:
            home_score = 30
            away_score = 30

        # 2) 홈 어드밴티지 (+5%)
        home_score += 5

        # 3) 최근 연승/연패 반영
        try:
            home_streak = home_season.get("streak", "")
            if "승" in home_streak:
                n = int(''.join(filter(str.isdigit, home_streak)))
                home_score += min(n, 5)
            elif "패" in home_streak:
                n = int(''.join(filter(str.isdigit, home_streak)))
                home_score -= min(n, 5)
        except Exception:
            pass

        try:
            away_streak = away_season.get("streak", "")
            if "승" in away_streak:
                n = int(''.join(filter(str.isdigit, away_streak)))
                away_score += min(n, 5)
            elif "패" in away_streak:
                n = int(''.join(filter(str.isdigit, away_streak)))
                away_score -= min(n, 5)
        except Exception:
            pass

        # 정규화
        total = home_score + away_score
        home_pct = round((home_score / total) * 100) if total > 0 else 50
        away_pct = 100 - home_pct

        return {
            "game_id": game_id,
            "home_team_id": home_id,
            "away_team_id": away_id,
            "home_pct": home_pct,
            "away_pct": away_pct
        }

    def get_odds(self, game_id):
        """AI 예측 기반 배당률 계산"""
        pred = self.predict_match(game_id)
        if not pred:
            return {"home": 2.0, "away": 2.0}
        home_pct = max(pred["home_pct"], 5)
        away_pct = max(pred["away_pct"], 5)
        home_odds = round(100 / home_pct, 2)
        away_odds = round(100 / away_pct, 2)
        home_odds = max(min(home_odds, 10.0), 1.1)
        away_odds = max(min(away_odds, 10.0), 1.1)
        return {"home": home_odds, "away": away_odds}

    def save_prediction(self, user_id, user_name, game_id, predicted_winner_id, bet_amount=0):
        # 중복 예측 방지
        existing = self.prediction_db.rows(user_id=user_id, game_id=game_id, dump=1)
        if existing:
            return {"error": "이미 예측을 완료했습니다."}

        # 포인트 차감
        if bet_amount > 0:
            try:
                self.struct.point.use_points(user_id, bet_amount, "승부예측 베팅")
            except Exception as e:
                return {"error": str(e)}

        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data = {
            "user_id": user_id,
            "user_name": user_name,
            "game_id": game_id,
            "predicted_winner_id": predicted_winner_id,
            "bet_amount": int(bet_amount),
            "earned": 0,
            "created": now,
            "result": "pending"
        }
        self.prediction_db.insert(data)
        return {"success": True}

    def get_predictions(self, game_id):
        rows = self.prediction_db.rows(game_id=game_id, dump=1000)
        return rows

    def get_user_predictions(self, user_id, page=1, dump=20):
        rows = self.prediction_db.rows(user_id=user_id, orderby="created", order="DESC", page=page, dump=dump)
        count = self.prediction_db.count(user_id=user_id)
        return rows, count

    def get_ranking(self, limit=20):
        """예측 적중률 + 포인트 랭킹"""
        all_preds = self.prediction_db.rows(dump=10000)
        user_stats = {}
        for p in all_preds:
            uid = p["user_id"]
            if uid not in user_stats:
                user_stats[uid] = {"user_id": uid, "user_name": p.get("user_name", ""), "total": 0, "correct": 0, "total_bet": 0, "total_earned": 0}
            user_stats[uid]["total_bet"] += int(p.get("bet_amount", 0))
            user_stats[uid]["total_earned"] += int(p.get("earned", 0))
            if p["result"] != "pending":
                user_stats[uid]["total"] += 1
                if p["result"] == "correct":
                    user_stats[uid]["correct"] += 1

        ranking = []
        for uid, s in user_stats.items():
            if s["total"] > 0:
                s["accuracy"] = round((s["correct"] / s["total"]) * 100, 1)
            else:
                s["accuracy"] = 0
            s["score"] = s["correct"] * 10 + s["total_earned"]
            ranking.append(s)

        ranking.sort(key=lambda x: (-x["score"], -x["accuracy"]))
        return ranking[:limit]

Model = MatchPredictor
