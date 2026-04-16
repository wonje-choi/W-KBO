import { OnInit } from '@angular/core';
import { Service } from '@wiz/libs/portal/season/service';

export class Component implements OnInit {
    constructor(public service: Service) { }

    public postId: string = '';
    public mode: string = 'view'; // view, edit, write
    public loading: boolean = true;

    public post: any = {};
    public comments: any[] = [];
    public newComment: string = '';

    // Write/Edit form
    public form: any = { title: '', content: '', team_id: '' };

    public teamOptions: any[] = [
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
        this.postId = WizRoute.segment?.id || '';
        this.mode = WizRoute.segment?.mode || 'view';

        if (this.postId === 'new') {
            this.mode = 'write';
            const params = new URLSearchParams(location.search);
            const team = params.get('team') || '';
            this.form.team_id = team === 'all' ? '' : team;
            this.loading = false;
        } else if (this.mode === 'edit') {
            await this.loadPost();
            this.form.title = this.post.title || '';
            this.form.content = this.post.content || '';
            this.form.team_id = this.post.team_id || '';
        } else {
            await this.loadPost();
            await this.loadComments();
        }
        await this.service.render();
    }

    private async loadPost() {
        this.loading = true;
        try {
            const res = await wiz.call('detail', { post_id: this.postId });
            if (res.code === 200 && res.data) {
                this.post = res.data;
            } else {
                this.post = {};
            }
        } catch (e) { console.error(e); }
        this.loading = false;
    }

    private async loadComments() {
        try {
            const res = await wiz.call('comments', { post_id: this.postId });
            if (res.code === 200) this.comments = res.data || [];
        } catch (e) { }
    }

    public async submitPost() {
        if (!this.form.title.trim()) {
            await this.service.alert.show({ title: '알림', message: '제목을 입력해주세요.' });
            return;
        }
        if (!this.form.content.trim()) {
            await this.service.alert.show({ title: '알림', message: '내용을 입력해주세요.' });
            return;
        }

        try {
            if (this.mode === 'write') {
                const res = await wiz.call('create', this.form);
                if (res.code === 200) {
                    this.service.href('/kbo/community');
                } else {
                    await this.service.alert.show({ title: '오류', message: res.data?.message || '작성 실패' });
                }
            } else if (this.mode === 'edit') {
                const res = await wiz.call('update', { post_id: this.postId, ...this.form });
                if (res.code === 200) {
                    this.service.href(`/kbo/community/post/${this.postId}`);
                } else {
                    await this.service.alert.show({ title: '오류', message: res.data?.message || '수정 실패' });
                }
            }
        } catch (e) {
            await this.service.alert.show({ title: '오류', message: '요청 중 오류가 발생했습니다.' });
        }
    }

    public async deletePost() {
        const confirmed = await this.service.alert.show({
            title: '삭제 확인', message: '정말 삭제하시겠습니까?',
            action: '삭제', actionBtn: 'btn-red'
        });
        if (!confirmed) return;
        try {
            const res = await wiz.call('delete', { post_id: this.postId });
            if (res.code === 200) {
                this.service.href('/kbo/community');
            }
        } catch (e) { }
    }

    public async likePost() {
        try {
            await wiz.call('like', { post_id: this.postId });
            this.post.likes = (this.post.likes || 0) + 1;
            await this.service.render();
        } catch (e) { }
    }

    public async addComment() {
        if (!this.newComment.trim()) return;
        try {
            const res = await wiz.call('add_comment', { post_id: this.postId, content: this.newComment });
            if (res.code === 200) {
                this.newComment = '';
                await this.loadComments();
                await this.service.render();
            }
        } catch (e) { }
    }

    public async deleteComment(commentId: string) {
        try {
            const res = await wiz.call('delete_comment', { comment_id: commentId });
            if (res.code === 200) {
                await this.loadComments();
                await this.service.render();
            }
        } catch (e) { }
    }

    public isAuthor(authorId: string): boolean {
        return this.service.auth.session?.id === authorId;
    }

    public isAdmin(): boolean {
        return this.service.auth.session?.role === 'admin';
    }

    public formatDate(d: string): string {
        if (!d) return '';
        return d.substring(0, 16).replace('T', ' ');
    }

    public goBack() {
        const tid = this.post.team_id || '';
        if (tid) {
            this.service.href(`/kbo/community/${tid}`);
        } else {
            this.service.href('/kbo/community');
        }
    }
}
