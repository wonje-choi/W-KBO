import hashlib
session = wiz.model("portal/season/session").use()
struct = wiz.model("portal/kbo/struct")

ADMIN_PASSWORD = "wonje123"

def login():
    email = wiz.request.query("email", "")
    password = wiz.request.query("password", "")
    if not email or not password:
        wiz.response.status(400, message="이메일과 비밀번호를 입력해주세요.")
    user = struct.user.authenticate(email, password)
    if user is None:
        wiz.response.status(401, message="이메일 또는 비밀번호가 올바르지 않습니다.")
    session.set(id=user['id'], email=user['email'], name=user['name'], role=user['role'])
    try:
        struct.point.give_daily_login(user['id'])
    except Exception:
        pass
    wiz.response.status(200)

def signup():
    name = wiz.request.query("name", "")
    email = wiz.request.query("email", "")
    password = wiz.request.query("password", "")
    if not name or not email or not password:
        wiz.response.status(400, message="모든 항목을 입력해주세요.")
    try:
        struct.user.create(name=name, email=email, password=password, role="user")
    except Exception as e:
        wiz.response.status(400, message=str(e))
    try:
        user = struct.user.authenticate(email, password)
        if user:
            struct.point.give_signup_bonus(user['id'])
    except Exception:
        pass
    wiz.response.status(200)

def admin_login():
    password = wiz.request.query("password", "")
    if password != ADMIN_PASSWORD:
        wiz.response.status(401, message="관리자 비밀번호가 올바르지 않습니다.")
    session.set(id="admin", email="admin@kbo.local", name="관리자", role="admin")
    wiz.response.status(200)
