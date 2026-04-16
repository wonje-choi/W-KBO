import { OnInit, OnDestroy } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';
import { Router, NavigationEnd } from '@angular/router';
import { Subscription } from 'rxjs';

export class Component implements OnInit, OnDestroy {
    constructor(public service: Service, private router: Router) { }

    private routerSub: Subscription;
    public tab: string = '';
    public loading: boolean = true;

    public posts: any[] = [];
    public totalPosts: number = 0;
    public page: number = 1;
    public dump: number = 20;
    public search: string = '';

    public teamTabs: any[] = [
        { id: '', label: '종합' },
        { id: 'kia', label: 'KIA' },
        { id: 'samsung', label: '삼성' },
        { id: 'lg', label: 'LG' },
        { id: 'doosan', label: '두산' },
        { id: 'kt', label: 'KT' },
        { id: 'ssg', label: 'SSG' },
        { id: 'nc', label: 'NC' },
        { id: 'lotte', label: '롯데' },
        { id: 'hanwha', label: '한화' },
        { id: 'kiwoom', label: '키움' }
    ];

    public async ngOnInit() {
        await this.service.init();
        this.tab = WizRoute.segment?.tab || '';
        await this.loadPosts();

        this.routerSub = this.router.events.subscribe(async (event) => {
            if (event instanceof NavigationEnd) {
                const newTab = WizRoute.segment?.tab || '';
                if (newTab !== this.tab) {
                    this.tab = newTab;
                    this.page = 1;
                    this.search = '';
                    await this.loadPosts();
                    await this.service.render();
                }
            }
        });
        await this.service.render();
    }

    ngOnDestroy() {
        if (this.routerSub) this.routerSub.unsubscribe();
    }

    public async switchTab(teamId: string) {
        if (teamId === '') {
            this.service.href('/kbo/community');
        } else {
            this.service.href(`/kbo/community/${teamId}`);
        }
    }

    public async loadPosts() {
        this.loading = true;
        await this.service.render();
        try {
            const res = await wiz.call('list', { team_id: this.tab, page: this.page, dump: this.dump, search: this.search });
            if (res.code === 200) {
                this.posts = res.data?.rows || [];
                this.totalPosts = res.data?.count || 0;
            }
        } catch (e) { console.error(e); }
        this.loading = false;
        await this.service.render();
    }

    public async onSearch() {
        this.page = 1;
        await this.loadPosts();
    }

    public async onPageChange(page: number) {
        this.page = page;
        await this.loadPosts();
    }

    public get totalPages(): number {
        return Math.ceil(this.totalPosts / this.dump) || 1;
    }

    public get pageList(): number[] {
        const pages: number[] = [];
        const start = Math.max(1, this.page - 2);
        const end = Math.min(this.totalPages, this.page + 2);
        for (let i = start; i <= end; i++) pages.push(i);
        return pages;
    }

    public tabClass(teamId: string): string {
        const active = this.tab === teamId;
        if (active) return 'px-3 py-2 text-[12px] font-medium rounded-lg bg-red-600 text-white whitespace-nowrap';
        return 'px-3 py-2 text-[12px] font-medium rounded-lg text-zinc-400 hover:text-white hover:bg-zinc-800 transition-colors whitespace-nowrap';
    }

    public formatDate(d: string): string {
        if (!d) return '';
        return d.substring(0, 10);
    }

    public goWrite() {
        const teamParam = this.tab || 'all';
        this.service.href(`/kbo/community/post/new?team=${teamParam}`);
    }

    public goDetail(postId: string) {
        this.service.href(`/kbo/community/post/${postId}`);
    }
}
