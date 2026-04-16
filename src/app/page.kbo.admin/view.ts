import { OnInit, OnDestroy } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';
import { Router, NavigationEnd } from '@angular/router';
import { Subscription } from 'rxjs';

export class Component implements OnInit, OnDestroy {
    constructor(public service: Service, private router: Router) { }

    private routerSub: Subscription;
    public tab: string = 'dashboard';
    public loading: boolean = true;

    // Dashboard stats
    public stats: any = {};

    // Community management
    public posts: any[] = [];
    public postPage: number = 1;
    public postTotal: number = 0;

    // Data management
    public games: any[] = [];
    public seedStatus: string = '';

    // Sync status
    public syncStatus: any = { standings: '', hitters: '', pitchers: '', games: '', all: '' };
    public syncing: any = { standings: false, hitters: false, pitchers: false, games: false, all: false };

    // Point management
    public pointUsers: any[] = [];
    public pointPage: number = 1;
    public pointTotal: number = 0;
    public pointSearch: string = '';
    public adjustUserId: string = '';
    public adjustAmount: number = 0;
    public adjustReason: string = '';
    public pointHistory: any[] = [];
    public pointHistoryUser: string = '';
    public showHistory: boolean = false;

    public tabs: any[] = [
        { id: 'dashboard', label: '대시보드' },
        { id: 'community', label: '커뮤니티 관리' },
        { id: 'data', label: '데이터 관리' },
        { id: 'point', label: '포인트 관리' }
    ];

    public async ngOnInit() {
        await this.service.init();
        this.tab = WizRoute.segment?.tab || 'dashboard';
        if (!this.tab) {
            this.service.href('/kbo/admin/dashboard');
            return;
        }
        await this.loadTab();

        this.routerSub = this.router.events.subscribe(async (event) => {
            if (event instanceof NavigationEnd) {
                const newTab = WizRoute.segment?.tab || 'dashboard';
                if (newTab !== this.tab) {
                    this.tab = newTab;
                    await this.loadTab();
                    await this.service.render();
                }
            }
        });
        await this.service.render();
    }

    ngOnDestroy() {
        if (this.routerSub) this.routerSub.unsubscribe();
    }

    private async loadTab() {
        this.loading = true;
        await this.service.render();
        if (this.tab === 'dashboard') await this.loadDashboard();
        else if (this.tab === 'community') await this.loadCommunity();
        else if (this.tab === 'data') await this.loadData();
        else if (this.tab === 'point') await this.loadPoints();
        this.loading = false;
        await this.service.render();
    }

    private async loadDashboard() {
        try {
            const res = await wiz.call('dashboard');
            if (res.code === 200) this.stats = res.data || {};
        } catch (e) { }
    }

    private async loadCommunity() {
        try {
            const res = await wiz.call('admin_posts', { page: this.postPage });
            if (res.code === 200) {
                this.posts = res.data?.rows || [];
                this.postTotal = res.data?.count || 0;
            }
        } catch (e) { }
    }

    private async loadData() {
        try {
            const res = await wiz.call('recent_games');
            if (res.code === 200) this.games = res.data || [];
        } catch (e) { }
    }

    private async loadPoints() {
        try {
            const res = await wiz.call('point_users', { page: this.pointPage, keyword: this.pointSearch });
            if (res.code === 200) {
                this.pointUsers = res.data?.rows || [];
                this.pointTotal = res.data?.count || 0;
            }
        } catch (e) { }
    }

    public async searchPoints() {
        this.pointPage = 1;
        await this.loadPoints();
        await this.service.render();
    }

    public async adjustPoints() {
        if (!this.adjustUserId) {
            await this.service.alert.show({ title: '오류', message: '사용자 ID를 입력해주세요.' });
            return;
        }
        if (!this.adjustAmount || this.adjustAmount === 0) {
            await this.service.alert.show({ title: '오류', message: '금액을 입력해주세요.' });
            return;
        }
        const action = this.adjustAmount > 0 ? '지급' : '차감';
        const ok = await this.service.alert.show({
            title: '포인트 ' + action + ' 확인',
            message: `${this.adjustUserId}에게 ${Math.abs(this.adjustAmount)}P를 ${action}하시겠습니까?`,
            action: action,
            actionBtn: this.adjustAmount > 0 ? 'btn-blue' : 'btn-red'
        });
        if (!ok) return;
        try {
            const res = await wiz.call('point_adjust', {
                user_id: this.adjustUserId,
                amount: this.adjustAmount,
                reason: this.adjustReason || '관리자 조정'
            });
            if (res.code === 200) {
                await this.service.alert.show({ title: '완료', message: `포인트가 ${action}되었습니다. 잔액: ${res.data.balance}P` });
                this.adjustUserId = '';
                this.adjustAmount = 0;
                this.adjustReason = '';
                await this.loadPoints();
            } else {
                await this.service.alert.show({ title: '오류', message: res.data?.message || '처리 실패' });
            }
        } catch (e) { }
        await this.service.render();
    }

