import datetime
struct = wiz.model("portal/kbo/struct")

def dashboard():
    try:
        post_count = struct.community.post_db.count(status="active")
    except Exception:
        post_count = 0
    try:
        pred_count = struct.match_predictor.prediction_db.count()
    except Exception:
        pred_count = 0
    try:
        today = datetime.date.today().strftime("%Y-%m-%d")
        today_games = len(struct.game.by_date(today))
    except Exception:
        today_games = 0
    try:
        team_count = len(struct.team.list())
    except Exception:
        team_count = 0
    try:
        user_count = struct.point._db_point().count()
    except Exception:
        user_count = 0
    wiz.response.status(200, dict(
        total_posts=post_count,
        total_predictions=pred_count,
        today_games=today_games,
        total_teams=team_count,
        total_users=user_count
    ))

def admin_posts():
    page = int(wiz.request.query("page", 1))
    try:
        rows, count = struct.community.admin_list_posts(page=page, dump=20)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, dict(rows=rows, count=count))

def delete_post():
    post_id = wiz.request.query("post_id", True)
    try:
        struct.community.admin_delete_post(post_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200)

def recent_games():
    try:
        rows = struct.game.upcoming(limit=20)
        if not rows:
            today = datetime.date.today().strftime("%Y-%m-%d")
            rows = struct.game.by_date(today)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def update_game():
    game_id = wiz.request.query("game_id", True)
    home_score = int(wiz.request.query("home_score", 0))
    away_score = int(wiz.request.query("away_score", 0))
    status = wiz.request.query("status", "scheduled")
    inning = wiz.request.query("inning", "")
    try:
        struct.game.update_score(game_id, home_score, away_score, status=status, inning=inning)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200)

def run_seed():
    try:
        DataCollector = wiz.model("portal/kbo/struct/data_collector")
        collector = DataCollector(struct)
        collector.seed_all()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200)

def point_users():
    page = int(wiz.request.query("page", 1))
    keyword = wiz.request.query("keyword", "")
    dump = 20
    db = struct.point._db_point()
    try:
        if keyword:
            rows = db.rows(page=page, dump=dump, like="user_id", search=keyword)
            count = db.count(like="user_id", search=keyword)
        else:
            rows = db.rows(page=page, dump=dump)
            count = db.count()
        for r in rows:
            r['balance'] = r.get('points', 0)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, dict(rows=rows, count=count))

def point_adjust():
    user_id = wiz.request.query("user_id", True)
    amount = int(wiz.request.query("amount", "0"))
    reason = wiz.request.query("reason", "관리자 조정")
    if amount == 0:
        wiz.response.status(400, message="금액을 입력해주세요.")
    try:
        new_balance = struct.point.add_points(user_id, amount, reason)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, dict(balance=new_balance))

def point_history():
    user_id = wiz.request.query("user_id", True)
    page = int(wiz.request.query("page", 1))
    try:
        result = struct.point.get_history(user_id, page=page, dump=20)
        rows = result.get("list", [])
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, dict(rows=rows))

# ── 데이터 동기화 ──

def sync_standings():
    try:
        result = struct.scraper.scrape_standings()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def sync_hitters():
    try:
        result = struct.scraper.scrape_hitters()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def sync_pitchers():
    try:
        result = struct.scraper.scrape_pitchers()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def sync_games():
    date = wiz.request.query("date", "")
    try:
        result = struct.scraper.scrape_games(date)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def sync_all():
    try:
        result = struct.scraper.sync_all()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)
