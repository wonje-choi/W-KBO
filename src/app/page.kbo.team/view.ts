import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    public teamId: string = '';
    public team: any = null;
    public season: any = null;
    public topPlayers: any[] = [];
    public recentGames: any[] = [];
    public historyRanks: any[] = [];
    public teams: any = {};
    public loading: boolean = true;

    constructor(public service: Service) { }

    public async ngOnInit() {
        await this.service.init();
        this.teamId = WizRoute.segment.id || '';
        if (!this.teamId) {
            this.service.href('/kbo');
            return;
        }
        await this.loadData();
        await this.service.render();
    }

    private async loadData() {
        this.loading = true;
        await this.service.render();
        try {
            const [teamRes, seasonRes, playersRes, gamesRes, historyRes, teamsRes] = await Promise.all([
                wiz.call('team_info', { team_id: this.teamId }),
                wiz.call('team_season', { team_id: this.teamId }),
                wiz.call('top_players', { team_id: this.teamId }),
                wiz.call('recent_games', { team_id: this.teamId }),
                wiz.call('history', { team_id: this.teamId }),
                wiz.call('teams')
            ]);
            if (teamRes.code === 200) this.team = teamRes.data;
            if (seasonRes.code === 200) this.season = seasonRes.data;
            if (playersRes.code === 200) this.topPlayers = playersRes.data || [];
            if (gamesRes.code === 200) this.recentGames = gamesRes.data || [];
            if (historyRes.code === 200) this.historyRanks = historyRes.data || [];
            if (teamsRes.code === 200) {
                for (const t of teamsRes.data || []) {
                    this.teams[t.id] = t;
                }
            }
        } catch (e) {
            console.error(e);
        }
        this.loading = false;
        await this.service.render();
    }

    public getTeam(teamId: string) {
        return this.teams[teamId] || { name: teamId, short_name: teamId, color: '#666' };
    }

    public getStatusText(status: string) {
        const map: any = { 'scheduled': '예정', 'playing': '진행중', 'finished': '종료', 'cancelled': '취소' };
        return map[status] || status;
    }

    public getStatusClass(status: string) {
        if (status === 'playing') return 'text-green-400';
        if (status === 'finished') return 'text-zinc-500';
        if (status === 'cancelled') return 'text-red-500';
        return 'text-yellow-400';
    }

    public getResultText(game: any): string {
        if (game.status !== 'finished') return '';
        const isHome = game.home_team_id === this.teamId;
        const myScore = isHome ? game.home_score : game.away_score;
        const oppScore = isHome ? game.away_score : game.home_score;
        if (myScore > oppScore) return '승';
        if (myScore < oppScore) return '패';
        return '무';
    }

    public getResultClass(game: any): string {
        const r = this.getResultText(game);
        if (r === '승') return 'text-green-400';
        if (r === '패') return 'text-red-400';
        return 'text-zinc-400';
    }

    public getRankBarWidth(rank: number): string {
        return ((11 - rank) / 10 * 100) + '%';
    }

    public getRankColor(rank: number): string {
        if (rank <= 3) return 'bg-green-500';
        if (rank <= 6) return 'bg-yellow-500';
        return 'bg-red-500';
    }
}
