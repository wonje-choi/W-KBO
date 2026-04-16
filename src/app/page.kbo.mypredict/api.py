struct = wiz.model("portal/kbo/struct")

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def my_predictions():
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")

    prediction_db = struct.db("prediction")
    game_db = struct.db("game")

    try:
        rows = prediction_db.rows(user_id=user_id, orderby="created", order="DESC", dump=100)
    except Exception as e:
        wiz.response.status(500, message=str(e))

    predictions = []
    total = len(rows)
    correct = 0
    wrong = 0
    pending = 0
    team_map = {}

    for row in rows:
        game = None
        try:
            game = game_db.get(id=row["game_id"])
        except Exception:
            pass

        pred = dict(
            id=row["id"],
            game_id=row["game_id"],
            predicted_winner_id=row["predicted_winner_id"],
            result=row.get("result", "pending"),
            created=row.get("created", ""),
            date=game.get("date", "") if game else "",
            home_team_id=game.get("home_team_id", "") if game else "",
            away_team_id=game.get("away_team_id", "") if game else "",
            home_score=game.get("home_score", 0) if game else 0,
            away_score=game.get("away_score", 0) if game else 0,
        )
        predictions.append(pred)

        if row.get("result") == "correct":
            correct += 1
        elif row.get("result") == "wrong":
            wrong += 1
        else:
            pending += 1

        winner_id = row["predicted_winner_id"]
        if winner_id not in team_map:
            team_map[winner_id] = {"total": 0, "correct": 0}
        team_map[winner_id]["total"] += 1
        if row.get("result") == "correct":
            team_map[winner_id]["correct"] += 1

    rate = round(correct / (correct + wrong) * 100, 1) if (correct + wrong) > 0 else 0

    team_stats = []
    for tid, ts in team_map.items():
        tr = round(ts["correct"] / ts["total"] * 100, 1) if ts["total"] > 0 else 0
        team_stats.append(dict(team_id=tid, total=ts["total"], correct=ts["correct"], rate=tr))
    team_stats.sort(key=lambda x: x["rate"], reverse=True)

    wiz.response.status(200, dict(
        predictions=predictions,
        stats=dict(total=total, correct=correct, wrong=wrong, pending=pending, rate=rate),
        team_stats=team_stats
    ))
