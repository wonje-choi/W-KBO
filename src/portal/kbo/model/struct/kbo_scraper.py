import requests
from bs4 import BeautifulSoup
import datetime

class KboScraper:
    """KBO 공식 사이트에서 데이터를 수집하는 스크래퍼"""

    BASE_URL = "https://www.koreabaseball.com"

    TEAM_MAP = {
        "삼성": "samsung", "LG": "lg", "KT": "kt", "SSG": "ssg",
        "KIA": "kia", "NC": "nc", "한화": "hanwha", "롯데": "lotte",
        "두산": "doosan", "키움": "kiwoom",
    }

    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "ko-KR,ko;q=0.9",
    }

    def __init__(self, struct):
        self.struct = struct
        self.season_db = struct.db("team_season")
        self.hitter_db = struct.db("hitter_stat")
        self.pitcher_db = struct.db("pitcher_stat")
        self.player_db = struct.db("player")
        self.game_db = struct.db("game")
        self.orm = struct.orm
        self.year = datetime.date.today().year

    def _get(self, url):
        resp = requests.get(url, headers=self.HEADERS, timeout=15)
        resp.encoding = "utf-8"
        return BeautifulSoup(resp.text, "html.parser")

    def _team_id(self, name):
        name = name.strip()
        return self.TEAM_MAP.get(name, name.lower())

    def _safe_int(self, v, default=0):
        try:
            return int(str(v).replace(",", "").strip())
        except Exception:
            return default

    def _safe_float(self, v, default=0.0):
        try:
            return float(str(v).replace(",", "").strip())
        except Exception:
            return default

    def _ensure_player(self, name, team_id, position_type="H"):
        """선수가 없으면 자동 생성, 있으면 ID 반환"""
        pid = f"p_{team_id}_{name}"
        try:
            self.player_db.get(id=pid)
        except Exception:
            self.player_db.upsert({
                "id": pid,
                "team_id": team_id,
                "name": name,
                "number": 0,
                "position": "",
                "position_type": position_type,
                "throws": "",
                "bats": "",
                "status": "active",
                "nationality": "KR",
            }, keys="id")
        return pid

    # ──────────────────────────────────────────────
    # 1. 팀 순위 수집
    # ──────────────────────────────────────────────
    def scrape_standings(self):
        url = f"{self.BASE_URL}/Record/TeamRank/TeamRank.aspx"
        soup = self._get(url)
        table = soup.select_one("#cphContents_cphContents_cphContents_udpContent table.tData")
        if not table:
            tables = soup.select("table")
            for t in tables:
                ths = t.select("thead th")
                th_texts = [th.get_text(strip=True) for th in ths]
                if "순위" in th_texts and "팀명" in th_texts:
                    table = t
                    break
        if not table:
            return {"error": "팀 순위 테이블을 찾을 수 없습니다.", "count": 0}

        rows = table.select("tbody tr")
        count = 0
        for row in rows:
            tds = row.select("td")
            if len(tds) < 8:
                continue
            try:
                rank = self._safe_int(tds[0].get_text(strip=True))
                team_name = tds[1].get_text(strip=True)
                team_id = self._team_id(team_name)
                if not team_id or team_id == team_name.lower():
                    continue

                games = self._safe_int(tds[2].get_text(strip=True))
                wins = self._safe_int(tds[3].get_text(strip=True))
                losses = self._safe_int(tds[4].get_text(strip=True))
                draws = self._safe_int(tds[5].get_text(strip=True))
                win_rate = self._safe_float(tds[6].get_text(strip=True))
                games_behind = self._safe_float(tds[7].get_text(strip=True))

                streak = ""
                recent_10 = ""
                if len(tds) > 8:
                    recent_10 = tds[8].get_text(strip=True)
                if len(tds) > 9:
                    streak = tds[9].get_text(strip=True)

                sid = f"{team_id}_{self.year}"
                data = {
                    "id": sid,
                    "team_id": team_id,
                    "year": self.year,
                    "games": games,
                    "wins": wins,
                    "losses": losses,
                    "draws": draws,
                    "win_rate": win_rate,
                    "games_behind": games_behind,
                    "streak": streak,
                    "rank": rank,
                    "recent_10": recent_10,
                }
                self.season_db.upsert(data, keys="id")
                count += 1
            except Exception:
                continue

        return {"count": count, "message": f"팀 순위 {count}건 갱신"}

    # ──────────────────────────────────────────────
    # 2. 타자 기록 수집
    # ──────────────────────────────────────────────
    def scrape_hitters(self):
        """타자 기본 기록 수집 (1페이지 = 30명)"""
        url = f"{self.BASE_URL}/Record/Player/HitterBasic/Basic1.aspx?sort=HRA_RT"
        soup = self._get(url)
        table = soup.select_one("#cphContents_cphContents_cphContents_udpContent table.tData")
        if not table:
            tables = soup.select("table")
            for t in tables:
                ths = t.select("thead th")
                th_texts = [th.get_text(strip=True) for th in ths]
                if "선수명" in th_texts or "타율" in th_texts:
                    table = t
                    break
        if not table:
            return {"error": "타자 기록 테이블을 찾을 수 없습니다.", "count": 0}

        rows = table.select("tbody tr")
        count = 0
        # 컬럼 순서: 순위 | 선수명 | 팀명 | 타율 | 경기 | 타석 | 타수 | 득점 | 안타 | 2루타 | 3루타 | 홈런 | 루타 | 타점 | 도루 | 실책
        for row in rows:
            tds = row.select("td")
            if len(tds) < 13:
                continue
            try:
                name = tds[1].get_text(strip=True)
                team_name = tds[2].get_text(strip=True)
                team_id = self._team_id(team_name)
                if not team_id:
                    continue

                player_id = self._ensure_player(name, team_id, "H")
                avg = self._safe_float(tds[3].get_text(strip=True))
                games = self._safe_int(tds[4].get_text(strip=True))
                # tds[5] = 타석 (plate appearances)
                at_bats = self._safe_int(tds[6].get_text(strip=True))
                # tds[7] = 득점 (runs)
                hits = self._safe_int(tds[8].get_text(strip=True))
                doubles = self._safe_int(tds[9].get_text(strip=True))
                triples = self._safe_int(tds[10].get_text(strip=True))
                home_runs = self._safe_int(tds[11].get_text(strip=True))
                # tds[12] = 루타 (total bases)
                rbis = self._safe_int(tds[13].get_text(strip=True)) if len(tds) > 13 else 0
                stolen_bases = self._safe_int(tds[14].get_text(strip=True)) if len(tds) > 14 else 0

                stat_id = f"{player_id}_{self.year}"
                data = {
                    "id": stat_id,
                    "player_id": player_id,
                    "team_id": team_id,
                    "year": self.year,
                    "avg": avg,
                    "games": games,
                    "at_bats": at_bats,
                    "hits": hits,
                    "doubles": doubles,
                    "triples": triples,
                    "home_runs": home_runs,
                    "rbis": rbis,
                    "stolen_bases": stolen_bases,
                }
                self.hitter_db.upsert(data, keys="id")
                count += 1
            except Exception:
                continue

        return {"count": count, "message": f"타자 기록 {count}건 갱신"}

    # ──────────────────────────────────────────────
    # 3. 투수 기록 수집
    # ──────────────────────────────────────────────
    def scrape_pitchers(self):
        """투수 기본 기록 수집 (1페이지 = 30명)"""
        url = f"{self.BASE_URL}/Record/Player/PitcherBasic/Basic1.aspx?sort=ERA"
        soup = self._get(url)
        table = soup.select_one("#cphContents_cphContents_cphContents_udpContent table.tData")
        if not table:
            tables = soup.select("table")
            for t in tables:
                ths = t.select("thead th")
                th_texts = [th.get_text(strip=True) for th in ths]
                if "선수명" in th_texts or "방어율" in th_texts or "ERA" in th_texts:
                    table = t
                    break
        if not table:
            return {"error": "투수 기록 테이블을 찾을 수 없습니다.", "count": 0}

        rows = table.select("tbody tr")
        count = 0
        # 컬럼 순서: 순위 | 선수명 | 팀명 | 평균자책 | 경기 | 승 | 패 | 세 | 홀 | 이닝 | 피안타 | 탈삼진 | ...
        for row in rows:
            tds = row.select("td")
            if len(tds) < 10:
                continue
            try:
                name = tds[1].get_text(strip=True)
                team_name = tds[2].get_text(strip=True)
                team_id = self._team_id(team_name)
                if not team_id:
                    continue

                player_id = self._ensure_player(name, team_id, "P")
                era = self._safe_float(tds[3].get_text(strip=True))
                games = self._safe_int(tds[4].get_text(strip=True))
                wins = self._safe_int(tds[5].get_text(strip=True))
                losses = self._safe_int(tds[6].get_text(strip=True))
                saves = self._safe_int(tds[7].get_text(strip=True))
                holds = self._safe_int(tds[8].get_text(strip=True)) if len(tds) > 8 else 0
                innings = tds[9].get_text(strip=True) if len(tds) > 9 else "0"
                # 추가 컬럼이 있으면 파싱
                strikeouts = self._safe_int(tds[11].get_text(strip=True)) if len(tds) > 11 else 0

                stat_id = f"{player_id}_{self.year}"
                data = {
                    "id": stat_id,
                    "player_id": player_id,
                    "team_id": team_id,
                    "year": self.year,
                    "era": era,
                    "games": games,
                    "wins": wins,
                    "losses": losses,
                    "saves": saves,
                    "holds": holds,
                    "innings": innings,
                    "strikeouts": strikeouts,
                }
                self.pitcher_db.upsert(data, keys="id")
                count += 1
            except Exception:
                continue

        return {"count": count, "message": f"투수 기록 {count}건 갱신"}

    # ──────────────────────────────────────────────
    # 4. 경기 일정/결과 수집
    # ──────────────────────────────────────────────
    def scrape_games(self, date_str=""):
        """특정 날짜의 경기 일정/결과 수집"""
        if not date_str:
            date_str = datetime.date.today().strftime("%Y-%m-%d")

        parts = date_str.split("-")
        year = parts[0]
        month = parts[1]

        url = f"{self.BASE_URL}/Schedule/Schedule.aspx"
        soup = self._get(url)

        # 스케줄 페이지는 ASP.NET 폼 기반이라 직접 파싱이 복잡
        # 현재 월의 경기 목록에서 해당 날짜 경기만 추출
        schedule_rows = soup.select("table tbody tr")
        count = 0

        for row in schedule_rows:
            tds = row.select("td")
            if len(tds) < 5:
                continue
            try:
                date_td = tds[0].get_text(strip=True)
                if not date_td:
                    continue

                # 날짜 파싱 (MM.DD(요일) 형태)
                time_text = tds[1].get_text(strip=True) if len(tds) > 1 else ""
                away_text = tds[2].get_text(strip=True) if len(tds) > 2 else ""
                score_text = tds[3].get_text(strip=True) if len(tds) > 3 else ""
                home_text = tds[4].get_text(strip=True) if len(tds) > 4 else ""

                away_id = self._team_id(away_text)
                home_id = self._team_id(home_text)

                if not away_id or not home_id:
                    continue

                # 스코어 파싱 (예: "5:3", "vs" 등)
                home_score = 0
                away_score = 0
                status = "scheduled"
                if ":" in score_text and score_text.replace(":", "").replace(" ", "").isdigit():
                    parts = score_text.split(":")
                    away_score = self._safe_int(parts[0])
                    home_score = self._safe_int(parts[1])
                    status = "finished"

                game_id = f"{date_str}_{away_id}_{home_id}"
                data = {
                    "id": game_id,
                    "date": date_str,
                    "time": time_text[:5] if time_text else "18:30",
                    "home_team_id": home_id,
                    "away_team_id": away_id,
                    "home_score": home_score,
                    "away_score": away_score,
                    "status": status,
                    "year": int(year),
                }
                self.game_db.upsert(data, keys="id")
                count += 1
            except Exception:
                continue

        return {"count": count, "message": f"경기 일정 {count}건 갱신"}

    # ──────────────────────────────────────────────
    # 5. 전체 동기화
    # ──────────────────────────────────────────────
    def sync_all(self):
        results = {}
        try:
            results["standings"] = self.scrape_standings()
        except Exception as e:
            results["standings"] = {"error": str(e), "count": 0}
        try:
            results["hitters"] = self.scrape_hitters()
        except Exception as e:
            results["hitters"] = {"error": str(e), "count": 0}
        try:
            results["pitchers"] = self.scrape_pitchers()
        except Exception as e:
            results["pitchers"] = {"error": str(e), "count": 0}
        try:
            results["games"] = self.scrape_games()
        except Exception as e:
            results["games"] = {"error": str(e), "count": 0}
        return results

Model = KboScraper
