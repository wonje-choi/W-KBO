import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    constructor(public service: Service) { }

    public tab: string = 'pitcher';
    public loading: boolean = true;
    public teams: any = {};

    // Pitcher data
    public pitcherLeaders: any = {};
    public pitcherLeaderKeys: string[] = [];
    public pitcherTable: any[] = [];
    public pitcherSort: string = 'era';
    public pitcherOrder: string = 'ASC';

    // Hitter data
    public hitterLeaders: any = {};
    public hitterLeaderKeys: string[] = [];
    public hitterTable: any[] = [];
    public hitterSort: string = 'avg';
    public hitterOrder: string = 'DESC';

    public async ngOnInit() {
        await this.service.init();
        await this.loadTeams();
        await this.loadPitcherData();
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

    public async switchTab(t: string) {
        if (this.tab === t) return;
        this.tab = t;
        this.loading = true;
        await this.service.render();
        if (t === 'pitcher') {
            await this.loadPitcherData();
        } else {
            await this.loadHitterData();
        }
        await this.service.render();
    }

    private async loadPitcherData() {
        this.loading = true;
        try {
            const [leadersRes, tableRes] = await Promise.all([
                wiz.call('pitcher_leaders'),
                wiz.call('top_pitchers', { sort_by: this.pitcherSort, order: this.pitcherOrder })
            ]);
            if (leadersRes.code === 200) {
                this.pitcherLeaders = leadersRes.data || {};
                this.pitcherLeaderKeys = Object.keys(this.pitcherLeaders);
            }
            if (tableRes.code === 200) this.pitcherTable = tableRes.data || [];
        } catch (e) { console.error(e); }
        this.loading = false;
    }

    private async loadHitterData() {
        this.loading = true;
        try {
            const [leadersRes, tableRes] = await Promise.all([
                wiz.call('hitter_leaders'),
                wiz.call('top_hitters', { sort_by: this.hitterSort, order: this.hitterOrder })
            ]);
            if (leadersRes.code === 200) {
                this.hitterLeaders = leadersRes.data || {};
                this.hitterLeaderKeys = Object.keys(this.hitterLeaders);
            }
            if (tableRes.code === 200) this.hitterTable = tableRes.data || [];
        } catch (e) { console.error(e); }
        this.loading = false;
    }

    public async sortPitcher(col: string) {
        if (this.pitcherSort === col) {
            this.pitcherOrder = this.pitcherOrder === 'ASC' ? 'DESC' : 'ASC';
        } else {
            this.pitcherSort = col;
            this.pitcherOrder = col === 'era' || col === 'whip' || col === 'fip' ? 'ASC' : 'DESC';
        }
        this.loading = true;
        await this.service.render();
        try {
            const res = await wiz.call('top_pitchers', { sort_by: this.pitcherSort, order: this.pitcherOrder });
            if (res.code === 200) this.pitcherTable = res.data || [];
        } catch (e) { }
        this.loading = false;
        await this.service.render();
    }

    public async sortHitter(col: string) {
        if (this.hitterSort === col) {
            this.hitterOrder = this.hitterOrder === 'ASC' ? 'DESC' : 'ASC';
        } else {
            this.hitterSort = col;
            this.hitterOrder = 'DESC';
        }
        this.loading = true;
        await this.service.render();
        try {
            const res = await wiz.call('top_hitters', { sort_by: this.hitterSort, order: this.hitterOrder });
            if (res.code === 200) this.hitterTable = res.data || [];
        } catch (e) { }
        this.loading = false;
        await this.service.render();
    }

    public getTeam(teamId: string) {
        return this.teams[teamId] || { short_name: teamId, color: '#666' };
    }

    public getSortIcon(col: string, currentSort: string, currentOrder: string): string {
        if (col !== currentSort) return '↕';
        return currentOrder === 'ASC' ? '↑' : '↓';
    }

    public tabClass(t: string): string {
        if (this.tab === t) return 'px-5 py-2 text-[13px] font-medium rounded-lg bg-red-600 text-white';
        return 'px-5 py-2 text-[13px] font-medium rounded-lg text-zinc-400 hover:text-white hover:bg-zinc-800 transition-colors';
    }
}
