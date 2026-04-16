import datetime

class Community:
    def __init__(self, struct):
        self.struct = struct
        self.post_db = struct.db("community_post")
        self.comment_db = struct.db("community_comment")
        self.orm = struct.orm

    # ── 게시글 ──
    def list_posts(self, team_id="", page=1, dump=20, search=""):
        kwargs = dict(orderby="created", order="DESC", page=page, dump=dump, status="active")
        if team_id:
            kwargs["team_id"] = team_id
        if search:
            kwargs["like"] = "title"
            kwargs["search"] = search
        rows = self.post_db.rows(**kwargs)
        count_kwargs = dict(status="active")
        if team_id:
            count_kwargs["team_id"] = team_id
        if search:
            count_kwargs["like"] = "title"
            count_kwargs["search"] = search
        count = self.post_db.count(**count_kwargs)
        return rows, count

    def get_post(self, post_id):
        try:
            post = self.post_db.get(id=post_id)
            # 조회수 증가
            self.post_db.update(dict(views=int(post.get("views", 0)) + 1), id=post_id)
            post["views"] = int(post.get("views", 0)) + 1
            return post
        except Exception:
            return None

    def create_post(self, data):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data["created"] = now
        data["updated"] = now
        data["views"] = 0
        data["likes"] = 0
        data["status"] = "active"
        self.post_db.insert(data)
        return data

    def update_post(self, post_id, data, user_id):
        try:
            post = self.post_db.get(id=post_id)
        except Exception:
            raise Exception("게시글을 찾을 수 없습니다.")

        if post["author_id"] != user_id:
            role = self.struct.session.get("role", "")
            if role != "admin":
                raise Exception("수정 권한이 없습니다.")

        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data["updated"] = now
        self.post_db.update(data, id=post_id)
        return data

    def delete_post(self, post_id, user_id):
        try:
            post = self.post_db.get(id=post_id)
        except Exception:
            raise Exception("게시글을 찾을 수 없습니다.")

        if post["author_id"] != user_id:
            role = self.struct.session.get("role", "")
            if role != "admin":
                raise Exception("삭제 권한이 없습니다.")

        self.post_db.update(dict(status="deleted"), id=post_id)

    def like_post(self, post_id):
        try:
            post = self.post_db.get(id=post_id)
            self.post_db.update(dict(likes=int(post.get("likes", 0)) + 1), id=post_id)
        except Exception:
            pass

    # ── 댓글 ──
    def list_comments(self, post_id):
        return self.comment_db.rows(post_id=post_id, status="active", orderby="created", order="ASC", dump=1000)

    def create_comment(self, data):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data["created"] = now
        data["status"] = "active"
        self.comment_db.insert(data)
        return data

    def delete_comment(self, comment_id, user_id):
        try:
            comment = self.comment_db.get(id=comment_id)
        except Exception:
            raise Exception("댓글을 찾을 수 없습니다.")

        if comment["author_id"] != user_id:
            role = self.struct.session.get("role", "")
            if role != "admin":
                raise Exception("삭제 권한이 없습니다.")

        self.comment_db.update(dict(status="deleted"), id=comment_id)

    # ── 관리자 ──
    def admin_list_posts(self, page=1, dump=20):
        rows = self.post_db.rows(orderby="created", order="DESC", page=page, dump=dump)
        count = self.post_db.count()
        return rows, count

    def admin_delete_post(self, post_id):
        self.post_db.update(dict(status="deleted"), id=post_id)

    def admin_delete_comment(self, comment_id):
        self.comment_db.update(dict(status="deleted"), id=comment_id)

Model = Community
