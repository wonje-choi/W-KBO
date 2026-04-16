import { OnInit, OnDestroy } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit, OnDestroy {
    constructor(public service: Service) { }

    public selectedDate: string = '';
    public games: any[] = [];
    public standings: any[] = [];
    public teams: any = {};
    public loading: boolean = true;
    private pollTimer: any = null;

    public async ngOnInit() {
        await this.service.init();
        const today = new Date();
        this.selectedDate = this.formatDate(today);
        await this.loadData();
        await this.service.render();
        this.startPolling();
    }

    ngOnDestroy() {
        this.stopPolling();
    }

    private startPolling() {
        this.stopPolling();
        this.pollTimer = setInterval(async () => {
            const hasLive = this.games.some(g => g.status === 'playing');
            if (hasLive) {
                await this.loadGames(true);
                await this.service.render();
            }
        }, 30000);
    }

    private stopPolling() {
        if (this.pollTimer) {
            clearInterval(this.pollTimer);
            this.pollTimer = null;
        }
    }

    private formatDate(d: Date): string {
        const y = d.getFullYear();
        const m = String(d.getMonth() + 1).padStart(2, '0');
        const day = String(d.getDate()).padStart(2, '0');
        return `${y}-${m}-${day}`;
    }

    public getDisplayDate(): string {
        const d = new Date(this.selectedDate + 'T00:00:00');
        const days = ['일', '월', '화', '수', '목', '금', '토'];
        const m = d.getMonth() + 1;
        const day = d.getDate();
        const dow = days[d.getDay()];
        return `${m}월 ${day}일 (${dow})`;
    }

    public async changeDate(offset: number) {
        const d = new Date(this.selectedDate + 'T00:00:00');
        d.setDate(d.getDate() + offset);
        this.selectedDate = this.formatDate(d);
        await this.loadGames();
        await this.service.render();
    }

    private async loadData() {
        this.loading = true;
        await this.service.render();
        try {
            const [gamesRes, standingsRes, teamsRes] = await Promise.all([
                wiz.call('games_by_date', { date: this.selectedDate }),
                wiz.call('standings'),
                wiz.call('teams')
            ]);
            if (gamesRes.code === 200) this.games = gamesRes.data || [];
            if (standingsRes.code === 200) this.standings = standingsRes.data || [];
            if (teamsRes.code === 200) {
                const list = teamsRes.data || [];
                for (const t of list) {
                    this.teams[t.id] = t;
                }
            }
        } catch (e) {
            console.error(e);
        }
        this.loading = false;
        await this.service.render();
    }

    private async loadGames(silent: boolean = false) {
        if (!silent) {
            this.loading = true;
            await this.service.render();
        }
        try {
            const res = await wiz.call('games_by_date', { date: this.selectedDate });
            if (res.code === 200) this.games = res.data || [];
        } catch (e) {
            console.error(e);
        }
        if (!silent) {
            this.loading = false;
            await this.service.render();
        }
    }

    public getTeam(teamId: string) {
        return this.teams[teamId] || { name: teamId, short_name: teamId, color: '#666' };
    }

    public getStatusText(status: string) {
        const map: any = { 'scheduled': '예정', 'playing': '진행중', 'finished': '종료', 'cancelled': '취소' };
        return map[status] || status;
    }

    public getStatusClass(status: string) {
        if (status === 'playing') return 'text-green-400 animate-pulse';
        if (status === 'finished') return 'text-zinc-500';
        if (status === 'cancelled') return 'text-red-500';
        return 'text-yellow-400';
    }

    public getMedalClass(rank: number): string {
        if (rank === 1) return 'bg-yellow-500 text-black';
        if (rank === 2) return 'bg-zinc-400 text-black';
        if (rank === 3) return 'bg-amber-700 text-white';
        return '';
    }
}
