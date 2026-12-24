"""Optional walk window. The main game owns the lesson and its draft."""
import tkinter as tk

from neighborhood import ASSETS, Walk


class WalkView:
    def __init__(self, game):
        self.game = game
        self.world = Walk()
        self.step = 0
        self.timer = None
        self.images = {}
        for place in self.world.maps:
            image = tk.PhotoImage(file=str(ASSETS / "scenes" / f"{place}.png"))
            self.images[place] = image if place == "neighborhood" else image.zoom(2)
        self.frames = {}
        for direction in ("up", "down", "left", "right"):
            for pose in ("idle", "walk-a", "walk-b"):
                key = f"{direction}-{pose}"
                image = self.load_frame("malik", key)
                self.frames[key] = (image.subsample(2), image)
        self.host = self.load_frame(self.world.resident["artId"], self.world.host["facing"] + "-idle")

        win = self.window = tk.Toplevel(game.root, bg="#24563B")
        win.transient(game.root)
        win.title("Know Your Place · A walk to Tami’s")
        win.protocol("WM_DELETE_WINDOW", self.close)
        self.message = game.label(win, "", 12, True, bg="#24563B", fg="#FFF1D5")
        self.message.pack(pady=7)
        bar = tk.Frame(win, bg="#FFF1D5")
        bar.pack(side="bottom", fill="x")
        self.direct = game.button(bar, "Visit kitchen", self.visit, True)
        self.direct.pack(side="left")
        self.talk = game.button(bar, "Talk to Tami", self.greet)
        self.leave = game.button(bar, "Go outside", self.outside)
        game.button(bar, "End walk", self.close).pack(side="right")
        game.label(bar, "Arrows / WASD · E to interact", 10).pack(side="right", padx=8)
        self.canvas = tk.Canvas(win, width=960, height=640, highlightthickness=0)
        self.canvas.pack()
        win.bind("<KeyPress>", self.key)
        win.bind("<Escape>", self.back)
        self.show()

    def load_frame(self, character, key):
        path = ASSETS / "characters" / character / "sprites" / "frames"
        return tk.PhotoImage(file=str(path / f"{key}.png"))

    def show(self):
        self.window.deiconify()
        self.window.grab_set()
        self.canvas.focus_set()
        w = self.world
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor="nw", image=self.images[w.location])
        if w.location == "neighborhood":
            self.direct.config(text="Visit kitchen", command=self.visit)
            self.talk.pack_forget()
            self.leave.pack_forget()
            self.marker(w.door["approach"], w.door["name"])
        else:
            self.direct.config(text=w.station["name"], command=self.lesson)
            self.talk.pack(side="left")
            self.leave.pack(side="left")
            self.marker(w.station["approach"], "Measure")
            self.marker(w.data["exit"]["approach"], "Exit", offset=16)
            x, y = w.host["feet"]
            self.canvas.create_image(2*x, 2*y+4, anchor="s", image=self.host)
        self.draw()

    def marker(self, point, label, offset=-45):
        scale = 1 if self.world.location == "neighborhood" else 2
        x, y = (v * scale for v in point)
        self.canvas.create_oval(x-7, y-7, x+7, y+7, fill="#FFD670", outline="#594638", width=2)
        width = 6 * len(label) + 8
        self.canvas.create_rectangle(x-width, y+offset-12, x+width, y+offset+12, fill="#24563B")
        self.canvas.create_text(x, y+offset, text=label, fill="#FFF1D5", font=("Segoe UI", 11, "bold"))

    def draw(self, pose="idle"):
        w = self.world
        scale = 1 if w.location == "neighborhood" else 2
        x, y = w.position
        self.canvas.delete("player")
        self.canvas.create_image(x*scale, (y+2)*scale, anchor="s", tags="player",
                                 image=self.frames[f"{w.facing}-{pose}"][scale-1])
        action = w.interaction()
        guide = "Follow the path northeast to Tami’s kitchen." if scale == 1 else "Meet Tami or head to the measuring counter."
        self.message.config(text=f"E · {action}" if action else guide)

    def key(self, event):
        key = event.keysym.lower()
        if key == "e":
            action = self.world.interaction()
            if action:
                {"Enter kitchen": self.visit, "Go outside": self.outside,
                 "Talk to Tami": self.greet, self.world.station["name"]: self.lesson}[action]()
            return "break"
        for keys, delta in [(("up", "w"), (0, -6)), (("down", "s"), (0, 6)),
                            (("left", "a"), (-6, 0)), (("right", "d"), (6, 0))]:
            if key in keys:
                self.stop_step()
                if self.world.move(*delta):
                    self.step += 1
                    self.draw("walk-a" if self.step % 2 else "walk-b")
                    self.timer = self.window.after(140, self.idle)
                else:
                    self.draw()
                return "break"

    def idle(self):
        self.timer = None
        self.draw()

    def stop_step(self):
        if self.timer is not None:
            self.window.after_cancel(self.timer)
            self.timer = None

    def greet(self):
        self.stop_step()
        self.draw()
        self.message.config(text="Tami · " + self.world.resident["greeting"])

    def visit(self):
        self.stop_step()
        self.world.enter("kitchen", accessible=True)
        self.show()

    def outside(self):
        self.stop_step()
        self.world.exit(accessible=True)
        self.show()

    def lesson(self):
        self.stop_step()
        self.window.grab_release()
        self.window.withdraw()
        self.game.enter_location("kitchen")
        self.game.open_challenge()

    def back(self, event):
        if self.world.location == "kitchen":
            self.outside()
        else:
            self.close()
        return "break"

    def close(self):
        self.stop_step()
        self.window.destroy()
        self.game.walk = None
        self.game.walk_button.focus_set()
