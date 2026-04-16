import { OnInit, OnDestroy } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit, OnDestroy {
    constructor(public service: Service) { }

    public show: boolean = false;
    public tab: string = 'login'; // login, signup, admin

    public loginData: any = { email: '', password: '' };
    public signupData: any = { name: '', email: '', password: '', password_confirm: '' };
    public adminData: any = { password: '' };

    private openHandler: any;

    public async ngOnInit() {
        await this.service.init();
        this.openHandler = async () => {
            this.show = true;
            this.tab = 'login';
            await this.service.render();
        };
        this.service.event.bind('kbo:auth:open', this.openHandler);
    }

    ngOnDestroy() {
        if (this.openHandler) {
            this.service.event.unbind('kbo:auth:open', this.openHandler);
        }
    }

    public async close() {
        this.show = false;
        this.loginData = { email: '', password: '' };
        this.signupData = { name: '', email: '', password: '', password_confirm: '' };
        this.adminData = { password: '' };
        await this.service.render();
    }

    public async switchTab(tab: string) {
        this.tab = tab;
        await this.service.render();
    }

    public async alert(message: string) {
        await this.service.modal.show({
            title: '', message: message, cancel: false, actionBtn: 'error', action: '확인', status: 'error'
        });
    }

    public async login() {
        if (!this.loginData.email) { await this.alert('이메일을 입력해주세요.'); return; }
        if (!this.loginData.password) { await this.alert('비밀번호를 입력해주세요.'); return; }
        let { code, data } = await wiz.call('login', this.loginData);
        if (code === 200) {
            location.reload();
        } else {
            await this.alert(data?.message || '로그인에 실패했습니다.');
        }
    }

    public async signup() {
        if (!this.signupData.name) { await this.alert('이름을 입력해주세요.'); return; }
        if (!this.signupData.email) { await this.alert('이메일을 입력해주세요.'); return; }
        if (!this.signupData.password) { await this.alert('비밀번호를 입력해주세요.'); return; }
        if (this.signupData.password !== this.signupData.password_confirm) { await this.alert('비밀번호가 일치하지 않습니다.'); return; }
        let { code, data } = await wiz.call('signup', this.signupData);
        if (code === 200) {
            await this.service.modal.show({
                title: '', message: '회원가입이 완료되었습니다. 로그인해주세요.', cancel: false, actionBtn: 'success', action: '확인', status: 'success'
            });
            this.tab = 'login';
            this.loginData.email = this.signupData.email;
            await this.service.render();
        } else {
            await this.alert(data?.message || '회원가입에 실패했습니다.');
        }
    }

    public async adminLogin() {
        if (!this.adminData.password) { await this.alert('관리자 비밀번호를 입력해주세요.'); return; }
        let { code, data } = await wiz.call('admin_login', this.adminData);
        if (code === 200) {
            location.reload();
        } else {
            await this.alert(data?.message || '관리자 인증에 실패했습니다.');
        }
    }
}
