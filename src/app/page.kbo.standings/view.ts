import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    constructor(public service: Service) { }

    public selectedYear: number = 2026;
    public years: number[] = [];
    public standings: any[] = [];
    public predictions: any[] = [];
    public teams: any = {};
    public loading: boolean = true;

    public async ngOnInit() {
        await this.service.init();
        for (let y = 2026; y >= 2016; y--) this.years.push(y);
        await this.loadTeams();
        await this.loadData();
        await this.service.render();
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

    public async onYearChange() {
        await this.loadData();
        await this.service.render();
    }

    private async loadData() {
        this.loading = true;
        await this.service.render();
        try {
            const [standingsRes, predRes] = await Promise.all([
                wiz.call('standings', { year: this.selectedYear }),
                wiz.call('predictions')
            ]);
            if (standingsRes.code === 200) this.standings = standingsRes.data || [];
            if (predRes.code === 200) this.predictions = predRes.data || [];
        } catch (e) {
            console.error(e);
        }
        this.loading = false;
        await this.service.render();
    }

    public getTeam(teamId: string) {
        return this.teams[teamId] || { name: teamId, short_name: teamId, color: '#666' };
    }

    public getMaxProb(): number {
        if (!this.predictions.length) return 1;
        return Math.max(...this.predictions.map((p: any) => p.probability || 0));
    }

    public getBarWidth(prob: number): string {
        const max = this.getMaxProb();
        if (max <= 0) return '0%';
        return Math.round((prob / max) * 100) + '%';
    }

    public getMedalClass(rank: number): string {
        if (rank === 1) return 'bg-yellow-500 text-black';
        if (rank === 2) return 'bg-zinc-400 text-black';
        if (rank === 3) return 'bg-amber-700 text-white';
        return '';
    }
}
