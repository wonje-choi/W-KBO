import datetime
import json

class Point:
    def __init__(self, struct):
        self.struct = struct

    def _db_point(self):
        return self.struct.db("user_point")

    def _db_log(self):
        return self.struct.db("point_log")

    def _today(self):
        return datetime.datetime.now().strftime("%Y-%m-%d")

    def _now(self):
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_balance(self, user_id):
        try:
            row = self._db_point().get(user_id=user_id)
            return row['points']
        except Exception:
            return 0

    def _ensure_user(self, user_id):
        db = self._db_point()
        try:
            db.get(user_id=user_id)
        except Exception:
            db.insert({"user_id": user_id, "points": 0, "last_login_date": ""})

    def add_points(self, user_id, amount, reason=""):
        self._ensure_user(user_id)
        db = self._db_point()
        row = db.get(user_id=user_id)
        new_points = row['points'] + amount
        db.update({"user_id": user_id, "points": new_points}, user_id=user_id)
        log_db = self._db_log()
        log_id = self.struct.orm.use("point_log", module="kbo").id()
        log_db.insert({
            "id": log_id,
            "user_id": user_id,
            "amount": amount,
            "reason": reason,
            "created": self._now()
        })
        return new_points

    def use_points(self, user_id, amount, reason="포인트 사용"):
        balance = self.get_balance(user_id)
        if balance < amount:
            raise Exception(f"포인트가 부족합니다. (보유: {balance}P, 필요: {amount}P)")
        db = self._db_point()
        new_points = balance - amount
        db.update({"user_id": user_id, "points": new_points}, user_id=user_id)
        log_db = self._db_log()
        log_id = self.struct.orm.use("point_log", module="kbo").id()
        log_db.insert({
            "id": log_id,
            "user_id": user_id,
            "amount": -amount,
            "reason": reason,
            "created": self._now()
        })
        return new_points

    def give_signup_bonus(self, user_id):
        self._ensure_user(user_id)
        return self.add_points(user_id, 100, "회원가입 보너스")

    def give_daily_login(self, user_id):
        self._ensure_user(user_id)
        db = self._db_point()
        row = db.get(user_id=user_id)
        today = self._today()
        if row['last_login_date'] == today:
            return row['points']
        db.update({"user_id": user_id, "last_login_date": today}, user_id=user_id)
        return self.add_points(user_id, 5, "일일 로그인 보너스")

    def give_activity_reward(self, user_id, reason="커뮤니티 활동"):
        self._ensure_user(user_id)
        return self.add_points(user_id, 3, reason)

    def get_history(self, user_id, page=1, dump=20):
        db = self._db_log()
        rows = db.rows(user_id=user_id, page=page, dump=dump, orderby="created", order="DESC")
        total = db.count(user_id=user_id)
        return {"list": rows, "total": total, "page": page}

Model = Point
