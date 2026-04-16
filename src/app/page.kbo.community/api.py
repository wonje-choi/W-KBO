struct = wiz.model("portal/kbo/struct")

def list():
    team_id = wiz.request.query("team_id", "")
    page = int(wiz.request.query("page", 1))
    dump = int(wiz.request.query("dump", 20))
    search = wiz.request.query("search", "")
    try:
        rows, count = struct.community.list_posts(team_id=team_id, page=page, dump=dump, search=search)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, dict(rows=rows, count=count))
