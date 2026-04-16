struct = wiz.model("portal/kbo/struct")

def detail():
    post_id = wiz.request.query("post_id", True)
    try:
        post = struct.community.get_post(post_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    if not post:
        wiz.response.status(404, message="게시글을 찾을 수 없습니다.")
    wiz.response.status(200, post)

def comments():
    post_id = wiz.request.query("post_id", True)
    try:
        rows = struct.community.list_comments(post_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def create():
    title = wiz.request.query("title", True)
    content = wiz.request.query("content", True)
    team_id = wiz.request.query("team_id", "")
    user_id = struct.getUserId()
    user_name = struct.getUserName()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    data = dict(title=title, content=content, team_id=team_id, author_id=user_id, author_name=user_name)
    try:
        struct.community.create_post(data)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    try:
        struct.point.give_activity_reward(user_id, "게시글 작성")
    except Exception:
        pass
    wiz.response.status(200)

def update():
    post_id = wiz.request.query("post_id", True)
    title = wiz.request.query("title", True)
    content = wiz.request.query("content", True)
    team_id = wiz.request.query("team_id", "")
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    try:
        struct.community.update_post(post_id, dict(title=title, content=content, team_id=team_id), user_id)
    except Exception as e:
        wiz.response.status(400, message=str(e))
    wiz.response.status(200)

def delete():
    post_id = wiz.request.query("post_id", True)
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    try:
        struct.community.delete_post(post_id, user_id)
    except Exception as e:
        wiz.response.status(400, message=str(e))
    wiz.response.status(200)

def like():
    post_id = wiz.request.query("post_id", True)
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    try:
        struct.community.like_post(post_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200)

def add_comment():
    post_id = wiz.request.query("post_id", True)
    content = wiz.request.query("content", True)
    user_id = struct.getUserId()
    user_name = struct.getUserName()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    data = dict(post_id=post_id, content=content, author_id=user_id, author_name=user_name)
    try:
        struct.community.create_comment(data)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    try:
        struct.point.give_activity_reward(user_id, "댓글 작성")
    except Exception:
        pass
    wiz.response.status(200)

def delete_comment():
    comment_id = wiz.request.query("comment_id", True)
    user_id = struct.getUserId()
    if not user_id:
        wiz.response.status(401, message="로그인이 필요합니다.")
    try:
        struct.community.delete_comment(comment_id, user_id)
    except Exception as e:
        wiz.response.status(400, message=str(e))
    wiz.response.status(200)
