import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    constructor(public service: Service) { }

    public selectedDate: string = '';
    public dateTabs: any[] = [];
    public games: any[] = [];
    public teams: any = {};
    public predictions: any = {};
    public userPredictions: any = {};
    public gamePredictionCounts: any = {};
    public odds: any = {};
    public ranking: any[] = [];
    public loading: boolean = true;
    public userBalance: number = 0;
    public betAmounts: any = {};
    public betOptions: number[] = [10, 20, 50, 100];

    public async ngOnInit() {
        await this.service.init();
        this.buildDateTabs();
        this.selectedDate = this.dateTabs[0]?.date || '';
        await this.loadTeams();
        await this.loadData();
        await this.service.render();
    }

    private buildDateTabs() {
        const today = new Date();
        this.dateTabs = [];
        const dayNames = ['일', '월', '화', '수', '목', '금', '토'];
        for (let i = 0; i < 7; i++) {
            const d = new Date(today);
            d.setDate(d.getDate() + i);
            const y = d.getFullYear();
            const m = String(d.getMonth() + 1).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            const dateStr = `${y}-${m}-${day}`;
            const label = i === 0 ? '오늘' : i === 1 ? '내일' : `${m}/${day}(${dayNames[d.getDay()]})`;
            this.dateTabs.push({ date: dateStr, label });
        }
    }

    private async loadTeams() {
        try {
            const res = await wiz.call('teams');
            if (res.code === 200) {
                for (const t of (res.data || [])) {
                    this.teams[t.id] = t;
                }
            }
        } catch (e) { }
    }

    public async selectDate(date: string) {
        this.selectedDate = date;
        await this.loadData();
        await this.service.render();
    }

    private async loadData() {
        this.loading = true;
        await this.service.render();
        try {
            const [gamesRes, rankRes] = await Promise.all([
                wiz.call('games', { date: this.selectedDate }),
                wiz.call('ranking')
            ]);
            if (gamesRes.code === 200) {
                this.games = gamesRes.data?.games || [];
                this.predictions = gamesRes.data?.predictions || {};
                this.userPredictions = gamesRes.data?.user_predictions || {};
                this.gamePredictionCounts = gamesRes.data?.counts || {};
                this.odds = gamesRes.data?.odds || {};
                this.userBalance = gamesRes.data?.balance || 0;
            }
            if (rankRes.code === 200) this.ranking = rankRes.data || [];
        } catch (e) { console.error(e); }
        this.loading = false;
        await this.service.render();
    }

    public getTeam(teamId: string) {
        return this.teams[teamId] || { name: teamId, short_name: teamId, color: '#666' };
    }

    public getPred(gameId: string) {
        return this.predictions[gameId] || { home_pct: 50, away_pct: 50 };
    }

    public getUserPred(gameId: string): any {
        return this.userPredictions[gameId] || null;
    }

    public getCount(gameId: string) {
        return this.gamePredictionCounts[gameId] || { home: 0, away: 0 };
    }

    public getOdds(gameId: string) {
        return this.odds[gameId] || { home: 2.0, away: 2.0 };
    }

    public canPredict(game: any): boolean {
        return game.status === 'scheduled' && !!this.service.auth.session?.id && !this.getUserPred(game.id);
    }

    public getBetAmount(gameId: string): number {
        return this.betAmounts[gameId] || 0;
    }

    public async selectBet(gameId: string, amount: number) {
        if (this.betAmounts[gameId] === amount) {
            this.betAmounts[gameId] = 0;
        } else {
            this.betAmounts[gameId] = amount;
        }
        await this.service.render();
    }

    public async predict(gameId: string, winnerId: string) {
        if (!this.service.auth.session?.id) {
            this.service.event.call('kbo:auth:open');
            return;
        }
        const betAmount = this.getBetAmount(gameId);
        if (betAmount > this.userBalance) {
            await this.service.alert.show({ title: '포인트 부족', message: `보유 포인트(${this.userBalance}P)가 부족합니다.` });
            return;
        }
        try {
            const res = await wiz.call('predict', { game_id: gameId, winner_id: winnerId, bet_amount: betAmount });
            if (res.code === 200) {
                this.userPredictions[gameId] = { winner_id: winnerId, bet_amount: betAmount };
                this.userBalance = res.data?.balance ?? this.userBalance;
                const cnt = this.getCount(gameId);
                if (winnerId === this.games.find((g: any) => g.id === gameId)?.home_team_id) {
                    cnt.home = (cnt.home || 0) + 1;
                } else {
                    cnt.away = (cnt.away || 0) + 1;
                }
                this.gamePredictionCounts[gameId] = cnt;
                delete this.betAmounts[gameId];
                await this.service.render();
            } else {
                await this.service.alert.show({ title: '알림', message: res.data?.message || '예측 실패' });
            }
        } catch (e) { }
    }

    public dateTabClass(date: string): string {
        if (date === this.selectedDate) return 'px-4 py-2 text-[12px] font-medium rounded-lg bg-red-600 text-white whitespace-nowrap';
        return 'px-4 py-2 text-[12px] font-medium rounded-lg text-zinc-400 hover:text-white hover:bg-zinc-800 transition-colors whitespace-nowrap';
    }
}
