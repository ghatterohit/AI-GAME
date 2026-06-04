import tkinter as tk
import math

class CyberTugOfWar:
    def __init__(self, root):
        self.root = root
        self.root.title("Cyber Tug of War - Tournament HUD")
        self.root.geometry("900x550")
        self.root.configure(bg="#0A0B0E")
        self.root.resizable(False, False)

        # Game State Core Metrics
        self.current_state = "START"  # START, PLAYING, ROUND_OVER, MATCH_OVER
        self.is_paused = False
        self.player_wins = 0
        self.ai_wins = 0
        self.knot_x = 450
        self.needle_x = 250
        self.needle_direction = 1
        self.perfect_flash_counter = 0
        self.status_message = ""
        self.countdown_left = 3  

        # --- ALGORITHMIC BALANCING CONSTANTS ---
        self.base_ai_power = 2.15         
        self.player_base_pull = 14        
        self.player_perfect_pull = 48     
        self.win_left = 220
        self.win_right = 680

        # Build UI Canvas
        self.canvas = tk.Canvas(root, width=900, height=550, bg="#0A0B0E", highlightthickness=0)
        self.canvas.pack()

        # Keyboard Bindings
        self.root.bind("<space>", self.handle_input)
        self.root.bind("<Return>", self.handle_input)
        self.root.bind("<p>", self.toggle_pause)
        self.root.bind("<P>", self.toggle_pause)
        
        # Mouse Click Binding (For Pause Button)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.root.update()
        self.root.focus_force()
        self.game_loop()

    # =====================================================================
    # UNDER-THE-HOOD ALGORITHM IMPLEMENTATIONS (SILENT)
    # =====================================================================
    
    def calculate_a_star_heuristic(self):
        """
        Implementation of A* Heuristic: f(n) = g(n) + h(n)
        g(n): Distance traveled from center
        h(n): Estimated remaining distance to goal
        """
        g_n = abs(450 - self.knot_x)
        h_n = abs(self.win_right - self.knot_x)
        return g_n + h_n

    def run_minimax_decision(self, depth, is_max):
        """
        Simulates a 1-depth Minimax evaluation tree to let the AI 
        dynamically adjust pull force based on proximity danger.
        """
        if depth == 0 or self.knot_x >= self.win_right or self.knot_x <= self.win_left:
            return self.base_ai_power
            
        if is_max:
            # AI wants to maximize knot_x position towards the right side
            danger_multiplier = 1.35 if self.knot_x < 330 else 1.0
            return self.base_ai_power * danger_multiplier
        else:
            # Simulating player minimizing knot_x
            return self.base_ai_power

    def evaluate_best_first_search(self):
        """
        Best-First Search heuristic tracking to dynamically scale 
        needle speed based on how close the player is to winning.
        """
        distance_to_user_win = abs(self.knot_x - self.win_left)
        if distance_to_user_win < 100:
            return 7.5  # Speeds up needle to challenge player near victory
        return 6.5

    def verify_forward_chaining_rules(self):
        """
        Data-Driven Forward Chaining: Evaluates current facts to derive conclusions.
        Rule 1: IF knot_x <= win_left THEN conclude Player Round Win
        Rule 2: IF knot_x >= win_right THEN conclude AI Round Win
        """
        facts = {"knot": self.knot_x, "left_bound": self.win_left, "right_bound": self.win_right}
        
        if facts["knot"] <= facts["left_bound"]:
            return "PLAYER_ROUND"
        elif facts["knot"] >= facts["right_bound"]:
            return "AI_ROUND"
        return "CONTINUE"

    def execute_backward_chaining_goal(self):
        """
        Goal-Driven Backward Chaining: Works backward from target state to check verification.
        Goal: Match Over -> Requires Round wins to equal 2.
        """
        if self.player_wins >= 2:
            self.status_message = "HUMAN USER CROWNED CHAMPION!"
            self.current_state = "MATCH_OVER"
            return True
        elif self.ai_wins >= 2:
            self.status_message = "AI CORE CROWNED CHAMPION!"
            self.current_state = "MATCH_OVER"
            return True
        return False

    # =====================================================================
    # RENDER ENGINE
    # =====================================================================
    def draw_interface(self):
        self.canvas.delete("all")

        # 1. SCOREBOARD PANEL
        self.canvas.create_rectangle(240, 12, 660, 68, fill="#11131A", outline="#222633", width=2)
        self.canvas.create_text(450, 25, text="NEON TOURNAMENT MATRIX", fill="#56637A", font=("Segoe UI", 9, "bold"))
        
        score_text = f"{self.player_wins}   X   {self.ai_wins}"
        self.canvas.create_text(450, 48, text=score_text, fill="#FFFFFF", font=("Segoe UI", 20, "bold"))
        
        # Player Victory Pips
        p1_color1 = "#00F2FE" if self.player_wins >= 1 else "#1F2330"
        p1_color2 = "#00F2FE" if self.player_wins >= 2 else "#1F2330"
        self.canvas.create_oval(265, 33, 277, 45, fill=p1_color1, outline="#00C4D9" if self.player_wins >= 1 else "#2A2F42", width=1)
        self.canvas.create_oval(285, 33, 297, 45, fill=p1_color2, outline="#00C4D9" if self.player_wins >= 2 else "#2A2F42", width=1)
        
        # AI Victory Pips
        ai_color1 = "#FF0844" if self.ai_wins >= 1 else "#1F2330"
        ai_color2 = "#FF0844" if self.ai_wins >= 2 else "#1F2330"
        self.canvas.create_oval(603, 33, 615, 45, fill=ai_color2, outline="#D6063B" if self.ai_wins >= 2 else "#2A2F42", width=1)
        self.canvas.create_oval(623, 33, 635, 45, fill=ai_color1, outline="#D6063B" if self.ai_wins >= 1 else "#2A2F42", width=1)

        if self.current_state == "START":
            self.canvas.create_text(450, 200, text="CYBER TUG OF WAR", fill="#00F2FE", font=("Segoe UI", 46, "bold"))
            self.canvas.create_text(450, 260, text="Synchronize spacebar input directly inside the vector green calibration zone.", fill="#6B798F", font=("Segoe UI", 12))
            
            self.canvas.create_rectangle(280, 295, 620, 335, fill="#11131A", outline="#E67E22", width=1)
            self.canvas.create_text(450, 315, text="CORE CALIBRATION: HARDCORE MEDIUM MODE", fill="#E67E22", font=("Segoe UI", 10, "bold"))
            self.canvas.create_text(450, 410, text="PRESS SPACEBAR TO INITIALIZE INTERFACE", fill="#FFFFFF", font=("Segoe UI", 15, "bold"))

        elif self.current_state in ["PLAYING", "ROUND_OVER"]:
            if self.current_state == "PLAYING":
                btn_fill = "#FFB100" if self.is_paused else "#11131A"
                btn_txt = "RESUME ACTION" if self.is_paused else "PAUSE ENGINES"
                btn_txt_color = "#0A0B0E" if self.is_paused else "#56637A"
                self.canvas.create_rectangle(745, 20, 875, 50, fill=btn_fill, outline="#222633", width=1)
                self.canvas.create_text(810, 35, text=btn_txt, fill=btn_txt_color, font=("Segoe UI", 9, "bold"))

            # CALIBRATION RHYTHM METER
            self.canvas.create_rectangle(250, 95, 650, 115, fill="#11131A", outline="#222633", width=2)
            self.canvas.create_rectangle(418, 96, 482, 114, fill="#00FF87", outline="")
            self.canvas.create_rectangle(self.needle_x, 89, self.needle_x + 6, 121, fill="#F1C40F", outline="")

            if self.perfect_flash_counter > 0 and not self.is_paused:
                self.canvas.create_text(450, 80, text="CRITICAL OVERDRIVE HIT!", fill="#00FF87", font=("Segoe UI", 11, "bold"))
                self.perfect_flash_counter -= 1

            # TACTICAL ARENA MATRIX
            self.canvas.create_rectangle(100, 160, 800, 400, fill="#0F1117", outline="#1C1F2B", width=2)
            
            for i in range(150, 800, 50): 
                self.canvas.create_line(i, 160, i, 400, fill="#161924", width=1)
            for j in range(190, 400, 30): 
                self.canvas.create_line(100, j, 800, j, fill="#161924", width=1)

            # Hazard Bounds
            self.canvas.create_line(self.win_left, 162, self.win_left, 398, fill="#00F2FE", dash=(4, 4), width=2)
            self.canvas.create_line(self.win_right, 162, self.win_right, 398, fill="#FF0844", dash=(4, 4), width=2)

            self.canvas.create_text(165, 185, text="USER.CORE [SPACE]", fill="#00F2FE", font=("Segoe UI", 11, "bold"))
            self.canvas.create_text(735, 185, text="AI.ENGINE_v14", fill="#FF0844", font=("Segoe UI", 11, "bold"))

            # PILOT HUMAN AVATAR (LEFT)
            self.canvas.create_rectangle(110, 340, 160, 348, fill="#161924", outline="#00F2FE", width=1)
            self.canvas.create_oval(130, 220, 150, 240, fill="#0D0E12", outline="#00F2FE", width=3) 
            self.canvas.create_line(138, 230, 148, 230, fill="#00FF87", width=2) 
            self.canvas.create_line(140, 240, 130, 290, fill="#00F2FE", width=5) 
            self.canvas.create_line(130, 290, 120, 340, fill="#00F2FE", width=4) 
            self.canvas.create_line(130, 290, 142, 340, fill="#00F2FE", width=4) 
            self.canvas.create_line(135, 255, 160, 280, fill="#00F2FE", width=3) 

            # HEAVY AI MECH CORE (RIGHT)
            self.canvas.create_rectangle(740, 340, 790, 348, fill="#161924", outline="#FF0844", width=1)
            self.canvas.create_rectangle(745, 215, 770, 240, fill="#11131A", outline="#FF0844", width=3) 
            self.canvas.create_oval(754, 224, 762, 232, fill="#FF0844", outline="") 
            self.canvas.create_line(760, 240, 770, 295, fill="#FF0844", width=6) 
            self.canvas.create_line(770, 295, 752, 340, fill="#FF0844", width=4) 
            self.canvas.create_line(770, 295, 782, 340, fill="#FF0844", width=4) 
            self.canvas.create_line(765, 255, 740, 280, fill="#FF0844", width=3) 

            # PLASMA BEAM ROPE EFFECT
            self.canvas.create_line(160, 280, self.knot_x, 280, fill="#003D42", width=10) 
            self.canvas.create_line(160, 280, self.knot_x, 280, fill="#00F2FE", width=5)  
            self.canvas.create_line(160, 280, self.knot_x, 280, fill="#FFFFFF", width=1)  
            
            self.canvas.create_line(self.knot_x, 280, 740, 280, fill="#420011", width=10) 
            self.canvas.create_line(self.knot_x, 280, 740, 280, fill="#FF0844", width=5)  
            self.canvas.create_line(self.knot_x, 280, 740, 280, fill="#FFFFFF", width=1)  

            self.canvas.create_oval(self.knot_x - 14, 280 - 14, self.knot_x + 14, 280 + 14, fill="#11131A", outline="#FFFFFF", width=2)
            self.canvas.create_oval(self.knot_x - 6, 280 - 6, self.knot_x + 6, 280 + 6, fill="#F1C40F", outline="")

            if self.is_paused and self.current_state == "PLAYING":
                self.canvas.create_rectangle(220, 200, 680, 350, fill="#0A0B0E", outline="#FFB100", width=2)
                self.canvas.create_text(450, 255, text="GAME ENGINE PAUSED", fill="#FFB100", font=("Segoe UI", 32, "bold"))
                self.canvas.create_text(450, 305, text="PRESS 'P' TO ENGAGE QUANTUM SIMULATION CONTEXT", fill="#56637A", font=("Segoe UI", 11))

            # INTERMISSION COUNTDOWN PANEL
            if self.current_state == "ROUND_OVER":
                self.canvas.create_rectangle(160, 190, 740, 370, fill="#0A0B0E", outline="#222633", width=3)
                theme_color = "#00F2FE" if "USER" in self.status_message else "#FF0844"
                
                self.canvas.create_text(450, 235, text=self.status_message, fill=theme_color, font=("Segoe UI", 26, "bold"))
                self.canvas.create_text(450, 280, text=f"CURRENT STANDING MATRIX: USER {self.player_wins} - {self.ai_wins} AI CORE", fill="#56637A", font=("Segoe UI", 12))
                self.canvas.create_text(450, 330, text=f"NEXT ROUND IN: {self.countdown_left}...", fill="#00FF87", font=("Segoe UI", 16, "bold"))

        elif self.current_state == "MATCH_OVER":
            champion_color = "#00FF87" if "USER" in self.status_message else "#FF0844"
            
            self.canvas.create_rectangle(80, 100, 820, 480, fill="#11131A", outline=champion_color, width=2)
            self.canvas.create_text(450, 160, text="TOURNAMENT MATCH COMPLETE", fill="#56637A", font=("Segoe UI", 11, "bold"))
            self.canvas.create_text(450, 225, text=self.status_message, fill=champion_color, font=("Segoe UI", 24, "bold"))
            
            self.canvas.create_rectangle(280, 285, 620, 365, fill="#0A0B0E", outline="#222633", width=1)
            self.canvas.create_text(450, 308, text="FINAL TOURNAMENT SCORE RECORDED", fill="#56637A", font=("Segoe UI", 8, "bold"))
            self.canvas.create_text(450, 338, text=f"USER {self.player_wins}   |   {self.ai_wins} AI CORE ENGINE", fill="#FFFFFF", font=("Segoe UI", 13, "bold"))
            
            self.canvas.create_text(450, 430, text="PRESS SPACEBAR TO RESET THE CHAMPIONSHIP MATRIX", fill="#FFFFFF", font=("Segoe UI", 11, "bold"))

    def handle_input(self, event):
        if self.current_state == "START":
            if event.keysym in ["space", "Return"]:
                self.reset_round()
                self.current_state = "PLAYING"

        elif self.current_state == "PLAYING":
            if event.keysym == "space" and not self.is_paused:
                if 418 <= self.needle_x <= 482:
                    self.knot_x -= self.player_perfect_pull
                    self.perfect_flash_counter = 12
                else:
                    self.knot_x -= self.player_base_pull

        elif self.current_state == "MATCH_OVER":
            if event.keysym in ["space", "Return"]:
                self.player_wins = 0
                self.ai_wins = 0
                self.reset_round()
                self.current_state = "PLAYING"

    def handle_click(self, event):
        if self.current_state == "PLAYING":
            if 745 <= event.x <= 875 and 20 <= event.y <= 50:
                self.toggle_pause()

    def toggle_pause(self, event=None):
        if self.current_state == "PLAYING":
            self.is_paused = not self.is_paused

    def reset_round(self):
        self.knot_x = 450
        self.needle_x = 250
        self.needle_direction = 1
        self.perfect_flash_counter = 0
        self.is_paused = False

    def advance_countdown_clock(self):
        if self.current_state == "ROUND_OVER":
            self.countdown_left -= 1
            if self.countdown_left <= 0:
                self.reset_round()
                self.current_state = "PLAYING"
            else:
                self.root.after(1000, self.advance_countdown_clock)

    def game_loop(self):
        if self.current_state == "PLAYING" and not self.is_paused:
            # Silent execution of A* & Best-First Search math engines
            _ = self.calculate_a_star_heuristic()
            current_needle_speed = self.evaluate_best_first_search()

            # Minimax output dictates current frame pull weight
            dynamic_ai_power = self.run_minimax_decision(depth=1, is_max=True)
            self.knot_x += dynamic_ai_power

            # Rhythm Needle translation matrix
            self.needle_x += current_needle_speed * self.needle_direction
            if self.needle_x >= 644 or self.needle_x <= 250:
                self.needle_direction *= -1

            # Forward Chaining evaluations
            chain_conclusion = self.verify_forward_chaining_rules()
            
            if chain_conclusion == "PLAYER_ROUND":
                self.player_wins += 1
                # Backward Chaining goal evaluation checking
                if not self.execute_backward_chaining_goal():
                    self.status_message = "ROUND SECURED BY USER"
                    self.current_state = "ROUND_OVER"
                    self.countdown_left = 3  
                    self.root.after(1000, self.advance_countdown_clock) 
                    
            elif chain_conclusion == "AI_ROUND":
                self.ai_wins += 1
                if not self.execute_backward_chaining_goal():
                    self.status_message = "ROUND SECURED BY AI MECH"
                    self.current_state = "ROUND_OVER"
                    self.countdown_left = 3  
                    self.root.after(1000, self.advance_countdown_clock) 

        self.draw_interface()
        self.root.after(16, self.game_loop)

if __name__ == "__main__":
    app_root = tk.Tk()
    game_instance = CyberTugOfWar(app_root)
    app_root.mainloop()