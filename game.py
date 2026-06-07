import tkinter as tk
from tkinter import messagebox, filedialog
import json
import random

from translations import translate


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.language = "hr"
        self.root.title(self.tr("title"))

        self.canvas_width = 1000
        self.canvas_height = 600
        self.cell_size = 20
        self.snake = [(5, 5), (4, 5), (3, 5)]
        self.food = (8, 8)
        self.direction = "Right"
        self.running = False
        self.speed = 100

        self.create_menu()
        self.create_toolbar()
        self.bind_shortcuts()

        self.canvas = tk.Canvas(root, width=self.canvas_width, height=self.canvas_height, bg="black")
        self.canvas.pack()

        self.root.bind("<KeyPress>", self.on_key_press)
        self.canvas.bind("<Button-1>", self.on_mouse_click)

        self.draw_game()

    def tr(self, key):
        return translate(self.language, key)

    def create_menu(self):
        menubar = tk.Menu(self.root)

        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label=self.tr("new_game"), command=self.start_game, accelerator="Ctrl+N")
        game_menu.add_command(label=self.tr("pause_game"), command=self.pause_game, accelerator="Ctrl+P")
        game_menu.add_command(label=self.tr("resume_game"), command=self.resume_game, accelerator="Ctrl+R")
        game_menu.add_separator()
        game_menu.add_command(label=self.tr("exit"), command=self.root.quit, accelerator="Ctrl+Q")
        menubar.add_cascade(label=self.tr("game"), menu=game_menu)

        settings_menu = tk.Menu(menubar, tearoff=0)
        settings_menu.add_command(label=self.tr("game_settings"), command=self.open_settings_window, accelerator="Ctrl+S")
        menubar.add_cascade(label=self.tr("settings"), menu=settings_menu)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label=self.tr("save_game"), command=self.save_game, accelerator="Ctrl+Shift+S")
        file_menu.add_command(label=self.tr("load_game"), command=self.load_game, accelerator="Ctrl+O")
        menubar.add_cascade(label=self.tr("save_load"), menu=file_menu)

        self.root.config(menu=menubar)

    def create_toolbar(self):
        toolbar = tk.Frame(self.root, bg="gray")
        start_button = tk.Button(toolbar, text=self.tr("new_game_reset"), command=self.start_game)
        pause_button = tk.Button(toolbar, text=self.tr("pause_btn"), command=self.pause_game)
        resume_button = tk.Button(toolbar, text=self.tr("resume_btn"), command=self.resume_game)

        start_button.pack(side=tk.LEFT, padx=2, pady=2)
        pause_button.pack(side=tk.LEFT, padx=2, pady=2)
        resume_button.pack(side=tk.LEFT, padx=2, pady=2)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        self.toolbar = toolbar

    def bind_shortcuts(self):
        self.root.bind_all("<Control-n>", lambda _: self.start_game())
        self.root.bind_all("<Control-p>", lambda _: self.pause_game())
        self.root.bind_all("<Control-r>", lambda _: self.resume_game())
        self.root.bind_all("<Control-q>", lambda _: self.root.quit())
        self.root.bind_all("<Control-s>", lambda _: self.open_settings_window())
        self.root.bind_all("<Control-Shift-S>", lambda _: self.save_game())
        self.root.bind_all("<Control-o>", lambda _: self.load_game())

    def rebuild_ui(self):
        self.root.config(menu=tk.Menu(self.root))
        self.create_menu()
        self.toolbar.destroy()
        self.create_toolbar()
        self.toolbar.pack(side=tk.TOP, fill=tk.X, before=self.canvas)

    def draw_game(self):
        self.canvas.delete("all")
        for x, y in self.snake:
            self.canvas.create_rectangle(
                x * self.cell_size, y * self.cell_size,
                (x + 1) * self.cell_size, (y + 1) * self.cell_size,
                fill="green"
            )

        fx, fy = self.food
        self.canvas.create_oval(
            fx * self.cell_size, fy * self.cell_size,
            (fx + 1) * self.cell_size, (fy + 1) * self.cell_size,
            fill="red"
        )

    def move_snake(self):
        if not self.running:
            return

        head_x, head_y = self.snake[0]
        if self.direction == "Right":
            head_x += 1
        elif self.direction == "Left":
            head_x -= 1
        elif self.direction == "Up":
            head_y -= 1
        elif self.direction == "Down":
            head_y += 1

        new_head = (head_x, head_y)

        if new_head == self.food:
            self.food = self.generate_food()
        else:
            self.snake.pop()

        if new_head in self.snake or head_x < 0 or head_y < 0 or \
            head_x >= self.canvas_width // self.cell_size or head_y >= self.canvas_height // self.cell_size:
                self.game_over()
                return

        self.snake.insert(0, new_head)
        self.draw_game()
        self.root.after(self.speed, self.move_snake)

    def generate_food(self):
        while True:
            fx = random.randint(0, (self.canvas_width // self.cell_size) - 1)
            fy = random.randint(0, (self.canvas_height // self.cell_size) - 1)
            if (fx, fy) not in self.snake:
                return (fx, fy)

    def start_game(self):
        self.reset_game()
        self.running = True
        self.move_snake()

    def pause_game(self):
        self.running = False

    def resume_game(self):
        if not self.running:
            self.running = True
            self.move_snake()

    def reset_game(self):
        self.snake = [(5, 5), (4, 5), (3, 5)]
        self.food = (8, 8)
        self.direction = "Right"
        self.running = False
        self.draw_game()

    def on_key_press(self, event):
        if event.keysym in ["Left", "a", "A"]:
            if self.direction != "Right":
                self.direction = "Left"
        elif event.keysym in ["Right", "d", "D"]:
            if self.direction != "Left":
                self.direction = "Right"
        elif event.keysym in ["Up", "w", "W"]:
            if self.direction != "Down":
                self.direction = "Up"
        elif event.keysym in ["Down", "s", "S"]:
            if self.direction != "Up":
                self.direction = "Down"

    def on_mouse_click(self, event):
        self.running = False
        messagebox.showinfo(self.tr("info"), self.tr("mouse_click").format(event.x, event.y))

    def game_over(self):
        self.running = False
        if messagebox.askyesno(self.tr("game_over_title"), self.tr("game_over_msg")):
            self.reset_game()
        else:
            self.show_thank_you_screen()

    def show_thank_you_screen(self):
        thank_you_window = tk.Toplevel(self.root)
        thank_you_window.title(self.tr("thank_you_title"))
        thank_you_window.geometry("350x100")
        tk.Label(thank_you_window, text=self.tr("thank_you_msg"), font=("Arial", 14)).pack(expand=True)
        tk.Button(thank_you_window, text=self.tr("exit_btn"), command=self.root.quit).pack(pady=10)

    def save_game(self):
        save_data = {
            "snake": [list(segment) for segment in self.snake],
            "food": list(self.food),
            "direction": self.direction,
            "speed": self.speed,
        }
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json", filetypes=[(self.tr("json_files"), "*.json")]
        )
        if file_path:
            with open(file_path, "w") as f:
                json.dump(save_data, f)

    def load_game(self):
        file_path = filedialog.askopenfilename(filetypes=[(self.tr("json_files"), "*.json")])
        if file_path:
            with open(file_path, "r") as f:
                load_data = json.load(f)
                self.snake = [tuple(segment) for segment in load_data["snake"]]
                self.food = tuple(load_data["food"])
                self.direction = load_data["direction"]
                self.speed = load_data.get("speed", 100)
                while self.food in self.snake:
                    self.food = self.generate_food()
                self.running = False
                self.draw_game()
                if messagebox.askyesno(self.tr("game_loaded_title"), self.tr("game_loaded_msg")):
                    self.running = True
                    self.move_snake()

    def open_settings_window(self):
        settings_window = tk.Toplevel(self.root)
        settings_window.title(self.tr("game_settings"))

        tk.Label(settings_window, text=self.tr("width_label")).grid(row=0, column=0, padx=10, pady=5)
        width_entry = tk.Entry(settings_window)
        width_entry.insert(0, str(self.canvas_width))
        width_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(settings_window, text=self.tr("height_label")).grid(row=1, column=0, padx=10, pady=5)
        height_entry = tk.Entry(settings_window)
        height_entry.insert(0, str(self.canvas_height))
        height_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(settings_window, text=self.tr("speed_label")).grid(row=2, column=0, padx=10, pady=5)
        speed_slider = tk.Scale(settings_window, from_=50, to=300, orient=tk.HORIZONTAL)
        speed_slider.set(self.speed)
        speed_slider.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(settings_window, text=self.tr("language_label")).grid(row=3, column=0, padx=10, pady=5)
        lang_options = [self.tr("lang_hr"), self.tr("lang_en")]
        lang_var = tk.StringVar(value=lang_options[0 if self.language == "hr" else 1])
        lang_menu = tk.OptionMenu(settings_window, lang_var, *lang_options)
        lang_menu.grid(row=3, column=1, padx=10, pady=5)

        def save_settings():
            try:
                new_lang = "hr" if lang_var.get() == lang_options[0] else "en"
                self.canvas_width = int(width_entry.get())
                self.canvas_height = int(height_entry.get())
                self.speed = speed_slider.get()
                self.canvas.config(width=self.canvas_width, height=self.canvas_height)
                if new_lang != self.language:
                    self.language = new_lang
                    self.root.title(self.tr("title"))
                    self.rebuild_ui()
                self.reset_game()
                settings_window.destroy()
            except ValueError:
                messagebox.showerror(self.tr("error"), self.tr("invalid_input"))

        tk.Button(settings_window, text=self.tr("save_btn"), command=save_settings).grid(
            row=4, column=0, columnspan=2, pady=10
        )
