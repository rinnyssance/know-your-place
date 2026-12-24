"""Run with python game.py. Local Python/Tk prototype; no packages required."""

import tkinter as tk

from game_state import GameState
from activities import ACTIVITIES
from math_logic import COINS, SNACKS, format_money
from scenes import SceneRenderer
from walk_view import WalkView


PARCHMENT = "#FFF1D5"
INK = "#292D30"
FOREST = "#24563B"
BORDER = "#594638"
SAND = "#E4D6B5"


class Game:
    def __init__(self, root):
        self.root = root
        self.walk = None
        self.sessions = {key: GameState(activity_id=key) for key in ACTIVITIES}
        self.state = self.sessions["corner_store"]
        self.modal = None
        self.modal_host = None
        self.answer_entry = None
        self.answer_var = tk.StringVar()
        root.title("Know Your Place · Big numbers. Little adventures.")
        root.geometry("1120x800")
        root.minsize(960, 780)
        root.configure(bg=PARCHMENT)
        self.build_shell()
        root.bind("<Escape>", self.back)
        root.bind("<MouseWheel>", self.scroll_modal)
        root.bind("<Next>", lambda event: self.scroll_page(1))
        root.bind("<Prior>", lambda event: self.scroll_page(-1))
        root.bind("<Configure>", self.resize_modal)
        self.render_location()

    @property
    def activity(self):
        return ACTIVITIES[self.state.activity_id]

    def label(self, parent, text, size=12, bold=False, bg=PARCHMENT, fg=INK, **kwargs):
        return tk.Label(parent, text=text, bg=bg, fg=fg,
                        font=("Segoe UI", size, "bold" if bold else "normal"), **kwargs)

    def button(self, parent, text, command, primary=False):
        button = tk.Button(parent, text=text, command=command,
                         bg=FOREST if primary else PARCHMENT,
                         fg=PARCHMENT if primary else INK,
                         activebackground="#194454" if primary else SAND,
                         activeforeground=PARCHMENT if primary else INK,
                         font=("Segoe UI", 11, "bold"), relief="flat",
                         borderwidth=0, padx=17, pady=10, cursor="hand2",
                         highlightthickness=2, highlightbackground=BORDER,
                         highlightcolor="#28657D", takefocus=True)
        button.bind("<Return>", lambda event: button.invoke())
        return button

    def build_shell(self):
        header = tk.Frame(self.root, bg=FOREST, padx=30, pady=18)
        header.pack(fill="x")
        wordmark = tk.Frame(header, bg=FOREST)
        wordmark.pack(side="left")
        tk.Label(wordmark, text="KNOW YOUR PLACE", font=("Georgia", 22, "bold"),
                 fg=PARCHMENT, bg=FOREST).pack(anchor="w")
        self.label(wordmark, "Big numbers. Little adventures.", 11,
                   bg=FOREST, fg=PARCHMENT).pack(anchor="w", pady=(4, 0))
        self.header_status = self.label(header, "A LITTLE NEIGHBORHOOD ADVENTURE", 10,
                                        bg=FOREST, fg=PARCHMENT)
        self.header_status.pack(side="right")
        self.location_bar = tk.Frame(self.root, bg=SAND, padx=30, pady=10)
        self.location_bar.pack(fill="x")
        self.location_title = self.label(self.location_bar, "", 12, True, bg=SAND)
        self.location_title.pack(side="left")
        self.back_button = self.button(self.location_bar, "← Neighborhood", self.back)
        self.walk_button = self.button(self.location_bar, "Walk to Tami’s kitchen →", self.start_walk, True)
        self.stage = tk.Frame(self.root, bg="#B1CF68")
        self.stage.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(self.stage, bg="#B1CF68", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.renderer = SceneRenderer(self.canvas)
        self.canvas.bind("<Configure>", lambda event: self.renderer.draw(self.state.location))
        self.story = tk.Frame(self.root, bg=PARCHMENT, padx=30, pady=18)
        self.story.pack(fill="x")
        self.story_copy = tk.Frame(self.story, bg=PARCHMENT)
        self.story_copy.pack(side="left", fill="both", expand=True)
        self.kicker = self.label(self.story_copy, "", 10, True)
        self.kicker.pack(anchor="w")
        self.story_heading = tk.Label(self.story_copy, text="", bg=PARCHMENT, fg=INK,
                                      font=("Georgia", 23, "bold"), wraplength=530, justify="left")
        self.story_heading.pack(anchor="w", pady=(5, 7))
        self.story_text = self.label(self.story_copy, "", 12, justify="left", wraplength=530)
        self.story_text.pack(anchor="w")
        self.story_actions = tk.Frame(self.story, bg=PARCHMENT)
        self.story_actions.pack(side="right", padx=(20, 0))
        footer = tk.Frame(self.root, bg=PARCHMENT, padx=30, pady=7)
        footer.pack(fill="x")
        self.label(footer, "Take your time. There is more than one way to work it out.", 10).pack(side="left")
        self.label(footer, "Tab: move · Enter: choose · Esc: back · PgUp/PgDn: scroll", 9).pack(side="right")

    def render_location(self):
        for widget in self.story_actions.winfo_children():
            widget.destroy()
        inside = self.state.location != "neighborhood"
        activity = self.activity
        self.location_title.config(text=f"{activity['number']} / {activity['name'].upper()}" if inside else "YOUR NEIGHBORHOOD")
        completed = sum(session.completed for session in self.sessions.values())
        self.header_status.config(text=f"{completed} OF 3 ERRANDS COMPLETE" if completed else "THREE PLACES. LITTLE ADVENTURES.")
        if inside:
            self.walk_button.pack_forget()
            self.back_button.pack(side="right")
            self.kicker.config(text=activity["kicker"])
            self.story_heading.config(text=activity["heading"])
            self.story_text.config(text=activity["done_story"] if self.state.completed else activity["story"])
            self.action_button = self.button(self.story_actions,
                                             activity["action"] if not self.state.completed else "Revisit the calculation →",
                                             self.open_challenge, True)
            self.action_button.pack()
        else:
            self.back_button.pack_forget()
            self.walk_button.pack(side="right")
            self.kicker.config(text="CHOOSE YOUR NEXT LITTLE ADVENTURE")
            self.story_heading.config(text="Welcome to the neighborhood.")
            self.story_text.config(text="Help at the counter, compare a grocery deal,\nor measure ingredients in the kitchen. Where to first?")
            self.destination_buttons = {}
            for key, destination in ACTIVITIES.items():
                label = destination["name"] + (" · Complete" if self.sessions[key].completed else " →")
                button = self.button(self.story_actions, label, lambda place=key: self.enter_location(place), key == "corner_store")
                button.pack(fill="x", pady=2)
                self.destination_buttons[key] = button
            self.action_button = self.destination_buttons["corner_store"]
        self.renderer.draw(self.state.location)

    def start_walk(self):
        try:
            self.walk = WalkView(self)
        except (OSError, ValueError, KeyError, StopIteration, tk.TclError):
            self.story_text.config(text="The walking map is unavailable. Choose a lesson directly.")

    def enter_store(self):
        self.enter_location("corner_store")

    def enter_location(self, location):
        if location not in self.sessions:
            raise ValueError("Choose a known destination.")
        if self.state.challenge_open:
            self.close_challenge()
        self.state = self.sessions[location]
        self.state.location = location
        self.render_location()
        self.action_button.focus_set()

    def back(self, event=None):
        if self.state.challenge_open:
            self.close_challenge()
        else:
            self.state.go_back()
            self.render_location()
            self.action_button.focus_set()
        return "break"

    def open_challenge(self):
        self.state.open_challenge()
        self.back_button.config(state="disabled")
        self.action_button.config(state="disabled")
        self.build_modal()

    def save_answer(self):
        if self.answer_entry is not None and self.answer_entry.winfo_exists():
            self.state.answer = self.answer_var.get()

    def close_challenge(self):
        self.save_answer()
        self.state.close_challenge()
        if self.modal:
            self.modal_host.grab_release()
            self.modal_host.destroy()
            self.modal = None
            self.modal_host = None
        self.answer_entry = None
        self.back_button.config(state="normal")
        if self.walk:
            self.state.go_back()
            self.render_location()
            self.walk.show()
            return
        self.render_location()
        self.action_button.focus_set()

    def modal_focus(self, reverse=False):
        controls = [control for control in self.modal_controls if str(control.cget("state")) != "disabled"]
        focused = self.root.focus_get()
        index = controls.index(focused) if focused in controls else (-1 if not reverse else 0)
        controls[(index + (-1 if reverse else 1)) % len(controls)].focus_set()
        return "break"

    def scroll_modal(self, event):
        if self.state.challenge_open:
            self.modal_canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
            return "break"

    def scroll_page(self, direction):
        if self.state.challenge_open:
            self.modal_canvas.yview_scroll(direction, "pages")
            return "break"

    def resize_modal(self, event):
        if event.widget == self.root and self.modal_host:
            self.fit_modal()

    def fit_modal(self):
        self.modal_host.place_configure(height=min(
            730, self.root.winfo_height()-80, self.modal.winfo_reqheight()+6))

    def reveal_control(self, event):
        # Keyboard focus must remain visible even when the hint panel is long.
        self.root.update_idletasks()
        top = event.widget.winfo_rooty() - self.modal.winfo_rooty()
        bottom = top + event.widget.winfo_height()
        visible_top = self.modal_canvas.canvasy(0)
        height = self.modal_canvas.winfo_height()
        full_height = max(1, self.modal.winfo_reqheight())
        if top < visible_top:
            self.modal_canvas.yview_moveto(max(0, top-10) / full_height)
        elif bottom > visible_top + height:
            self.modal_canvas.yview_moveto((bottom-height+10) / full_height)

    def build_modal(self):
        if self.modal:
            self.modal_host.grab_release()
            self.modal_host.destroy()
        self.answer_entry = None
        # A frame overlay keeps the location visible and avoids another window.
        self.modal_host = tk.Frame(self.root, bg=PARCHMENT,
                                   highlightbackground=BORDER, highlightthickness=3)
        self.modal_host.place(relx=.5, rely=.5, anchor="center", width=710,
                              height=min(730, self.root.winfo_height()-80))
        self.modal_canvas = tk.Canvas(self.modal_host, bg=PARCHMENT, highlightthickness=0)
        scroll = tk.Scrollbar(self.modal_host, orient="vertical", command=self.modal_canvas.yview)
        scroll.pack(side="right", fill="y")
        self.modal_canvas.pack(side="left", fill="both", expand=True)
        self.modal_canvas.config(yscrollcommand=scroll.set)
        self.modal = tk.Frame(self.modal_canvas, bg=PARCHMENT, padx=24, pady=20)
        window = self.modal_canvas.create_window(0, 0, window=self.modal, anchor="nw")
        self.modal.bind("<Configure>", lambda event: self.modal_canvas.configure(
            scrollregion=self.modal_canvas.bbox("all")))
        self.modal_canvas.bind("<Configure>", lambda event: self.modal_canvas.itemconfigure(window, width=event.width))
        self.modal_controls = []
        top = tk.Frame(self.modal, bg=PARCHMENT)
        top.pack(fill="x")
        self.label(top, self.activity["name"].upper() + "  /  LITTLE ADVENTURE", 10, True).pack(side="left")
        close = self.button(top, "Close ×", self.close_challenge)
        close.pack(side="right")
        self.modal_controls.append(close)
        title = self.activity["success_title"] if self.state.completed else self.activity["title"]
        tk.Label(self.modal, text=title, bg=PARCHMENT, fg=INK,
                 font=("Georgia", 22, "bold"), wraplength=610, justify="left", anchor="w").pack(fill="x", pady=(12, 8))
        self.label(self.modal, self.activity["intro"], 12, wraplength=610, justify="left",
                   anchor="w").pack(fill="x", pady=(0, 14))
        items = tk.Frame(self.modal, bg=SAND, padx=16, pady=12)
        items.pack(fill="x")
        for name, value in self.activity["cards"]:
            block = tk.Frame(items, bg=SAND)
            block.pack(side="left", expand=True, fill="x", padx=10)
            self.label(block, name, 12, True, bg=SAND).pack(anchor="w")
            self.label(block, value, 21 if self.state.activity_id == "grocery" else 25, True, bg=SAND).pack(anchor="w")
        if self.state.completed:
            self.build_success()
        else:
            self.build_answer()
        # Grab blocks pointer access to the scene; Tab is trapped explicitly.
        self.modal_host.grab_set()
        for control in self.modal_controls:
            control.bind("<FocusIn>", self.reveal_control)
            control.bind("<Tab>", lambda event: self.modal_focus())
            control.bind("<Shift-Tab>", lambda event: self.modal_focus(True))
            control.bind("<ISO_Left_Tab>", lambda event: self.modal_focus(True))
            if isinstance(control, tk.Button):
                control.bind("<Return>", lambda event, button=control: button.invoke())
        if self.answer_entry:
            self.answer_entry.focus_set()
        else:
            self.modal_controls[-1].focus_set()
        self.root.update_idletasks()
        self.fit_modal()

    def build_answer(self):
        self.label(self.modal, self.activity["question"], 13, True, wraplength=610, justify="left",
                   anchor="w").pack(fill="x", pady=(15, 6))
        if self.state.activity_id == "grocery":
            self.build_bag_choices()
        row = tk.Frame(self.modal, bg=PARCHMENT)
        row.pack(fill="x")
        self.label(row, self.activity["input_label"], 12).pack(side="left", padx=(0, 10))
        self.answer_var.set(self.state.answer)
        self.answer_entry = tk.Entry(row, textvariable=self.answer_var, font=("Segoe UI", 18),
                                      width=14, bg="#FFFCF6", fg=INK, insertbackground=INK,
                                      relief="flat", highlightthickness=2,
                                      highlightbackground=BORDER, highlightcolor="#28657D")
        self.answer_entry.pack(side="left", ipady=7)
        self.answer_entry.bind("<Return>", lambda event: self.submit())
        self.modal_controls.append(self.answer_entry)
        check = self.button(row, "Check answer", self.submit, True)
        check.pack(side="right")
        self.modal_controls.append(check)
        self.label(self.modal, self.activity["input_help"], 10, wraplength=610, justify="left",
                   anchor="w").pack(fill="x", pady=(7, 8))
        if self.state.feedback:
            status_title = "CHECK THE FORMAT" if self.state.status == "format" else "LET'S TRY ANOTHER WAY"
            self.message_box(status_title, self.state.feedback)
        actions = tk.Frame(self.modal, bg=PARCHMENT)
        actions.pack(fill="x", pady=(8, 4))
        hint = self.button(actions, "Show a hint" if not self.state.hint_level else "Next hint", self.hint)
        hint.pack(side="left")
        hints = self.activity["hints"]
        if self.state.hint_level == len(hints):
            hint.config(text="All hints shown", state="disabled", takefocus=False)
        else:
            self.modal_controls.append(hint)
        aid_name = {"corner_store": "tens & ones", "grocery": "price breakdown", "kitchen": "measuring tools"}[self.state.activity_id]
        aid = self.button(actions, ("Hide " if self.state.show_aid else "Show ") + aid_name, self.toggle_aid)
        aid.pack(side="right")
        self.modal_controls.append(aid)
        if self.state.activity_id == "corner_store":
            coin_toggle = self.button(self.modal, "Put coins away" if self.state.show_coins else "Work it out with coins", self.toggle_coins)
            coin_toggle.pack(anchor="w", pady=(6, 0))
            self.modal_controls.append(coin_toggle)
            if self.state.show_coins:
                self.build_coin_tray()
        if self.state.hint_level:
            self.message_box(f"HINT {self.state.hint_level} OF {len(hints)}", hints[self.state.hint_level-1])
        if self.state.show_aid:
            self.build_aid()

    def build_bag_choices(self):
        row = tk.Frame(self.modal, bg=PARCHMENT)
        row.pack(fill="x", pady=(0, 8))
        self.bag_buttons = {}
        for key, text in (("small", "8 oz bag"), ("large", "16 oz bag")):
            button = self.button(row, text, lambda bag=key: self.choose_bag(bag))
            button.pack(side="left", padx=(0, 12))
            self.bag_buttons[key] = button
            self.modal_controls.append(button)
        self.bag_selection = self.label(self.modal, "", 11, True, anchor="w")
        self.bag_selection.pack(fill="x", pady=(0, 8))
        self.update_bag_choice()

    def choose_bag(self, bag):
        self.state.choice = bag
        self.update_bag_choice()

    def update_bag_choice(self):
        labels = {"small": "8 oz bag", "large": "16 oz bag"}
        for key, button in self.bag_buttons.items():
            button.config(text=("Selected: " if self.state.choice == key else "Choose ") + labels[key])
        self.bag_selection.config(text="Your choice: " + labels[self.state.choice] if self.state.choice else "Choose a bag to compare its unit price.")

    def build_measurement_aid(self):
        self.message_box("U.S. CUSTOMARY KITCHEN MEASURES", "1 cup = 16 tablespoons (tbsp).\n1 tablespoon = 3 teaspoons (tsp).\nA conversion factor is a ratio of equal amounts, so it equals 1.")
        tools = tk.Canvas(self.modal, height=130, bg=PARCHMENT, highlightthickness=0)
        tools.pack(fill="x", pady=(10, 0))
        tools.create_rectangle(25, 12, 90, 85, outline=BORDER, width=2)
        tools.create_rectangle(27, 67, 88, 83, fill="#E8B54B", outline="")
        tools.create_line(90, 25, 108, 25, 108, 60, 90, 60, fill=BORDER, width=3)
        tools.create_text(65, 105, text="1/4 cup", fill=INK, font=("Segoe UI", 12, "bold"))
        for x, name, size in ((230, "Tablespoon", 22), (430, "Teaspoon", 15)):
            tools.create_oval(x-size, 35-size, x+size, 35+size, fill="#92958C", outline=BORDER, width=2)
            tools.create_rectangle(x-4, 35+size, x+4, 88, fill="#92958C", outline=BORDER)
            tools.create_text(x, 105, text=name, fill=INK, font=("Segoe UI", 12, "bold"))
        self.label(self.modal, "Follow the units. Matching units cancel (shown with a line).", 10,
                   wraplength=610, anchor="w").pack(fill="x", pady=(8, 0))
        chain = tk.Canvas(self.modal, height=100, bg=PARCHMENT, highlightthickness=0)
        chain.pack(fill="x")
        # Unit cancellation is shown with strokes as well as explained in words.
        for x, y, text in ((65, 43, "1/4 cup"), (149, 43, "×"), (245, 25, "16 tbsp"),
                           (245, 64, "1 cup"), (340, 43, "×"), (435, 25, "3 tsp"),
                           (435, 64, "1 tbsp"), (555, 43, "= ? tsp")):
            chain.create_text(x, y, text=text, fill=INK, font=("Segoe UI", 14))
        chain.create_line(195, 44, 295, 44, fill=BORDER, width=2)
        chain.create_line(385, 44, 485, 44, fill=BORDER, width=2)
        for x1, y1, x2, y2 in ((73, 49, 99, 34), (239, 72, 270, 56),
                                (237, 34, 280, 17), (427, 73, 469, 55)):
            chain.create_line(x1, y1, x2, y2, fill=INK, width=2)

    def build_coin_tray(self):
        tray = tk.Frame(self.modal, bg=SAND, padx=12, pady=12)
        tray.pack(fill="x", pady=(8, 0))
        self.label(tray, "COIN TRAY · U.S. COINS", 10, True, bg=SAND).pack(anchor="w")
        self.label(tray, "Add coins to build an amount. Different combinations can have the same value.",
                   10, bg=SAND, wraplength=580, justify="left").pack(anchor="w", pady=(4, 8))
        coins = tk.Frame(tray, bg=SAND)
        coins.pack(fill="x")
        self.coin_count_labels = {}
        self.coin_remove_buttons = {}
        self.coin_add_buttons = {}
        for column, (value, name) in enumerate(COINS):
            card = tk.Frame(coins, bg=SAND)
            card.grid(row=0, column=column, sticky="nsew", padx=3)
            coins.columnconfigure(column, weight=1)
            self.label(card, name, 11, True, bg=SAND).pack()
            icon = tk.Canvas(card, width=60, height=56, bg=SAND, highlightthickness=0)
            icon.pack()
            icon.create_oval(7, 4, 53, 50, fill="#AD7848" if value == 1 else "#D5D6D0", outline=BORDER, width=2)
            icon.create_text(30, 27, text=f"{value}¢", fill=INK, font=("Segoe UI", 12, "bold"))
            count = self.label(card, "", 10, bg=SAND)
            count.pack(pady=(0, 4))
            self.coin_count_labels[value] = count
            add = self.button(card, f"Add {value}¢", lambda coin=value: self.change_coin(coin, 1))
            add.pack(fill="x")
            remove = self.button(card, f"Remove {value}¢", lambda coin=value: self.change_coin(coin, -1))
            remove.pack(fill="x", pady=(4, 0))
            self.coin_add_buttons[value] = add
            self.coin_remove_buttons[value] = remove
            self.modal_controls.extend((add, remove))
        self.coin_total_label = self.label(tray, "", 13, True, bg=SAND)
        self.coin_total_label.pack(anchor="w", pady=(12, 7))
        actions = tk.Frame(tray, bg=SAND)
        actions.pack(fill="x")
        clear = self.button(actions, "Clear tray", self.clear_coins)
        clear.pack(side="left")
        use = self.button(actions, "Use this amount", self.use_coins, True)
        use.pack(side="right")
        self.modal_controls.extend((clear, use))
        self.label(tray, "Then choose Check answer when you are ready.", 10, bg=SAND).pack(anchor="w", pady=(7, 0))
        self.refresh_coin_tray()

    def refresh_coin_tray(self):
        for value, count in self.state.coin_counts.items():
            self.coin_count_labels[value].config(text=f"{count} in tray")
            self.coin_remove_buttons[value].config(state="normal" if count else "disabled")
        total = self.state.coin_total
        self.coin_total_label.config(text=f"In your tray: {total}¢ = {format_money(total)}")

    def change_coin(self, value, change):
        self.state.change_coin(value, change)
        self.refresh_coin_tray()
        if not self.state.coin_counts[value]:
            self.coin_add_buttons[value].focus_set()

    def clear_coins(self):
        self.state.clear_coins()
        self.refresh_coin_tray()

    def use_coins(self):
        self.state.use_coin_total()
        self.build_modal()

    def toggle_coins(self):
        self.save_answer()
        self.state.show_coins = not self.state.show_coins
        self.build_modal()
        if self.state.show_coins:
            self.coin_add_buttons[1].focus_set()

    def message_box(self, heading, text):
        box = tk.Frame(self.modal, bg="#E4D6B5", padx=12, pady=9)
        box.pack(fill="x", pady=(6, 0))
        self.label(box, heading, 9, True, bg=SAND, anchor="w").pack(fill="x")
        self.label(box, text, 11, bg=SAND, wraplength=590, justify="left",
                   anchor="w").pack(fill="x", pady=(3, 0))

    def build_aid(self):
        if self.state.activity_id == "kitchen":
            self.build_measurement_aid()
            return
        if self.state.activity_id == "grocery":
            self.message_box("COMPARE THE SAME UNIT", "Price per ounce = price paid ÷ package ounces.\n8 oz bag: 400 cents ÷ 8 oz.\n16 oz bag: (600 cents − coupon discount) ÷ 16 oz.\n20% = twice 10%. Apply it only to the larger bag.")
            return
        self.label(self.modal, "Each long bar is 10 cents. Each small square is 1 cent.", 10,
                   anchor="w").pack(fill="x", pady=(9, 2))
        aid = tk.Canvas(self.modal, height=65, bg=PARCHMENT, highlightthickness=0)
        aid.pack(fill="x")
        for row, snack in enumerate(SNACKS):
            y = row*31+5
            aid.create_text(20, y+8, text=f"{snack.cents}¢", fill=INK, font=("Segoe UI", 11, "bold"))
            for i in range(snack.cents//10):
                aid.create_rectangle(53+i*24, y, 71+i*24, y+14, fill="#28657D", outline=BORDER)
            for i in range(snack.cents%10):
                aid.create_rectangle(283+i*18, y, 293+i*18, y+10, fill="#D98040", outline=BORDER)

    def build_success(self):
        self.message_box("COMPLETE · " + self.activity["success_label"], self.state.feedback)
        name, explanation, terms = self.activity["strategies"][self.state.strategy]
        self.message_box(name.upper(), explanation)
        actions = tk.Frame(self.modal, bg=PARCHMENT)
        actions.pack(fill="x", pady=(18, 0))
        another = self.button(actions, "See another way (optional)", self.alternate)
        another.pack(side="left")
        done = self.button(actions, "Continue →", self.close_challenge, True)
        done.pack(side="right")
        self.modal_controls.extend((another, done))

    def submit(self):
        self.state.submit(self.answer_var.get())
        self.build_modal()

    def hint(self):
        self.save_answer()
        self.state.next_hint()
        self.build_modal()

    def toggle_aid(self):
        self.save_answer()
        self.state.show_aid = not self.state.show_aid
        self.build_modal()

    def alternate(self):
        self.state.next_strategy()
        self.build_modal()


def main():
    root = tk.Tk()
    game = Game(root)
    for warning in game.renderer.asset_warnings:
        print(f"Artwork fallback: {warning}")
    root.mainloop()


if __name__ == "__main__":
    main()
