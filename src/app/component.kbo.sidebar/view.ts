import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    constructor(public service: Service) { }

    public showAuth: boolean = false;

    public async ngOnInit() {
        await this.service.init();
    }

    public isActive(link: string) {
        if (link === '/kbo') return location.pathname === '/kbo';
        return location.pathname.indexOf(link) === 0;
    }

    public activeClass(link: string) {
        if (this.isActive(link)) {
            return "group flex gap-x-2 items-center rounded-lg px-3 py-2 text-[13px] font-medium bg-zinc-800 text-red-400";
        }
        return "group flex gap-x-2 items-center rounded-lg px-3 py-2 text-[13px] font-medium text-zinc-400 hover:bg-zinc-800 hover:text-white transition-colors";
    }

    public async openAuth() {
        await this.service.event.call('kbo:auth:open');
    }

    public async logout() {
        location.href = '/auth/logout';
    }
}
