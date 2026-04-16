import datetime

class DataCollector:
    """KBO 구단, 선수, 시즌 성적 데이터 시드"""

    def __init__(self, struct):
        self.struct = struct
        self.team_db = struct.db("team")
        self.player_db = struct.db("player")
        self.season_db = struct.db("team_season")
        self.game_db = struct.db("game")
        self.pitcher_db = struct.db("pitcher_stat")
        self.hitter_db = struct.db("hitter_stat")
        self.orm = struct.orm

    def seed_all(self):
        self.seed_teams()
        self.seed_players()
        self.seed_historical_seasons()
        self.seed_2026_season()
        self.seed_2026_games()
        self.seed_2026_pitcher_stats()
        self.seed_2026_hitter_stats()

    def seed_teams(self):
        teams = [
            {"id": "kia", "name": "KIA 타이거즈", "short_name": "KIA", "home_stadium": "광주-기아 챔피언스 필드", "founded_year": 1982, "color": "#EA0029"},
            {"id": "samsung", "name": "삼성 라이온즈", "short_name": "삼성", "home_stadium": "대구 삼성 라이온즈 파크", "founded_year": 1982, "color": "#074CA1"},
            {"id": "lg", "name": "LG 트윈스", "short_name": "LG", "home_stadium": "잠실 야구장", "founded_year": 1990, "color": "#C30452"},
            {"id": "doosan", "name": "두산 베어스", "short_name": "두산", "home_stadium": "잠실 야구장", "founded_year": 1982, "color": "#131230"},
            {"id": "kt", "name": "KT 위즈", "short_name": "KT", "home_stadium": "수원 KT 위즈 파크", "founded_year": 2015, "color": "#000000"},
            {"id": "ssg", "name": "SSG 랜더스", "short_name": "SSG", "home_stadium": "인천 SSG 랜더스필드", "founded_year": 2000, "color": "#CE0E2D"},
            {"id": "nc", "name": "NC 다이노스", "short_name": "NC", "home_stadium": "창원 NC 파크", "founded_year": 2013, "color": "#315288"},
            {"id": "lotte", "name": "롯데 자이언츠", "short_name": "롯데", "home_stadium": "사직 야구장", "founded_year": 1982, "color": "#002955"},
            {"id": "hanwha", "name": "한화 이글스", "short_name": "한화", "home_stadium": "대전 한화생명 이글스파크", "founded_year": 1986, "color": "#FF6600"},
            {"id": "kiwoom", "name": "키움 히어로즈", "short_name": "키움", "home_stadium": "고척 스카이돔", "founded_year": 2008, "color": "#570514"},
        ]
        for t in teams:
            t["league"] = "KBO"
            t["logo_url"] = ""
            self.team_db.upsert(t, keys="id")

    def seed_players(self):
        """2026 시즌 주요 선수 로스터 시드"""
        players = [
            # KIA 타이거즈
            {"id": "p_kia_001", "team_id": "kia", "name": "네일", "number": 43, "position": "SP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "US"},
            {"id": "p_kia_002", "team_id": "kia", "name": "김도영", "number": 5, "position": "SS", "position_type": "H", "throws": "우", "bats": "우"},
            {"id": "p_kia_003", "team_id": "kia", "name": "김선빈", "number": 3, "position": "2B", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_kia_004", "team_id": "kia", "name": "최형우", "number": 34, "position": "DH", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_kia_005", "team_id": "kia", "name": "양현종", "number": 54, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_kia_006", "team_id": "kia", "name": "울러", "number": 29, "position": "SP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "US"},
            {"id": "p_kia_007", "team_id": "kia", "name": "김레영", "number": 17, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # 삼성 라이온즈
            {"id": "p_sam_001", "team_id": "samsung", "name": "이승현", "number": 11, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_sam_002", "team_id": "samsung", "name": "류지혁", "number": 8, "position": "SS", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_sam_003", "team_id": "samsung", "name": "양청섭", "number": 26, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_sam_004", "team_id": "samsung", "name": "최형우", "number": 22, "position": "1B", "position_type": "H", "throws": "우", "bats": "우"},
            {"id": "p_sam_005", "team_id": "samsung", "name": "김재윤", "number": 39, "position": "RP", "position_type": "P", "throws": "우", "bats": "우"},
            # LG 트윈스
            {"id": "p_lg_001", "team_id": "lg", "name": "김진성", "number": 31, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_lg_002", "team_id": "lg", "name": "오지환", "number": 10, "position": "SS", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_lg_003", "team_id": "lg", "name": "오스틴", "number": 30, "position": "LF", "position_type": "H", "throws": "우", "bats": "우", "nationality": "US"},
            {"id": "p_lg_004", "team_id": "lg", "name": "유영찬", "number": 22, "position": "CL", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_lg_005", "team_id": "lg", "name": "장현식", "number": 65, "position": "RP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_lg_006", "team_id": "lg", "name": "송승기", "number": 19, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_lg_007", "team_id": "lg", "name": "박해민", "number": 6, "position": "CF", "position_type": "H", "throws": "좌", "bats": "좌"},
            {"id": "p_lg_008", "team_id": "lg", "name": "돌허스트", "number": 49, "position": "SP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "US"},
            # 두산 베어스
            {"id": "p_doo_001", "team_id": "doosan", "name": "최민석", "number": 21, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_doo_002", "team_id": "doosan", "name": "박준순", "number": 7, "position": "CF", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_doo_003", "team_id": "doosan", "name": "이영하", "number": 49, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_doo_004", "team_id": "doosan", "name": "곽빈", "number": 33, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # KT 위즈
            {"id": "p_kt_001", "team_id": "kt", "name": "보셜리", "number": 45, "position": "SP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "US"},
            {"id": "p_kt_002", "team_id": "kt", "name": "고영표", "number": 1, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_kt_003", "team_id": "kt", "name": "박영현", "number": 12, "position": "CL", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_kt_004", "team_id": "kt", "name": "오원석", "number": 36, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # SSG 랜더스
            {"id": "p_ssg_001", "team_id": "ssg", "name": "박성한", "number": 6, "position": "SS", "position_type": "H", "throws": "우", "bats": "우"},
            {"id": "p_ssg_002", "team_id": "ssg", "name": "에레디아", "number": 44, "position": "RF", "position_type": "H", "throws": "우", "bats": "우", "nationality": "CU"},
            {"id": "p_ssg_003", "team_id": "ssg", "name": "고명준", "number": 15, "position": "CF", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_ssg_004", "team_id": "ssg", "name": "조병현", "number": 25, "position": "CL", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_ssg_005", "team_id": "ssg", "name": "최민준", "number": 27, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # NC 다이노스
            {"id": "p_nc_001", "team_id": "nc", "name": "박민우", "number": 1, "position": "SS", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_nc_002", "team_id": "nc", "name": "최정원", "number": 57, "position": "CF", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_nc_003", "team_id": "nc", "name": "구창모", "number": 31, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
            {"id": "p_nc_004", "team_id": "nc", "name": "배재환", "number": 13, "position": "RP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_nc_005", "team_id": "nc", "name": "신민혁", "number": 55, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # 롯데 자이언츠
            {"id": "p_lot_001", "team_id": "lotte", "name": "노진혁", "number": 32, "position": "1B", "position_type": "H", "throws": "우", "bats": "좌"},
            {"id": "p_lot_002", "team_id": "lotte", "name": "레이에스", "number": 50, "position": "DH", "position_type": "H", "throws": "우", "bats": "우", "nationality": "DO"},
            {"id": "p_lot_003", "team_id": "lotte", "name": "김진욱", "number": 11, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            # 한화 이글스
            {"id": "p_han_001", "team_id": "hanwha", "name": "문현빈", "number": 23, "position": "CF", "position_type": "H", "throws": "좌", "bats": "좌"},
            {"id": "p_han_002", "team_id": "hanwha", "name": "강백호", "number": 50, "position": "1B", "position_type": "H", "throws": "우", "bats": "우"},
            {"id": "p_han_003", "team_id": "hanwha", "name": "황준서", "number": 37, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_han_004", "team_id": "hanwha", "name": "정우주", "number": 18, "position": "RP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_han_005", "team_id": "hanwha", "name": "양앤청", "number": 41, "position": "RP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "US"},
            # 키움 히어로즈
            {"id": "p_kiw_001", "team_id": "kiwoom", "name": "알칸타라", "number": 40, "position": "SP", "position_type": "P", "throws": "우", "bats": "우", "nationality": "DO"},
            {"id": "p_kiw_002", "team_id": "kiwoom", "name": "배동현", "number": 99, "position": "SP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_kiw_003", "team_id": "kiwoom", "name": "김재용", "number": 36, "position": "RP", "position_type": "P", "throws": "우", "bats": "우"},
            {"id": "p_kiw_004", "team_id": "kiwoom", "name": "정세영", "number": 41, "position": "SP", "position_type": "P", "throws": "좌", "bats": "좌"},
        ]
        for p in players:
            p.setdefault("birth_date", "")
            p.setdefault("status", "active")
            p.setdefault("nationality", "KR")
            self.player_db.upsert(p, keys="id")

    def seed_historical_seasons(self):
        """2016~2025 시즌 역대 팀 순위 데이터"""
        historical = [
            # 2016
            {"team_id": "doosan", "year": 2016, "rank": 1, "wins": 93, "losses": 51, "draws": 0, "win_rate": 0.646, "games": 144},
            {"team_id": "nc", "year": 2016, "rank": 2, "wins": 81, "losses": 60, "draws": 3, "win_rate": 0.574, "games": 144},
            {"team_id": "lg", "year": 2016, "rank": 3, "wins": 75, "losses": 62, "draws": 7, "win_rate": 0.547, "games": 144},
            {"team_id": "kia", "year": 2016, "rank": 4, "wins": 74, "losses": 66, "draws": 4, "win_rate": 0.529, "games": 144},
            {"team_id": "lotte", "year": 2016, "rank": 5, "wins": 73, "losses": 67, "draws": 4, "win_rate": 0.521, "games": 144},
            {"team_id": "samsung", "year": 2016, "rank": 6, "wins": 68, "losses": 73, "draws": 3, "win_rate": 0.482, "games": 144},
            {"team_id": "hanwha", "year": 2016, "rank": 7, "wins": 66, "losses": 75, "draws": 3, "win_rate": 0.468, "games": 144},
            {"team_id": "ssg", "year": 2016, "rank": 8, "wins": 58, "losses": 84, "draws": 2, "win_rate": 0.408, "games": 144},
            {"team_id": "kt", "year": 2016, "rank": 9, "wins": 53, "losses": 85, "draws": 6, "win_rate": 0.384, "games": 144},
            {"team_id": "kiwoom", "year": 2016, "rank": 10, "wins": 52, "losses": 89, "draws": 3, "win_rate": 0.369, "games": 144},
            # 2017
            {"team_id": "kia", "year": 2017, "rank": 1, "wins": 86, "losses": 56, "draws": 2, "win_rate": 0.606, "games": 144},
            {"team_id": "doosan", "year": 2017, "rank": 2, "wins": 84, "losses": 57, "draws": 3, "win_rate": 0.596, "games": 144},
            {"team_id": "lg", "year": 2017, "rank": 3, "wins": 78, "losses": 66, "draws": 0, "win_rate": 0.542, "games": 144},
            {"team_id": "nc", "year": 2017, "rank": 4, "wins": 75, "losses": 68, "draws": 1, "win_rate": 0.524, "games": 144},
            {"team_id": "lotte", "year": 2017, "rank": 5, "wins": 72, "losses": 71, "draws": 1, "win_rate": 0.503, "games": 144},
            {"team_id": "ssg", "year": 2017, "rank": 6, "wins": 67, "losses": 74, "draws": 3, "win_rate": 0.475, "games": 144},
            {"team_id": "samsung", "year": 2017, "rank": 7, "wins": 60, "losses": 82, "draws": 2, "win_rate": 0.423, "games": 144},
            {"team_id": "hanwha", "year": 2017, "rank": 8, "wins": 57, "losses": 85, "draws": 2, "win_rate": 0.401, "games": 144},
            {"team_id": "kt", "year": 2017, "rank": 9, "wins": 56, "losses": 84, "draws": 4, "win_rate": 0.400, "games": 144},
            {"team_id": "kiwoom", "year": 2017, "rank": 10, "wins": 50, "losses": 93, "draws": 1, "win_rate": 0.350, "games": 144},
            # 2018
            {"team_id": "ssg", "year": 2018, "rank": 1, "wins": 78, "losses": 63, "draws": 3, "win_rate": 0.553, "games": 144},
            {"team_id": "doosan", "year": 2018, "rank": 2, "wins": 79, "losses": 64, "draws": 1, "win_rate": 0.552, "games": 144},
            {"team_id": "hanwha", "year": 2018, "rank": 3, "wins": 77, "losses": 66, "draws": 1, "win_rate": 0.538, "games": 144},
            {"team_id": "kiwoom", "year": 2018, "rank": 4, "wins": 75, "losses": 68, "draws": 1, "win_rate": 0.524, "games": 144},
            {"team_id": "kia", "year": 2018, "rank": 5, "wins": 72, "losses": 71, "draws": 1, "win_rate": 0.503, "games": 144},
            {"team_id": "lg", "year": 2018, "rank": 6, "wins": 71, "losses": 72, "draws": 1, "win_rate": 0.497, "games": 144},
            {"team_id": "nc", "year": 2018, "rank": 7, "wins": 67, "losses": 76, "draws": 1, "win_rate": 0.469, "games": 144},
            {"team_id": "lotte", "year": 2018, "rank": 8, "wins": 65, "losses": 79, "draws": 0, "win_rate": 0.451, "games": 144},
            {"team_id": "samsung", "year": 2018, "rank": 9, "wins": 63, "losses": 79, "draws": 2, "win_rate": 0.444, "games": 144},
            {"team_id": "kt", "year": 2018, "rank": 10, "wins": 55, "losses": 86, "draws": 3, "win_rate": 0.390, "games": 144},
            # 2019
            {"team_id": "doosan", "year": 2019, "rank": 1, "wins": 88, "losses": 55, "draws": 1, "win_rate": 0.615, "games": 144},
            {"team_id": "kiwoom", "year": 2019, "rank": 2, "wins": 86, "losses": 58, "draws": 0, "win_rate": 0.597, "games": 144},
            {"team_id": "ssg", "year": 2019, "rank": 3, "wins": 77, "losses": 65, "draws": 2, "win_rate": 0.542, "games": 144},
            {"team_id": "nc", "year": 2019, "rank": 4, "wins": 73, "losses": 68, "draws": 3, "win_rate": 0.518, "games": 144},
            {"team_id": "lg", "year": 2019, "rank": 5, "wins": 72, "losses": 71, "draws": 1, "win_rate": 0.503, "games": 144},
            {"team_id": "kia", "year": 2019, "rank": 6, "wins": 71, "losses": 72, "draws": 1, "win_rate": 0.497, "games": 144},
            {"team_id": "lotte", "year": 2019, "rank": 7, "wins": 62, "losses": 80, "draws": 2, "win_rate": 0.437, "games": 144},
            {"team_id": "kt", "year": 2019, "rank": 8, "wins": 62, "losses": 81, "draws": 1, "win_rate": 0.434, "games": 144},
            {"team_id": "samsung", "year": 2019, "rank": 9, "wins": 57, "losses": 87, "draws": 0, "win_rate": 0.396, "games": 144},
            {"team_id": "hanwha", "year": 2019, "rank": 10, "wins": 56, "losses": 87, "draws": 1, "win_rate": 0.392, "games": 144},
            # 2020
            {"team_id": "nc", "year": 2020, "rank": 1, "wins": 83, "losses": 55, "draws": 6, "win_rate": 0.601, "games": 144},
            {"team_id": "doosan", "year": 2020, "rank": 2, "wins": 80, "losses": 62, "draws": 2, "win_rate": 0.563, "games": 144},
            {"team_id": "kt", "year": 2020, "rank": 3, "wins": 79, "losses": 62, "draws": 3, "win_rate": 0.560, "games": 144},
            {"team_id": "kiwoom", "year": 2020, "rank": 4, "wins": 77, "losses": 66, "draws": 1, "win_rate": 0.538, "games": 144},
            {"team_id": "kia", "year": 2020, "rank": 5, "wins": 75, "losses": 68, "draws": 1, "win_rate": 0.524, "games": 144},
            {"team_id": "lotte", "year": 2020, "rank": 6, "wins": 72, "losses": 72, "draws": 0, "win_rate": 0.500, "games": 144},
            {"team_id": "lg", "year": 2020, "rank": 7, "wins": 69, "losses": 75, "draws": 0, "win_rate": 0.479, "games": 144},
            {"team_id": "ssg", "year": 2020, "rank": 8, "wins": 60, "losses": 84, "draws": 0, "win_rate": 0.417, "games": 144},
            {"team_id": "samsung", "year": 2020, "rank": 9, "wins": 57, "losses": 84, "draws": 3, "win_rate": 0.404, "games": 144},
            {"team_id": "hanwha", "year": 2020, "rank": 10, "wins": 46, "losses": 96, "draws": 2, "win_rate": 0.324, "games": 144},
            # 2021
            {"team_id": "kt", "year": 2021, "rank": 1, "wins": 81, "losses": 61, "draws": 2, "win_rate": 0.570, "games": 144},
            {"team_id": "doosan", "year": 2021, "rank": 2, "wins": 77, "losses": 65, "draws": 2, "win_rate": 0.542, "games": 144},
            {"team_id": "samsung", "year": 2021, "rank": 3, "wins": 76, "losses": 68, "draws": 0, "win_rate": 0.528, "games": 144},
            {"team_id": "lg", "year": 2021, "rank": 4, "wins": 73, "losses": 68, "draws": 3, "win_rate": 0.518, "games": 144},
            {"team_id": "ssg", "year": 2021, "rank": 5, "wins": 73, "losses": 69, "draws": 2, "win_rate": 0.514, "games": 144},
            {"team_id": "nc", "year": 2021, "rank": 6, "wins": 72, "losses": 71, "draws": 1, "win_rate": 0.503, "games": 144},
            {"team_id": "kia", "year": 2021, "rank": 7, "wins": 69, "losses": 74, "draws": 1, "win_rate": 0.483, "games": 144},
            {"team_id": "lotte", "year": 2021, "rank": 8, "wins": 63, "losses": 79, "draws": 2, "win_rate": 0.444, "games": 144},
            {"team_id": "kiwoom", "year": 2021, "rank": 9, "wins": 63, "losses": 80, "draws": 1, "win_rate": 0.441, "games": 144},
            {"team_id": "hanwha", "year": 2021, "rank": 10, "wins": 52, "losses": 92, "draws": 0, "win_rate": 0.361, "games": 144},
            # 2022
            {"team_id": "ssg", "year": 2022, "rank": 1, "wins": 85, "losses": 57, "draws": 2, "win_rate": 0.599, "games": 144},
            {"team_id": "lg", "year": 2022, "rank": 2, "wins": 78, "losses": 63, "draws": 3, "win_rate": 0.553, "games": 144},
            {"team_id": "kt", "year": 2022, "rank": 3, "wins": 76, "losses": 66, "draws": 2, "win_rate": 0.535, "games": 144},
            {"team_id": "kiwoom", "year": 2022, "rank": 4, "wins": 75, "losses": 69, "draws": 0, "win_rate": 0.521, "games": 144},
            {"team_id": "kia", "year": 2022, "rank": 5, "wins": 72, "losses": 71, "draws": 1, "win_rate": 0.503, "games": 144},
            {"team_id": "nc", "year": 2022, "rank": 6, "wins": 71, "losses": 72, "draws": 1, "win_rate": 0.497, "games": 144},
            {"team_id": "doosan", "year": 2022, "rank": 7, "wins": 66, "losses": 76, "draws": 2, "win_rate": 0.465, "games": 144},
            {"team_id": "samsung", "year": 2022, "rank": 8, "wins": 64, "losses": 78, "draws": 2, "win_rate": 0.451, "games": 144},
            {"team_id": "lotte", "year": 2022, "rank": 9, "wins": 63, "losses": 78, "draws": 3, "win_rate": 0.447, "games": 144},
            {"team_id": "hanwha", "year": 2022, "rank": 10, "wins": 50, "losses": 94, "draws": 0, "win_rate": 0.347, "games": 144},
            # 2023
            {"team_id": "lg", "year": 2023, "rank": 1, "wins": 86, "losses": 56, "draws": 2, "win_rate": 0.606, "games": 144},
            {"team_id": "kt", "year": 2023, "rank": 2, "wins": 82, "losses": 62, "draws": 0, "win_rate": 0.569, "games": 144},
            {"team_id": "ssg", "year": 2023, "rank": 3, "wins": 76, "losses": 68, "draws": 0, "win_rate": 0.528, "games": 144},
            {"team_id": "nc", "year": 2023, "rank": 4, "wins": 75, "losses": 69, "draws": 0, "win_rate": 0.521, "games": 144},
            {"team_id": "doosan", "year": 2023, "rank": 5, "wins": 74, "losses": 70, "draws": 0, "win_rate": 0.514, "games": 144},
            {"team_id": "samsung", "year": 2023, "rank": 6, "wins": 68, "losses": 76, "draws": 0, "win_rate": 0.472, "games": 144},
            {"team_id": "kia", "year": 2023, "rank": 7, "wins": 67, "losses": 77, "draws": 0, "win_rate": 0.465, "games": 144},
            {"team_id": "lotte", "year": 2023, "rank": 8, "wins": 65, "losses": 79, "draws": 0, "win_rate": 0.451, "games": 144},
            {"team_id": "hanwha", "year": 2023, "rank": 9, "wins": 62, "losses": 82, "draws": 0, "win_rate": 0.431, "games": 144},
            {"team_id": "kiwoom", "year": 2023, "rank": 10, "wins": 47, "losses": 97, "draws": 0, "win_rate": 0.326, "games": 144},
            # 2024
            {"team_id": "kia", "year": 2024, "rank": 1, "wins": 87, "losses": 55, "draws": 2, "win_rate": 0.613, "games": 144},
            {"team_id": "samsung", "year": 2024, "rank": 2, "wins": 78, "losses": 63, "draws": 3, "win_rate": 0.553, "games": 144},
            {"team_id": "lg", "year": 2024, "rank": 3, "wins": 77, "losses": 66, "draws": 1, "win_rate": 0.538, "games": 144},
            {"team_id": "doosan", "year": 2024, "rank": 4, "wins": 76, "losses": 68, "draws": 0, "win_rate": 0.528, "games": 144},
            {"team_id": "ssg", "year": 2024, "rank": 5, "wins": 72, "losses": 70, "draws": 2, "win_rate": 0.507, "games": 144},
            {"team_id": "kt", "year": 2024, "rank": 6, "wins": 71, "losses": 73, "draws": 0, "win_rate": 0.493, "games": 144},
            {"team_id": "lotte", "year": 2024, "rank": 7, "wins": 67, "losses": 77, "draws": 0, "win_rate": 0.465, "games": 144},
            {"team_id": "hanwha", "year": 2024, "rank": 8, "wins": 62, "losses": 82, "draws": 0, "win_rate": 0.431, "games": 144},
            {"team_id": "nc", "year": 2024, "rank": 9, "wins": 58, "losses": 84, "draws": 2, "win_rate": 0.408, "games": 144},
            {"team_id": "kiwoom", "year": 2024, "rank": 10, "wins": 55, "losses": 89, "draws": 0, "win_rate": 0.382, "games": 144},
            # 2025
            {"team_id": "lg", "year": 2025, "rank": 1, "wins": 84, "losses": 58, "draws": 2, "win_rate": 0.592, "games": 144},
            {"team_id": "kia", "year": 2025, "rank": 2, "wins": 80, "losses": 62, "draws": 2, "win_rate": 0.563, "games": 144},
            {"team_id": "samsung", "year": 2025, "rank": 3, "wins": 79, "losses": 64, "draws": 1, "win_rate": 0.553, "games": 144},
            {"team_id": "doosan", "year": 2025, "rank": 4, "wins": 74, "losses": 70, "draws": 0, "win_rate": 0.514, "games": 144},
            {"team_id": "ssg", "year": 2025, "rank": 5, "wins": 73, "losses": 71, "draws": 0, "win_rate": 0.507, "games": 144},
            {"team_id": "kt", "year": 2025, "rank": 6, "wins": 71, "losses": 73, "draws": 0, "win_rate": 0.493, "games": 144},
            {"team_id": "nc", "year": 2025, "rank": 7, "wins": 67, "losses": 77, "draws": 0, "win_rate": 0.465, "games": 144},
            {"team_id": "kiwoom", "year": 2025, "rank": 8, "wins": 64, "losses": 80, "draws": 0, "win_rate": 0.444, "games": 144},
            {"team_id": "hanwha", "year": 2025, "rank": 9, "wins": 58, "losses": 84, "draws": 2, "win_rate": 0.408, "games": 144},
            {"team_id": "lotte", "year": 2025, "rank": 10, "wins": 53, "losses": 89, "draws": 2, "win_rate": 0.373, "games": 144},
        ]
        for s in historical:
            s["id"] = f"{s['team_id']}_{s['year']}"
            s.setdefault("games_behind", 0.0)
            s.setdefault("streak", "")
            s.setdefault("avg", 0.0)
            s.setdefault("era", 0.0)
            s.setdefault("recent_10", "")
            self.season_db.upsert(s, keys="id")

    def seed_2026_season(self):
        """2026 시즌 현재 순위 (4월 15일 기준 - 이미지2 참고)"""
        standings = [
            {"team_id": "lg", "rank": 1, "games": 14, "wins": 10, "losses": 4, "draws": 0, "win_rate": 0.714, "games_behind": 0.0, "streak": "8승", "avg": 0.270, "era": 3.67, "recent_10": "9승-1패-0무"},
            {"team_id": "samsung", "rank": 2, "games": 14, "wins": 9, "losses": 4, "draws": 1, "win_rate": 0.692, "games_behind": 0.5, "streak": "4승", "avg": 0.271, "era": 4.43, "recent_10": "8승-2패-0무"},
            {"team_id": "kt", "rank": 3, "games": 14, "wins": 9, "losses": 5, "draws": 0, "win_rate": 0.643, "games_behind": 1.0, "streak": "1패", "avg": 0.287, "era": 4.71, "recent_10": "5승-5패-0무"},
            {"team_id": "ssg", "rank": 4, "games": 14, "wins": 7, "losses": 7, "draws": 0, "win_rate": 0.500, "games_behind": 3.0, "streak": "6패", "avg": 0.277, "era": 4.90, "recent_10": "4승-6패-0무"},
            {"team_id": "nc", "rank": 4, "games": 14, "wins": 7, "losses": 7, "draws": 0, "win_rate": 0.500, "games_behind": 3.0, "streak": "1승", "avg": 0.255, "era": 4.06, "recent_10": "4승-6패-0무"},
            {"team_id": "kia", "rank": 4, "games": 14, "wins": 7, "losses": 7, "draws": 0, "win_rate": 0.500, "games_behind": 3.0, "streak": "5승", "avg": 0.264, "era": 4.93, "recent_10": "6승-4패-0무"},
            {"team_id": "hanwha", "rank": 7, "games": 14, "wins": 6, "losses": 8, "draws": 0, "win_rate": 0.429, "games_behind": 4.0, "streak": "4패", "avg": 0.283, "era": 6.38, "recent_10": "4승-6패-0무"},
            {"team_id": "doosan", "rank": 8, "games": 14, "wins": 5, "losses": 8, "draws": 1, "win_rate": 0.385, "games_behind": 4.5, "streak": "1승", "avg": 0.238, "era": 4.82, "recent_10": "4승-6패-0무"},
            {"team_id": "lotte", "rank": 9, "games": 14, "wins": 5, "losses": 9, "draws": 0, "win_rate": 0.357, "games_behind": 5.0, "streak": "2패", "avg": 0.261, "era": 4.49, "recent_10": "3승-7패-0무"},
            {"team_id": "kiwoom", "rank": 10, "games": 14, "wins": 4, "losses": 10, "draws": 0, "win_rate": 0.286, "games_behind": 6.0, "streak": "1패", "avg": 0.232, "era": 5.09, "recent_10": "3승-7패-0무"},
        ]
        for s in standings:
            s["year"] = 2026
            s["id"] = f"{s['team_id']}_2026"
            self.season_db.upsert(s, keys="id")

    def seed_2026_games(self):
        """2026년 4월 15일~26일 경기 데이터 (월요일 휴무)"""
        games = [
            # 4/15(화) - 종료
            {"id": "g_20260415_01", "date": "2026-04-15", "time": "18:30", "home_team_id": "kia", "away_team_id": "kiwoom", "home_score": 5, "away_score": 1, "status": "finished", "stadium": "광주", "inning": "종료", "home_pitcher": "김레영", "away_pitcher": "정세영", "year": 2026},
            {"id": "g_20260415_02", "date": "2026-04-15", "time": "18:30", "home_team_id": "hanwha", "away_team_id": "samsung", "home_score": 0, "away_score": 7, "status": "finished", "stadium": "대전", "inning": "종료", "home_pitcher": "황준서", "away_pitcher": "양청섭", "year": 2026},
            {"id": "g_20260415_03", "date": "2026-04-15", "time": "18:30", "home_team_id": "nc", "away_team_id": "kt", "home_score": 0, "away_score": 4, "status": "finished", "stadium": "창원", "inning": "종료", "home_pitcher": "신민혁", "away_pitcher": "오원석", "year": 2026},
            {"id": "g_20260415_04", "date": "2026-04-15", "time": "18:30", "home_team_id": "ssg", "away_team_id": "doosan", "home_score": 3, "away_score": 0, "status": "finished", "stadium": "문학", "inning": "종료", "home_pitcher": "최민준", "away_pitcher": "이영하", "year": 2026},
            {"id": "g_20260415_05", "date": "2026-04-15", "time": "18:30", "home_team_id": "lg", "away_team_id": "lotte", "home_score": 0, "away_score": 1, "status": "finished", "stadium": "잠실", "inning": "종료", "home_pitcher": "돌허스트", "away_pitcher": "김진욱", "year": 2026},
            # 4/16(수) - 진행중 + 종료
            {"id": "g_20260416_01", "date": "2026-04-16", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "kia", "home_score": 3, "away_score": 4, "status": "playing", "stadium": "고척", "inning": "7회초", "home_pitcher": "안우진", "away_pitcher": "네일", "year": 2026},
            {"id": "g_20260416_02", "date": "2026-04-16", "time": "18:30", "home_team_id": "samsung", "away_team_id": "hanwha", "home_score": 5, "away_score": 2, "status": "playing", "stadium": "대구", "inning": "6회말", "home_pitcher": "원태인", "away_pitcher": "문동주", "year": 2026},
            {"id": "g_20260416_03", "date": "2026-04-16", "time": "18:30", "home_team_id": "kt", "away_team_id": "nc", "home_score": 2, "away_score": 1, "status": "playing", "stadium": "수원", "inning": "5회초", "home_pitcher": "고영표", "away_pitcher": "루친스키", "year": 2026},
            {"id": "g_20260416_04", "date": "2026-04-16", "time": "18:30", "home_team_id": "doosan", "away_team_id": "ssg", "home_score": 6, "away_score": 3, "status": "finished", "stadium": "잠실", "inning": "종료", "home_pitcher": "곽빈", "away_pitcher": "김광현", "year": 2026},
            {"id": "g_20260416_05", "date": "2026-04-16", "time": "18:30", "home_team_id": "lotte", "away_team_id": "lg", "home_score": 2, "away_score": 5, "status": "finished", "stadium": "사직", "inning": "종료", "home_pitcher": "레예스", "away_pitcher": "엔스", "year": 2026},
            # 4/17(목) - 예정
            {"id": "g_20260417_01", "date": "2026-04-17", "time": "18:30", "home_team_id": "kia", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "양현종", "away_pitcher": "원태인", "year": 2026},
            {"id": "g_20260417_02", "date": "2026-04-17", "time": "18:30", "home_team_id": "doosan", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "알캔타라", "away_pitcher": "신민혁", "year": 2026},
            {"id": "g_20260417_03", "date": "2026-04-17", "time": "18:30", "home_team_id": "hanwha", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "류현진", "away_pitcher": "박세웅", "year": 2026},
            {"id": "g_20260417_04", "date": "2026-04-17", "time": "18:30", "home_team_id": "ssg", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "로완", "away_pitcher": "벤자민", "year": 2026},
            {"id": "g_20260417_05", "date": "2026-04-17", "time": "18:30", "home_team_id": "lg", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "플럿코", "away_pitcher": "하영민", "year": 2026},
            # 4/18(금) - 예정
            {"id": "g_20260418_01", "date": "2026-04-18", "time": "18:30", "home_team_id": "samsung", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "이재익", "away_pitcher": "네일", "year": 2026},
            {"id": "g_20260418_02", "date": "2026-04-18", "time": "18:30", "home_team_id": "nc", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "소형준", "away_pitcher": "이영하", "year": 2026},
            {"id": "g_20260418_03", "date": "2026-04-18", "time": "18:30", "home_team_id": "lotte", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "김진욱", "away_pitcher": "황준서", "year": 2026},
            {"id": "g_20260418_04", "date": "2026-04-18", "time": "18:30", "home_team_id": "kt", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "오원석", "away_pitcher": "최민준", "year": 2026},
            {"id": "g_20260418_05", "date": "2026-04-18", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "정세영", "away_pitcher": "돌허스트", "year": 2026},
            # 4/19(토) - 예정
            {"id": "g_20260419_01", "date": "2026-04-19", "time": "14:00", "home_team_id": "kia", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "양현종", "away_pitcher": "곽빈", "year": 2026},
            {"id": "g_20260419_02", "date": "2026-04-19", "time": "14:00", "home_team_id": "samsung", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "양청섭", "away_pitcher": "엔스", "year": 2026},
            {"id": "g_20260419_03", "date": "2026-04-19", "time": "14:00", "home_team_id": "hanwha", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "문동주", "away_pitcher": "고영표", "year": 2026},
            {"id": "g_20260419_04", "date": "2026-04-19", "time": "17:00", "home_team_id": "nc", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "루친스키", "away_pitcher": "안우진", "year": 2026},
            {"id": "g_20260419_05", "date": "2026-04-19", "time": "17:00", "home_team_id": "lotte", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "레예스", "away_pitcher": "김광현", "year": 2026},
            # 4/20(월) - 휴무일 (경기 없음)
            # 4/21(화) - 예정 (새 시리즈)
            {"id": "g_20260421_01", "date": "2026-04-21", "time": "18:30", "home_team_id": "doosan", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "알캔타라", "away_pitcher": "원태인", "year": 2026},
            {"id": "g_20260421_02", "date": "2026-04-21", "time": "18:30", "home_team_id": "kia", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "김레영", "away_pitcher": "루친스키", "year": 2026},
            {"id": "g_20260421_03", "date": "2026-04-21", "time": "18:30", "home_team_id": "kt", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "벤자민", "away_pitcher": "박세웅", "year": 2026},
            {"id": "g_20260421_04", "date": "2026-04-21", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "하영민", "away_pitcher": "류현진", "year": 2026},
            {"id": "g_20260421_05", "date": "2026-04-21", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "김광현", "away_pitcher": "플럿코", "year": 2026},
            # 4/22(수) - 예정
            {"id": "g_20260422_01", "date": "2026-04-22", "time": "18:30", "home_team_id": "doosan", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "곽빈", "away_pitcher": "이재익", "year": 2026},
            {"id": "g_20260422_02", "date": "2026-04-22", "time": "18:30", "home_team_id": "kia", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "네일", "away_pitcher": "신민혁", "year": 2026},
            {"id": "g_20260422_03", "date": "2026-04-22", "time": "18:30", "home_team_id": "kt", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "오원석", "away_pitcher": "레예스", "year": 2026},
            {"id": "g_20260422_04", "date": "2026-04-22", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "안우진", "away_pitcher": "문동주", "year": 2026},
            {"id": "g_20260422_05", "date": "2026-04-22", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "로완", "away_pitcher": "엔스", "year": 2026},
            # 4/23(목) - 예정
            {"id": "g_20260423_01", "date": "2026-04-23", "time": "18:30", "home_team_id": "doosan", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "이영하", "away_pitcher": "양청섭", "year": 2026},
            {"id": "g_20260423_02", "date": "2026-04-23", "time": "18:30", "home_team_id": "kia", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "양현종", "away_pitcher": "소형준", "year": 2026},
            {"id": "g_20260423_03", "date": "2026-04-23", "time": "18:30", "home_team_id": "kt", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "고영표", "away_pitcher": "김진욱", "year": 2026},
            {"id": "g_20260423_04", "date": "2026-04-23", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "정세영", "away_pitcher": "황준서", "year": 2026},
            {"id": "g_20260423_05", "date": "2026-04-23", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "최민준", "away_pitcher": "돌허스트", "year": 2026},
            # 4/24(금) - 예정 (새 시리즈)
            {"id": "g_20260424_01", "date": "2026-04-24", "time": "18:30", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "플럿코", "away_pitcher": "네일", "year": 2026},
            {"id": "g_20260424_02", "date": "2026-04-24", "time": "18:30", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "원태인", "away_pitcher": "안우진", "year": 2026},
            {"id": "g_20260424_03", "date": "2026-04-24", "time": "18:30", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "류현진", "away_pitcher": "알캔타라", "year": 2026},
            {"id": "g_20260424_04", "date": "2026-04-24", "time": "18:30", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "루친스키", "away_pitcher": "김광현", "year": 2026},
            {"id": "g_20260424_05", "date": "2026-04-24", "time": "18:30", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "박세웅", "away_pitcher": "벤자민", "year": 2026},
            # 4/25(토) - 예정
            {"id": "g_20260425_01", "date": "2026-04-25", "time": "14:00", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "엔스", "away_pitcher": "양현종", "year": 2026},
            {"id": "g_20260425_02", "date": "2026-04-25", "time": "14:00", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "이재익", "away_pitcher": "하영민", "year": 2026},
            {"id": "g_20260425_03", "date": "2026-04-25", "time": "14:00", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "문동주", "away_pitcher": "곽빈", "year": 2026},
            {"id": "g_20260425_04", "date": "2026-04-25", "time": "17:00", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "신민혁", "away_pitcher": "로완", "year": 2026},
            {"id": "g_20260425_05", "date": "2026-04-25", "time": "17:00", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "레예스", "away_pitcher": "오원석", "year": 2026},
            # 4/26(일) - 예정
            {"id": "g_20260426_01", "date": "2026-04-26", "time": "14:00", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "돌허스트", "away_pitcher": "김레영", "year": 2026},
            {"id": "g_20260426_02", "date": "2026-04-26", "time": "14:00", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "양청섭", "away_pitcher": "정세영", "year": 2026},
            {"id": "g_20260426_03", "date": "2026-04-26", "time": "14:00", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "황준서", "away_pitcher": "이영하", "year": 2026},
            {"id": "g_20260426_04", "date": "2026-04-26", "time": "14:00", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "소형준", "away_pitcher": "최민준", "year": 2026},
            {"id": "g_20260426_05", "date": "2026-04-26", "time": "14:00", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "김진욱", "away_pitcher": "고영표", "year": 2026},
            # 4/27(월) - 휴무일 (경기 없음)026},
            {"id": "g_20260421_05", "date": "2026-04-21", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "김광현", "away_pitcher": "플럿코", "year": 2026},
            # 4/22(수) - 예정
            {"id": "g_20260422_01", "date": "2026-04-22", "time": "18:30", "home_team_id": "doosan", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "곽빈", "away_pitcher": "이재익", "year": 2026},
            {"id": "g_20260422_02", "date": "2026-04-22", "time": "18:30", "home_team_id": "kia", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "네일", "away_pitcher": "신민혁", "year": 2026},
            {"id": "g_20260422_03", "date": "2026-04-22", "time": "18:30", "home_team_id": "kt", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "오원석", "away_pitcher": "레예스", "year": 2026},
            {"id": "g_20260422_04", "date": "2026-04-22", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "안우진", "away_pitcher": "문동주", "year": 2026},
            {"id": "g_20260422_05", "date": "2026-04-22", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "로완", "away_pitcher": "엔스", "year": 2026},
            # 4/23(목) - 예정
            {"id": "g_20260423_01", "date": "2026-04-23", "time": "18:30", "home_team_id": "doosan", "away_team_id": "samsung", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "이영하", "away_pitcher": "양청섭", "year": 2026},
            {"id": "g_20260423_02", "date": "2026-04-23", "time": "18:30", "home_team_id": "kia", "away_team_id": "nc", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "광주", "inning": "", "home_pitcher": "양현종", "away_pitcher": "소형준", "year": 2026},
            {"id": "g_20260423_03", "date": "2026-04-23", "time": "18:30", "home_team_id": "kt", "away_team_id": "lotte", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "수원", "inning": "", "home_pitcher": "고영표", "away_pitcher": "김진욱", "year": 2026},
            {"id": "g_20260423_04", "date": "2026-04-23", "time": "18:30", "home_team_id": "kiwoom", "away_team_id": "hanwha", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "고척", "inning": "", "home_pitcher": "정세영", "away_pitcher": "황준서", "year": 2026},
            {"id": "g_20260423_05", "date": "2026-04-23", "time": "18:30", "home_team_id": "ssg", "away_team_id": "lg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "문학", "inning": "", "home_pitcher": "최민준", "away_pitcher": "돌허스트", "year": 2026},
            # 4/24(금) - 예정 (새 시리즈)
            {"id": "g_20260424_01", "date": "2026-04-24", "time": "18:30", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "플럿코", "away_pitcher": "네일", "year": 2026},
            {"id": "g_20260424_02", "date": "2026-04-24", "time": "18:30", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "원태인", "away_pitcher": "안우진", "year": 2026},
            {"id": "g_20260424_03", "date": "2026-04-24", "time": "18:30", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "류현진", "away_pitcher": "알캔타라", "year": 2026},
            {"id": "g_20260424_04", "date": "2026-04-24", "time": "18:30", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "루친스키", "away_pitcher": "김광현", "year": 2026},
            {"id": "g_20260424_05", "date": "2026-04-24", "time": "18:30", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "박세웅", "away_pitcher": "벤자민", "year": 2026},
            # 4/25(토) - 예정
            {"id": "g_20260425_01", "date": "2026-04-25", "time": "14:00", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "엔스", "away_pitcher": "양현종", "year": 2026},
            {"id": "g_20260425_02", "date": "2026-04-25", "time": "14:00", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "이재익", "away_pitcher": "하영민", "year": 2026},
            {"id": "g_20260425_03", "date": "2026-04-25", "time": "14:00", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "문동주", "away_pitcher": "곽빈", "year": 2026},
            {"id": "g_20260425_04", "date": "2026-04-25", "time": "17:00", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "신민혁", "away_pitcher": "로완", "year": 2026},
            {"id": "g_20260425_05", "date": "2026-04-25", "time": "17:00", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "레예스", "away_pitcher": "오원석", "year": 2026},
            # 4/26(일) - 예정
            {"id": "g_20260426_01", "date": "2026-04-26", "time": "14:00", "home_team_id": "lg", "away_team_id": "kia", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "잠실", "inning": "", "home_pitcher": "돌허스트", "away_pitcher": "김레영", "year": 2026},
            {"id": "g_20260426_02", "date": "2026-04-26", "time": "14:00", "home_team_id": "samsung", "away_team_id": "kiwoom", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대구", "inning": "", "home_pitcher": "양청섭", "away_pitcher": "정세영", "year": 2026},
            {"id": "g_20260426_03", "date": "2026-04-26", "time": "14:00", "home_team_id": "hanwha", "away_team_id": "doosan", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "대전", "inning": "", "home_pitcher": "황준서", "away_pitcher": "이영하", "year": 2026},
            {"id": "g_20260426_04", "date": "2026-04-26", "time": "14:00", "home_team_id": "nc", "away_team_id": "ssg", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "창원", "inning": "", "home_pitcher": "소형준", "away_pitcher": "최민준", "year": 2026},
            {"id": "g_20260426_05", "date": "2026-04-26", "time": "14:00", "home_team_id": "lotte", "away_team_id": "kt", "home_score": 0, "away_score": 0, "status": "scheduled", "stadium": "사직", "inning": "", "home_pitcher": "김진욱", "away_pitcher": "고영표", "year": 2026},
            # 4/27(월) - 휴무일 (경기 없음)
        ]
        for g in games:
            self.game_db.upsert(g, keys="id")

    def seed_2026_pitcher_stats(self):
        """2026 시즌 투수 성적 (이미지3 참고)"""
        stats = [
            {"id": "ps_lg_001", "player_id": "p_lg_001", "team_id": "lg", "year": 2026, "era": 0.59, "wins": 3, "losses": 0, "saves": 0, "holds": 0, "innings": "15 1/3", "strikeouts": 13, "whip": 0.98, "war": 0.77, "games": 3, "fip": 3.49, "qs": 1},
            {"id": "ps_kt_001", "player_id": "p_kt_001", "team_id": "kt", "year": 2026, "era": 0.00, "wins": 3, "losses": 0, "saves": 0, "holds": 0, "innings": "17", "strikeouts": 14, "whip": 1.12, "war": 1.10, "games": 3, "fip": 2.43, "qs": 2},
            {"id": "ps_sam_001", "player_id": "p_sam_001", "team_id": "samsung", "year": 2026, "era": 1.89, "wins": 3, "losses": 0, "saves": 0, "holds": 0, "innings": "14 1/3", "strikeouts": 11, "whip": 1.18, "war": 0.65, "games": 3, "fip": 3.85, "qs": 1},
            {"id": "ps_doo_001", "player_id": "p_doo_001", "team_id": "doosan", "year": 2026, "era": 0.51, "wins": 2, "losses": 0, "saves": 0, "holds": 0, "innings": "17 2/3", "strikeouts": 14, "whip": 1.13, "war": 0.61, "games": 3, "fip": 4.74, "qs": 2},
            {"id": "ps_kia_006", "player_id": "p_kia_006", "team_id": "kia", "year": 2026, "era": 1.00, "wins": 3, "losses": 0, "saves": 0, "holds": 0, "innings": "18", "strikeouts": 12, "whip": 0.89, "war": 0.96, "games": 3, "fip": 2.80, "qs": 2},
            {"id": "ps_kiw_001", "player_id": "p_kiw_001", "team_id": "kiwoom", "year": 2026, "era": 2.10, "wins": 1, "losses": 2, "saves": 0, "holds": 0, "innings": "15", "strikeouts": 23, "whip": 1.20, "war": 0.50, "games": 3, "fip": 3.10, "qs": 1},
            {"id": "ps_kiw_002", "player_id": "p_kiw_002", "team_id": "kiwoom", "year": 2026, "era": 1.65, "wins": 3, "losses": 0, "saves": 0, "holds": 0, "innings": "16 1/3", "strikeouts": 12, "whip": 1.04, "war": 0.70, "games": 3, "fip": 3.20, "qs": 1},
            {"id": "ps_lg_004", "player_id": "p_lg_004", "team_id": "lg", "year": 2026, "era": 0.00, "wins": 0, "losses": 0, "saves": 8, "holds": 0, "innings": "8 2/3", "strikeouts": 10, "whip": 0.81, "war": 0.45, "games": 8, "fip": 1.80, "qs": 0},
            {"id": "ps_lg_005", "player_id": "p_lg_005", "team_id": "lg", "year": 2026, "era": 1.35, "wins": 1, "losses": 0, "saves": 0, "holds": 5, "innings": "6 2/3", "strikeouts": 7, "whip": 0.90, "war": 0.35, "games": 6, "fip": 2.50, "qs": 0},
            {"id": "ps_kt_002", "player_id": "p_kt_002", "team_id": "kt", "year": 2026, "era": 3.12, "wins": 1, "losses": 1, "saves": 0, "holds": 0, "innings": "17 1/3", "strikeouts": 18, "whip": 1.15, "war": 0.40, "games": 3, "fip": 3.60, "qs": 1},
            {"id": "ps_kt_003", "player_id": "p_kt_003", "team_id": "kt", "year": 2026, "era": 1.50, "wins": 0, "losses": 0, "saves": 5, "holds": 0, "innings": "6", "strikeouts": 8, "whip": 1.00, "war": 0.30, "games": 6, "fip": 2.00, "qs": 0},
            {"id": "ps_kt_004", "player_id": "p_kt_004", "team_id": "kt", "year": 2026, "era": 2.80, "wins": 2, "losses": 1, "saves": 0, "holds": 0, "innings": "16", "strikeouts": 17, "whip": 1.19, "war": 0.38, "games": 3, "fip": 3.50, "qs": 1},
            {"id": "ps_kia_001", "player_id": "p_kia_001", "team_id": "kia", "year": 2026, "era": 2.57, "wins": 1, "losses": 1, "saves": 0, "holds": 0, "innings": "14", "strikeouts": 10, "whip": 0.83, "war": 0.65, "games": 3, "fip": 2.90, "qs": 1},
            {"id": "ps_doo_004", "player_id": "p_doo_004", "team_id": "doosan", "year": 2026, "era": 3.50, "wins": 1, "losses": 1, "saves": 0, "holds": 0, "innings": "18", "strikeouts": 18, "whip": 1.28, "war": 0.30, "games": 3, "fip": 4.20, "qs": 1},
            {"id": "ps_nc_003", "player_id": "p_nc_003", "team_id": "nc", "year": 2026, "era": 3.00, "wins": 1, "losses": 2, "saves": 0, "holds": 0, "innings": "15", "strikeouts": 12, "whip": 0.94, "war": 0.40, "games": 3, "fip": 3.20, "qs": 1},
            {"id": "ps_nc_004", "player_id": "p_nc_004", "team_id": "nc", "year": 2026, "era": 1.80, "wins": 1, "losses": 0, "saves": 0, "holds": 4, "innings": "10", "strikeouts": 9, "whip": 0.89, "war": 0.35, "games": 8, "fip": 2.30, "qs": 0},
            {"id": "ps_sam_005", "player_id": "p_sam_005", "team_id": "samsung", "year": 2026, "era": 2.25, "wins": 0, "losses": 0, "saves": 0, "holds": 0, "innings": "12", "strikeouts": 18, "whip": 1.08, "war": 0.30, "games": 8, "fip": 2.80, "qs": 0},
            {"id": "ps_lg_008", "player_id": "p_lg_008", "team_id": "lg", "year": 2026, "era": 2.80, "wins": 2, "losses": 1, "saves": 0, "holds": 0, "innings": "16", "strikeouts": 16, "whip": 1.06, "war": 0.50, "games": 3, "fip": 3.30, "qs": 1},
            {"id": "ps_ssg_004", "player_id": "p_ssg_004", "team_id": "ssg", "year": 2026, "era": 2.70, "wins": 0, "losses": 0, "saves": 2, "holds": 0, "innings": "6 2/3", "strikeouts": 7, "whip": 1.05, "war": 0.20, "games": 6, "fip": 2.60, "qs": 0},
            {"id": "ps_han_004", "player_id": "p_han_004", "team_id": "hanwha", "year": 2026, "era": 3.86, "wins": 0, "losses": 1, "saves": 0, "holds": 3, "innings": "7", "strikeouts": 6, "whip": 0.98, "war": 0.15, "games": 7, "fip": 3.40, "qs": 0},
            {"id": "ps_han_005", "player_id": "p_han_005", "team_id": "hanwha", "year": 2026, "era": 4.50, "wins": 0, "losses": 0, "saves": 0, "holds": 3, "innings": "8", "strikeouts": 7, "whip": 1.02, "war": 0.10, "games": 7, "fip": 3.70, "qs": 0},
            {"id": "ps_lg_006", "player_id": "p_lg_006", "team_id": "lg", "year": 2026, "era": 0.59, "wins": 1, "losses": 0, "saves": 0, "holds": 0, "innings": "15 1/3", "strikeouts": 11, "whip": 0.98, "war": 0.77, "games": 3, "fip": 3.49, "qs": 1},
            {"id": "ps_kiw_003", "player_id": "p_kiw_003", "team_id": "kiwoom", "year": 2026, "era": 3.00, "wins": 0, "losses": 1, "saves": 0, "holds": 0, "innings": "9", "strikeouts": 8, "whip": 1.22, "war": 0.15, "games": 7, "fip": 3.50, "qs": 0},
        ]
        for s in stats:
            s.setdefault("hit_batters", 0)
            self.pitcher_db.upsert(s, keys="id")

    def seed_2026_hitter_stats(self):
        """2026 시즌 타자 성적 (이미지4 참고)"""
        stats = [
            {"id": "hs_ssg_001", "player_id": "p_ssg_001", "team_id": "ssg", "year": 2026, "avg": 0.490, "obp": 0.540, "slg": 0.825, "ops": 1.365, "home_runs": 1, "rbis": 14, "hits": 25, "stolen_bases": 3, "war": 1.67, "wrc_plus": 262.5, "games": 14, "at_bats": 51, "doubles": 9, "triples": 1},
            {"id": "hs_doo_002", "player_id": "p_doo_002", "team_id": "doosan", "year": 2026, "avg": 0.413, "obp": 0.500, "slg": 0.535, "ops": 1.035, "home_runs": 1, "rbis": 9, "hits": 19, "stolen_bases": 0, "war": 0.52, "wrc_plus": 175.6, "games": 12, "at_bats": 46, "doubles": 2, "triples": 2},
            {"id": "hs_sam_002", "player_id": "p_sam_002", "team_id": "samsung", "year": 2026, "avg": 0.408, "obp": 0.462, "slg": 0.749, "ops": 1.211, "home_runs": 2, "rbis": 12, "hits": 20, "stolen_bases": 5, "war": 1.19, "wrc_plus": 196.4, "games": 14, "at_bats": 49, "doubles": 6, "triples": 1},
            {"id": "hs_han_001", "player_id": "p_han_001", "team_id": "hanwha", "year": 2026, "avg": 0.400, "obp": 0.420, "slg": 0.776, "ops": 1.196, "home_runs": 0, "rbis": 7, "hits": 16, "stolen_bases": 1, "war": 1.23, "wrc_plus": 218.6, "games": 12, "at_bats": 40, "doubles": 5, "triples": 0},
            {"id": "hs_lot_001", "player_id": "p_lot_001", "team_id": "lotte", "year": 2026, "avg": 0.400, "obp": 0.468, "slg": 0.760, "ops": 1.228, "home_runs": 0, "rbis": 8, "hits": 18, "stolen_bases": 2, "war": 0.95, "wrc_plus": 219.7, "games": 13, "at_bats": 45, "doubles": 4, "triples": 1},
            {"id": "hs_ssg_003", "player_id": "p_ssg_003", "team_id": "ssg", "year": 2026, "avg": 0.389, "obp": 0.440, "slg": 0.580, "ops": 1.020, "home_runs": 2, "rbis": 10, "hits": 21, "stolen_bases": 1, "war": 0.75, "wrc_plus": 168.0, "games": 14, "at_bats": 54, "doubles": 3, "triples": 0},
            {"id": "hs_lg_003", "player_id": "p_lg_003", "team_id": "lg", "year": 2026, "avg": 0.370, "obp": 0.440, "slg": 0.731, "ops": 1.171, "home_runs": 5, "rbis": 12, "hits": 20, "stolen_bases": 0, "war": 1.23, "wrc_plus": 210.0, "games": 14, "at_bats": 54, "doubles": 3, "triples": 0},
            {"id": "hs_lg_002", "player_id": "p_lg_002", "team_id": "lg", "year": 2026, "avg": 0.340, "obp": 0.400, "slg": 0.520, "ops": 0.920, "home_runs": 2, "rbis": 12, "hits": 17, "stolen_bases": 0, "war": 0.65, "wrc_plus": 145.0, "games": 14, "at_bats": 50, "doubles": 4, "triples": 0},
            {"id": "hs_han_002", "player_id": "p_han_002", "team_id": "hanwha", "year": 2026, "avg": 0.350, "obp": 0.410, "slg": 0.650, "ops": 1.060, "home_runs": 2, "rbis": 18, "hits": 14, "stolen_bases": 0, "war": 1.26, "wrc_plus": 180.0, "games": 12, "at_bats": 40, "doubles": 3, "triples": 0},
            {"id": "hs_nc_001", "player_id": "p_nc_001", "team_id": "nc", "year": 2026, "avg": 0.330, "obp": 0.400, "slg": 0.510, "ops": 0.910, "home_runs": 1, "rbis": 8, "hits": 16, "stolen_bases": 7, "war": 0.80, "wrc_plus": 155.0, "games": 14, "at_bats": 48, "doubles": 3, "triples": 0},
            {"id": "hs_nc_002", "player_id": "p_nc_002", "team_id": "nc", "year": 2026, "avg": 0.310, "obp": 0.380, "slg": 0.480, "ops": 0.860, "home_runs": 1, "rbis": 6, "hits": 15, "stolen_bases": 5, "war": 0.60, "wrc_plus": 140.0, "games": 14, "at_bats": 48, "doubles": 2, "triples": 1},
            {"id": "hs_lg_007", "player_id": "p_lg_007", "team_id": "lg", "year": 2026, "avg": 0.320, "obp": 0.395, "slg": 0.520, "ops": 0.915, "home_runs": 1, "rbis": 7, "hits": 16, "stolen_bases": 4, "war": 0.70, "wrc_plus": 150.0, "games": 14, "at_bats": 50, "doubles": 3, "triples": 1},
            {"id": "hs_ssg_002", "player_id": "p_ssg_002", "team_id": "ssg", "year": 2026, "avg": 0.350, "obp": 0.400, "slg": 0.620, "ops": 1.020, "home_runs": 4, "rbis": 11, "hits": 18, "stolen_bases": 0, "war": 0.85, "wrc_plus": 170.0, "games": 14, "at_bats": 51, "doubles": 2, "triples": 0},
            {"id": "hs_lot_002", "player_id": "p_lot_002", "team_id": "lotte", "year": 2026, "avg": 0.310, "obp": 0.370, "slg": 0.550, "ops": 0.920, "home_runs": 2, "rbis": 10, "hits": 15, "stolen_bases": 0, "war": 1.03, "wrc_plus": 196.4, "games": 14, "at_bats": 48, "doubles": 4, "triples": 0},
            {"id": "hs_sam_004", "player_id": "p_sam_004", "team_id": "samsung", "year": 2026, "avg": 0.360, "obp": 0.420, "slg": 0.600, "ops": 1.020, "home_runs": 4, "rbis": 13, "hits": 18, "stolen_bases": 0, "war": 0.90, "wrc_plus": 175.0, "games": 14, "at_bats": 50, "doubles": 3, "triples": 0},
        ]
        for s in stats:
            self.hitter_db.upsert(s, keys="id")

Model = DataCollector