    public async viewHistory(userId: string) {
        this.pointHistoryUser = userId;
        this.showHistory = true;
        try {
            const res = await wiz.call('point_history', { user_id: userId, page: 1 });
            if (res.code === 200) {
                this.pointHistory = res.data?.rows || [];
            }
        } catch (e) { }
        await this.service.render();
    }

    public async closeHistory() {
        this.showHistory = false;
        this.pointHistory = [];
        this.pointHistoryUser = '';
        await this.service.render();
    }

    public async quickAdjust(userId: string) {
        this.adjustUserId = userId;
        await this.service.render();
        const el = document.getElementById('adjust-section');
        if (el) el.scrollIntoView({ behavior: 'smooth' });
    }

    public async deletePost(postId: string) {
        const ok = await this.service.alert.show({ title: '삭제 확인', message: '이 게시글을 삭제하시겠습니까?', action: '삭제', actionBtn: 'btn-red' });
        if (!ok) return;
        try {
            await wiz.call('delete_post', { post_id: postId });
            await this.loadCommunity();
            await this.service.render();
        } catch (e) { }
    }

    public async updateGameScore(game: any) {
        try {
            await wiz.call('update_game', {
                game_id: game.id,
                home_score: game.home_score,
                away_score: game.away_score,
                status: game.status,
                inning: game.inning || ''
            });
            await this.service.alert.show({ title: '완료', message: '경기 결과가 업데이트되었습니다.' });
        } catch (e) { }
    }

    public async runSeed() {
        this.seedStatus = '시드 실행 중...';
        await this.service.render();
        try {
            const res = await wiz.call('run_seed');
            if (res.code === 200) {
                this.seedStatus = '시드 완료!';
            } else {
                this.seedStatus = '시드 실패: ' + (res.data?.message || '');
            }
        } catch (e) {
            this.seedStatus = '시드 오류 발생';
        }
        await this.service.render();
    }

    // ── 데이터 동기화 ──

    public async syncData(type: string) {
        this.syncing[type] = true;
        this.syncStatus[type] = '동기화 중...';
        await this.service.render();

        try {
            let res: any;
            if (type === 'all') {
                res = await wiz.call('sync_all');
            } else if (type === 'standings') {
                res = await wiz.call('sync_standings');
            } else if (type === 'hitters') {
                res = await wiz.call('sync_hitters');
            } else if (type === 'pitchers') {
                res = await wiz.call('sync_pitchers');
            } else if (type === 'games') {
                res = await wiz.call('sync_games');
            }

            if (res.code === 200) {
                if (type === 'all') {
                    const d = res.data;
                    const msgs = [];
                    if (d.standings) msgs.push(`팀순위 ${d.standings.count || 0}건`);
                    if (d.hitters) msgs.push(`타자 ${d.hitters.count || 0}건`);
                    if (d.pitchers) msgs.push(`투수 ${d.pitchers.count || 0}건`);
                    if (d.games) msgs.push(`경기 ${d.games.count || 0}건`);
                    this.syncStatus[type] = `완료: ${msgs.join(', ')}`;
                } else {
                    this.syncStatus[type] = res.data?.message || `${res.data?.count || 0}건 갱신`;
                }
                localStorage.setItem(`kbo_sync_${type}`, new Date().toLocaleString('ko-KR'));
                // 데이터 탭이면 경기 목록도 새로고침
                if (type === 'games' || type === 'all') {
                    await this.loadData();
                }
            } else {
                this.syncStatus[type] = '실패: ' + (res.data?.message || '오류 발생');
            }
        } catch (e) {
            this.syncStatus[type] = '동기화 오류 발생';
        }

        this.syncing[type] = false;
        await this.service.render();
    }

    public getLastSync(type: string): string {
        return localStorage.getItem(`kbo_sync_${type}`) || '';
    }

    public tabClass(t: string): string {
        if (this.tab === t) return 'px-4 py-2 text-[13px] font-medium rounded-lg bg-red-600 text-white';
        return 'px-4 py-2 text-[13px] font-medium rounded-lg text-zinc-400 hover:text-white hover:bg-zinc-800 transition-colors';
    }

    public formatDate(d: string): string {
        if (!d) return '';
        return d.substring(0, 10);
    }

    public formatDateTime(d: string): string {
        if (!d) return '';
        return d.substring(0, 16).replace('T', ' ');
    }
}
