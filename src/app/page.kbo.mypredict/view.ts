import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    public predictions: any[] = [];
    public teams: any = {};
    public stats: any = { total: 0, correct: 0, wrong: 0, pending: 0, rate: 0 };
    public teamStats: any[] = [];
    public loading: boolean = true;

    constructor(public service: Service) { }

    public async ngOnInit() {
        await this.service.init();
        await this.loadData();
        await this.service.render();
    }

    private async loadData() {
        this.loading = true;
        await this.service.render();
        try {
            const [predsRes, teamsRes] = await Promise.all([
                wiz.call('my_predictions'),
                wiz.call('teams')
            ]);
            if (teamsRes.code === 200) {
                for (const t of teamsRes.data || []) {
                    this.teams[t.id] = t;
                }
            }
            if (predsRes.code === 200) {
                this.predictions = predsRes.data?.predictions || [];
                this.stats = predsRes.data?.stats || this.stats;
                this.teamStats = predsRes.data?.team_stats || [];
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

    public getResultBadge(result: string) {
        if (result === 'correct') return { text: '적중', class: 'bg-green-500/20 text-green-400' };
        if (result === 'wrong') return { text: '실패', class: 'bg-red-500/20 text-red-400' };
        return { text: '대기', class: 'bg-yellow-500/20 text-yellow-400' };
    }
}
