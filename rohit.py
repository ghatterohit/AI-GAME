import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

# Set up the theme and color scheme matching the web app
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TicTacToeApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Tic Tac Toe - Premium Unbeatable AI (Best of 3)")
        self.geometry("450x700")
        self.resizable(False, False)
        self.configure(fg_color="#12131C")

        # Game State Variables
        self.board = [""] * 9
        self.human = "X"
        self.ai = "O"
        self.game_over = False
        self.is_paused = False
        self.total_rounds_played = 0
        self.scores = {"human": 0, "ai": 0, "draws": 0}

        # UI Styling Colors
        self.color_x = "#FF5E7E"
        self.color_o = "#00F2FE"
        self.color_bg = "#1A1C29"

        self.build_ui()

    def build_ui(self):
        # 1. Title Headers
        self.title_lbl = ctk.CTkLabel(self, text="Tic Tac Toe", font=("Segoe UI", 32, "bold"), text_color="#00f2fe")
        self.title_lbl.pack(pady=(20, 2))

        self.subtitle_lbl = ctk.CTkLabel(self, text="BEST OF 3 SERIES", font=("Segoe UI", 12, "bold"), text_color="#f1c40f")
        self.subtitle_lbl.pack(pady=(0, 5))

        self.info_lbl = ctk.CTkLabel(self, text="You = X  |  AI = O", font=("Segoe UI", 14), text_color="#8F94A5")
        self.info_lbl.pack(pady=(0, 15))

        # 2. Scoreboard Container
        self.score_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.score_frame.pack(fill="x", padx=40, pady=10)

        # Card: Human
        self.human_card = ctk.CTkFrame(self.score_frame, fg_color=self.color_bg, corner_radius=14, border_width=1, border_color="#2A2D3E")
        self.human_card.pack(side="left", expand=True, fill="both", padx=5)
        ctk.CTkLabel(self.human_card, text="YOU (X)", font=("Segoe UI", 10, "bold"), text_color="#8F94A5").pack(pady=(8, 2))
        self.human_score_lbl = ctk.CTkLabel(self.human_card, text="0", font=("Segoe UI", 24, "bold"), text_color=self.color_x)
        self.human_score_lbl.pack(pady=(0, 8))

        # Card: Draws
        self.draw_card = ctk.CTkFrame(self.score_frame, fg_color=self.color_bg, corner_radius=14, border_width=1, border_color="#2A2D3E")
        self.draw_card.pack(side="left", expand=True, fill="both", padx=5)
        ctk.CTkLabel(self.draw_card, text="DRAWS", font=("Segoe UI", 10, "bold"), text_color="#8F94A5").pack(pady=(8, 2))
        self.draw_score_lbl = ctk.CTkLabel(self.draw_card, text="0", font=("Segoe UI", 24, "bold"), text_color="#E2E8F0")
        self.draw_score_lbl.pack(pady=(0, 8))

        # Card: AI
        self.ai_card = ctk.CTkFrame(self.score_frame, fg_color=self.color_bg, corner_radius=14, border_width=1, border_color="#2A2D3E")
        self.ai_card.pack(side="left", expand=True, fill="both", padx=5)
        ctk.CTkLabel(self.ai_card, text="AI (O)", font=("Segoe UI", 10, "bold"), text_color="#8F94A5").pack(pady=(8, 2))
        self.ai_score_lbl = ctk.CTkLabel(self.ai_card, text="0", font=("Segoe UI", 24, "bold"), text_color=self.color_o)
        self.ai_score_lbl.pack(pady=(0, 8))

        # 3. Game Matrix Board 
        self.board_frame = ctk.CTkFrame(self, fg_color="#151622", corner_radius=20)
        self.board_frame.pack(pady=20, ipadx=10, ipady=10)

        self.buttons = []
        for i in range(9):
            row = i // 3
            col = i % 3
            btn = ctk.CTkButton(
                self.board_frame, text="", font=("Segoe UI", 36, "bold"),
                width=100, height=100, corner_radius=14,
                fg_color=self.color_bg, hover_color="#25283A",
                command=lambda idx=i: self.human_move(idx)
            )
            btn.grid(row=row, column=col, padx=6, pady=6)
            self.buttons.append(btn)

        # 4. Action Control Panel
        self.control_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.control_frame.pack(pady=15)

        self.reset_btn = ctk.CTkButton(
            self.control_frame, text="Reset Series", font=("Segoe UI", 14, "bold"),
            fg_color="#6c5ce7", hover_color="#a29bfe", height=40, width=140, corner_radius=12,
            command=self.restart_match
        )
        self.reset_btn.grid(row=0, column=0, padx=10)

        self.pause_btn = ctk.CTkButton(
            self.control_frame, text="Pause Game", font=("Segoe UI", 14, "bold"),
            fg_color="#20222E", border_width=1, border_color="#2D3041",
            text_color="#E2E8F0", hover_color="#2E3146", height=40, width=140, corner_radius=12,
            command=self.toggle_pause
        )
        self.pause_btn.grid(row=0, column=1, padx=10)

    def update_score_ui(self):
        self.human_score_lbl.configure(text=str(self.scores["human"]))
        self.draw_score_lbl.configure(text=str(self.scores["draws"]))
        self.ai_score_lbl.configure(text=str(self.scores["ai"]))

    def toggle_pause(self):
        if self.game_over:
            return
        self.is_paused = not self.is_paused
        if self.is_paused:
            self.pause_btn.configure(text="Resume Game", fg_color="#f1c40f", text_color="#000000", hover_color="#f39c12")
            for btn in self.buttons:
                btn.configure(state="disabled")
        else:
            self.pause_btn.configure(text="Pause Game", fg_color="#20222E", text_color="#E2E8F0", hover_color="#2E3146")
            for i, btn in enumerate(self.buttons):
                if self.board[i] == "":
                    btn.configure(state="normal")

    def check_series_status(self):
        if self.scores["human"] == 2:
            self.game_over = True
            messagebox.showinfo("Series Over", "🏆 CONGRATULATIONS! You won the Best of 3 series!")
            self.restart_match()
            return True
        if self.scores["ai"] == 2:
            self.game_over = True
            messagebox.showinfo("Series Over", "🤖 MATCH OVER! The AI has won the Best of 3 series!")
            self.restart_match()
            return True

        if self.total_rounds_played >= 3:
            self.game_over = True
            if self.scores["human"] > self.scores["ai"]:
                messagebox.showinfo("Series Over", "🏆 CONGRATULATIONS! You had more points and won the series!")
                self.restart_match()
                return True
            elif self.scores["ai"] > self.scores["human"]:
                messagebox.showinfo("Series Over", "🤖 MATCH OVER! The AI had more points and won the series!")
                self.restart_match()
                return True
            else:
                # Handled a flat tie (e.g. 3 draws, or 1 win, 1 loss, 1 draw)
                messagebox.showinfo("Series Draw", "⚖️ The series ends in a dead DRAW!")
                self.restart_match()
                return True
        return False

    def human_move(self, idx):
        if self.is_paused or self.game_over or self.board[idx] != "":
            return

        self.board[idx] = self.human
        self.buttons[idx].configure(text=self.human, text_color=self.color_x, state="disabled")

        if self.check_winner(self.board, self.human):
            self.scores["human"] += 1
            self.total_rounds_played += 1
            self.update_score_ui()
            if not self.check_series_status():
                messagebox.showinfo("Round Over", "You won this round!")
                self.restart_round()
            return

        if "" not in self.board:
            self.scores["draws"] += 1
            self.total_rounds_played += 1
            self.update_score_ui()
            if not self.check_series_status():
                messagebox.showinfo("Round Over", "This round is a Draw!")
                self.restart_round()
            return

        self.ai_move()

    def ai_move(self):
        if self.game_over:
            return

        best_score = float("-inf")
        best_move = -1

        for i in range(9):
            if self.board[i] == "":
                self.board[i] = self.ai
                score = self.minimax(self.board, 0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i

        if best_move != -1:
            self.board[best_move] = self.ai
            self.buttons[best_move].configure(text=self.ai, text_color=self.color_o, state="disabled")

            if self.check_winner(self.board, self.ai):
                self.scores["ai"] += 1
                self.total_rounds_played += 1
                self.update_score_ui()
                if not self.check_series_status():
                    messagebox.showinfo("Round Over", "AI wins this round!")
                    self.restart_round()
                return

            if "" not in self.board:
                self.scores["draws"] += 1
                self.total_rounds_played += 1
                self.update_score_ui()
                if not self.check_series_status():
                    messagebox.showinfo("Round Over", "This round is a Draw!")
                    self.restart_round()

    def minimax(self, temp_board, depth, is_maximizing):
        if self.check_winner(temp_board, self.ai): return 10 - depth
        if self.check_winner(temp_board, self.human): return depth - 10
        if "" not in temp_board: return 0

        if is_maximizing:
            best_score = float("-inf")
            for i in range(9):
                if temp_board[i] == "":
                    temp_board[i] = self.ai
                    score = self.minimax(temp_board, depth + 1, False)
                    temp_board[i] = ""
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(9):
                if temp_board[i] == "":
                    temp_board[i] = self.human
                    score = self.minimax(temp_board, depth + 1, True)
                    temp_board[i] = ""
                    best_score = min(score, best_score)
            return best_score

    def check_winner(self, b, player):
        win_patterns = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
        return any(all(b[idx] == player for idx in pattern) for pattern in win_patterns)

    def restart_round(self):
        self.board = [""] * 9
        for btn in self.buttons:
            btn.configure(text="", state="normal", fg_color=self.color_bg)
        if self.is_paused:
            self.toggle_pause()

    def restart_match(self):
        self.scores = {"human": 0, "ai": 0, "draws": 0}
        self.total_rounds_played = 0
        self.game_over = False
        self.update_score_ui()
        self.restart_round()

if __name__ == "__main__":
    app = TicTacToeApp()
    app.mainloop()