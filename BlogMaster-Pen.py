import tkinter as tk
from tkinter import ttk, messagebox


class BlogMasterPenApp:

    def __init__(self, root):
        self.root = root
        self.root.title("BlogMaster Pen")
        # 공백을 제거하여 geometry 규격 오류를 수정했습니다.
        self.root.geometry("1000x650")
        self.root.configure(bg="#030712")  # gray-950

        # 데이터 상태 관리
        self.posts = [
            {
                "id": 1,
                "title": "첫 번째 블로그 글",
                "content": "# 안녕하세요!\n여기에 블로그 내용을 작성해보세요.",
            }
        ]
        self.active_post_id = 1
        self.messages = [
            {
                "role": "ai",
                "text": "안녕하세요! 블로그마스터 펜입니다. 어떤 주제로 글을 써볼까요?",
            }
        ]

        # UI 스타일 설정
        self.setup_styles()

        # 메인 레이아웃 구성
        self.create_sidebar()
        self.create_main_content()

        # 초기 화면 렌더링
        self.render_posts_sidebar()
        self.switch_tab("chat")

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("default")

        # 색상 정의
        self.COLOR_BG = "#030712"
        self.COLOR_PANEL = "#111827"
        self.COLOR_BORDER = "#1f2937"
        self.COLOR_PRIMARY = "#4f46e5"
        self.COLOR_TEXT = "#f9fafb"
        self.COLOR_TEXT_MUTED = "#9ca3af"

    def create_sidebar(self):
        # 좌측 사이드바 프레임
        self.sidebar_frame = tk.Frame(
            self.root, bg=self.COLOR_PANEL, width=220, highlightthickness=1
        )
        self.sidebar_frame.config(highlightbackground=self.COLOR_BORDER)
        self.sidebar_frame.pack(side="left", fill="y")
        self.sidebar_frame.pack_propagate(False)

        # 타이틀
        title_label = tk.Label(
            self.sidebar_frame,
            text="BlogMaster Pen",
            font=("Arial", 16, "bold"),
            fg="#818cf8",
            bg=self.COLOR_PANEL,
            padx=15,
            pady=20,
            anchor="w",
        )
        title_label.pack(fill="x")

        # 글 목록 컨테이너
        self.posts_container = tk.Frame(self.sidebar_frame, bg=self.COLOR_PANEL)
        self.posts_container.pack(fill="both", expand=True, padx=10, pady=5)

    def create_main_content(self):
        # 우측 메인 영역
        self.main_frame = tk.Frame(self.root, bg=self.COLOR_BG)
        self.main_frame.pack(side="right", fill="both", expand=True)

        # 상단 헤더 (탭 버튼 영역)
        self.header_frame = tk.Frame(
            self.main_frame, bg=self.COLOR_PANEL, height=60, highlightthickness=1
        )
        self.header_frame.config(highlightbackground=self.COLOR_BORDER)
        self.header_frame.pack(side="top", fill="x")

        self.tab_buttons = {}
        tabs = [("chat", "대화(AI)"), ("write", "편집기"), ("preview", "미리보기")]

        for tab_id, tab_name in tabs:
            btn = tk.Button(
                self.header_frame,
                text=tab_name,
                font=("Arial", 10, "bold"),
                fg=self.COLOR_TEXT_MUTED,
                bg=self.COLOR_PANEL,
                activeforeground=self.COLOR_TEXT,
                activebackground=self.COLOR_PRIMARY,
                bd=0,
                padx=15,
                pady=8,
                cursor="hand2",
                command=lambda t=tab_id: self.switch_tab(t),
            )
            btn.pack(side="left", padx=10, pady=12)
            self.tab_buttons[tab_id] = btn

        # 콘텐츠 작업 영역
        self.content_frame = tk.Frame(self.main_frame, bg=self.COLOR_BG)
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 1. AI 대화 탭 프레임
        self.chat_frame = tk.Frame(self.content_frame, bg=self.COLOR_BG)

        # 채팅 메시지 출력창
        self.chat_display = tk.Text(
            self.chat_frame,
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXT,
            font=("Arial", 11),
            bd=0,
            highlightthickness=0,
            wrap="word",
            state="disabled",
        )
        self.chat_display.pack(fill="both", expand=True, pady=(0, 15))

        # 채팅 입력 영역
        self.chat_input_frame = tk.Frame(self.chat_frame, bg=self.COLOR_BG)
        self.chat_input_frame.pack(fill="x", side="bottom")

        self.chat_entry = tk.Entry(
            self.chat_input_frame,
            bg=self.COLOR_PANEL,
            fg=self.COLOR_TEXT,
            insertbackground=self.COLOR_TEXT,
            font=("Arial", 11),
            bd=1,
            relief="solid",
        )
        self.chat_entry.pack(
            side="left", fill="x", expand=True, ipady=8, padx=(0, 10)
        )
        self.chat_entry.bind("<Return>", lambda event: self.send_message())

        self.send_button = tk.Button(
            self.chat_input_frame,
            text="전송",
            font=("Arial", 10, "bold"),
            fg=self.COLOR_TEXT,
            bg=self.COLOR_PRIMARY,
            activebackground="#4338ca",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.send_message,
        )
        self.send_button.pack(side="right")

        # 2. 편집기 탭 프레임
        self.editor_frame = tk.Frame(self.content_frame, bg=self.COLOR_BG)
        self.editor_text = tk.Text(
            self.editor_frame,
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXT,
            insertbackground=self.COLOR_TEXT,
            font=("Consolas", 12),
            bd=0,
            highlightthickness=0,
            undo=True,
        )
        self.editor_text.pack(fill="both", expand=True)
        self.editor_text.bind("<KeyRelease>", self.on_editor_change)

        # 3. 미리보기 탭 프레임
        self.preview_frame = tk.Frame(self.content_frame, bg=self.COLOR_BG)

        self.preview_title = tk.Label(
            self.preview_frame,
            text="",
            font=("Arial", 20, "bold"),
            fg=self.COLOR_TEXT,
            bg=self.COLOR_BG,
            anchor="w",
        )
        self.preview_title.pack(fill="x", pady=(0, 15))

        self.preview_content = tk.Label(
            self.preview_frame,
            text="",
            font=("Arial", 12),
            fg="#d1d5db",
            bg=self.COLOR_BG,
            anchor="nw",
            justify="left",
            wraplength=700,
        )
        self.preview_content.pack(fill="both", expand=True)

    def render_posts_sidebar(self):
        for widget in self.posts_container.winfo_children():
            widget.destroy()

        for post in self.posts:
            is_active = post["id"] == self.active_post_id
            bg_color = "#312e81" if is_active else self.COLOR_PANEL
            fg_color = self.COLOR_TEXT if is_active else self.COLOR_TEXT_MUTED

            btn = tk.Button(
                self.posts_container,
                text=post["title"],
                font=("Arial", 10),
                fg=fg_color,
                bg=bg_color,
                activebackground="#312e81",
                activeforeground=self.COLOR_TEXT,
                bd=0,
                anchor="w",
                padx=10,
                pady=10,
                cursor="hand2",
                command=lambda p_id=post["id"]: self.select_post(p_id),
            )
            btn.pack(fill="x", pady=2)

    def select_post(self, post_id):
        self.active_post_id = post_id
        self.render_posts_sidebar()
        self.load_active_post_to_editor()

    def get_active_post(self):
        for post in self.posts:
            if post["id"] == self.active_post_id:
                return post
        return self.posts[0]

    def load_active_post_to_editor(self):
        post = self.get_active_post()
        self.editor_text.delete("1.0", tk.END)
        self.editor_text.insert("1.0", post["content"])

    def on_editor_change(self, event=None):
        post = self.get_active_post()
        post["content"] = self.editor_text.get("1.0", tk.END).strip()

    def switch_tab(self, tab_id):
        self.chat_frame.pack_forget()
        self.editor_frame.pack_forget()
        self.preview_frame.pack_forget()

        for t_id, btn in self.tab_buttons.items():
            if t_id == tab_id:
                btn.config(bg=self.COLOR_PRIMARY, fg=self.COLOR_TEXT)
            else:
                btn.config(bg=self.COLOR_PANEL, fg=self.COLOR_TEXT_MUTED)

        if tab_id == "chat":
            self.chat_frame.pack(fill="both", expand=True)
            self.render_chat_messages()
        elif tab_id == "write":
            self.editor_frame.pack(fill="both", expand=True)
            self.load_active_post_to_editor()
        elif tab_id == "preview":
            self.preview_frame.pack(fill="both", expand=True)
            self.render_preview()

    def render_chat_messages(self):
        self.chat_display.config(state="normal")
        self.chat_display.delete("1.0", tk.END)

        for msg in self.messages:
            sender = "AI: " if msg["role"] == "ai" else "사용자: "
            text = f"{sender}{msg['text']}\n\n"
            self.chat_display.insert(tk.END, text)

        self.chat_display.config(state="disabled")
        self.chat_display.see(tk.END)

    def send_message(self):
        user_input = self.chat_entry.get().strip()
        if not user_input:
            return

        self.messages.append({"role": "user", "text": user_input})
        self.chat_entry.delete(0, tk.END)
        self.render_chat_messages()

        # AI 응답 시뮬레이션 (1초 후 응답)
        self.root.after(1000, lambda: self.receive_ai_response(user_input))

    def receive_ai_response(self, prompt):
        ai_reply = (
            f'좋은 아이디어네요! "{prompt}"와 관련하여 글의 구조를 잡아보았습니다.'
        )
        self.messages.append({"role": "ai", "text": ai_reply})
        self.render_chat_messages()

    def render_preview(self):
        post = self.get_active_post()
        self.preview_title.config(text=post["title"])
        self.preview_content.config(text=post["content"])


if __name__ == "__main__":
    root = tk.Tk()
    app = BlogMasterPenApp(root)
    root.mainloop()