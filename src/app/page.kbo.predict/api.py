struct = wiz.model("portal/kbo/struct")

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def games():
    date = wiz.request.query("date", "")
    if not date:
        import datetime
        date = datetime.date.today().strftime("%Y-%m-%d")

    try:
        game_list = struct.game.by_date(date)
    except Exception as e:
        wiz.response.status(500, message=str(e))

    predictions = {}
    user_predictions = {}
    counts = {}
    odds = {}
    user_id = struct.getUserId()

    for g in game_list:
        gid = g["id"]
        try:
            pred = struct.match_predictor.predict_match(gid)
            if pred:
                predictions[gid] = pred
        except Exception:
            pass

        try:
            game_odds = struct.match_predictor.get_odds(gid)
            odds[gid] = game_odds
        except Exception:
            odds[gid] = {"home": 2.0, "away": 2.0}

        try:
            game_preds = struct.match_predictor.get_predictions(gid)
        except Exception:
            game_preds = []

        home_count = 0
        away_count = 0
        for p in game_preds:
            if p["predicted_winner_id"] == g["home_team_id"]:
                home_count += 1
            else:
                away_count += 1
            if user_id and p["user_id"] == user_id:
                user_predictions[gid] = {
                    "winner_id": p["predicted_winner_id"],
                    "bet_amount": int(p.get("bet_amount", 0))
                }
        counts[gid] = {"home": home_count, "away": away_count}

    balance = 0
    if user_id:
        try:
            balance = struct.point.get_balance(user_id)
        except Exception:
            balance = 0

    wiz.response.status(200, dict(games=game_list, predictions=predictions, user_predictions=user_predictions, counts=counts, odds=odds, balance=balance))

def predict():
    game_id = wiz.request.query("game_id", True)
    winner_id = wiz.request.query("winner_id", True)
    bet_amount = int(wiz.request.query("bet_amount", "0"))
    user_id = struct.getUserId()
    user_name = struct.getUserName()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    if bet_amount < 0:
        wiz.response.status(400, message="올바른 베팅 금액을 입력하세요.")
    if bet_amount == 0:
        wiz.response.status(400, message="베팅 금액을 입력해주세요.")
    try:
        result = struct.match_predictor.save_prediction(user_id, user_name, game_id, winner_id, bet_amount)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    if "error" in result:
        wiz.response.status(400, message=result["error"])
    balance = struct.point.get_balance(user_id)
    wiz.response.status(200, dict(success=True, balance=balance))

def ranking():
    try:
        rows = struct.match_predictor.get_ranking(limit=20)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def balance():
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    try:
        bal = struct.point.get_balance(user_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, bal)
