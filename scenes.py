"""Replaceable scene illustration. No gameplay state is stored in image pixels.

Optional owner artwork: assets/scenes/{neighborhood,corner_store,grocery,kitchen}.png,
480 x 320 PNG. Until then, draw simple original shapes from the GDD palette.
"""

from pathlib import Path
import tkinter as tk


ASSET_DIR = Path(__file__).parent / "assets" / "scenes"


class SceneRenderer:
    def __init__(self, canvas):
        self.canvas = canvas
        self.images = {}
        self.display_image = None
        self.asset_warnings = []
        for name in ("neighborhood", "corner_store", "grocery", "kitchen"):
            path = ASSET_DIR / f"{name}.png"
            if path.exists():
                try:
                    image = tk.PhotoImage(file=str(path))
                    if (image.width(), image.height()) != (480, 320):
                        raise ValueError("expected 480 x 320 pixels")
                    self.images[name] = image
                except (tk.TclError, ValueError) as error:
                    self.asset_warnings.append(f"{path.name}: {error}")

    def draw(self, location):
        c = self.canvas
        c.delete("all")
        width, height = max(c.winfo_width(), 1), max(c.winfo_height(), 1)
        c.configure(bg="#78B64B" if location == "neighborhood" else "#E4D6B5")
        if location in self.images:
            # Integer scaling preserves pixel edges; center with letterboxing.
            factor = max(1, int(min(width / 480, height / 320)))
            self.display_image = self.images[location].zoom(factor)
            c.create_image(width / 2, height / 2, image=self.display_image)
            return
        scenes = {"neighborhood": self.neighborhood, "corner_store": self.store,
                  "grocery": self.grocery, "kitchen": self.kitchen}
        scenes[location]()
        scale = min(width / 480, height / 320)
        c.scale("all", 0, 0, scale, scale)
        c.move("all", (width - 480 * scale) / 2, (height - 320 * scale) / 2)
        for item in c.find_withtag("scene_text"):
            size = int(c.itemcget(item, "width"))  # logical font size stored in width
            c.itemconfigure(item, width=0, font=("Georgia", -max(9, int(size * scale)), "bold"))

    def rect(self, x, y, w, h, color, outline=""):
        return self.canvas.create_rectangle(x, y, x+w, y+h, fill=color, outline=outline)

    def label(self, x, y, text, size=10, color="#FFF1D5"):
        self.canvas.create_text(x, y, text=text, fill=color, font=("Georgia", size, "bold"),
                                tags="scene_text", width=size)

    def tree(self, x, y, size=1):
        c = self.canvas
        self.rect(x-4*size, y, 8*size, 32*size, "#563B30")
        c.create_oval(x-28*size, y-40*size, x+30*size, y+13*size, fill="#24563B", outline="")
        c.create_oval(x-28*size, y-43*size, x+21*size, y+4*size, fill="#478C45", outline="")
        c.create_oval(x-20*size, y-38*size, x+9*size, y-12*size, fill="#78B64B", outline="")

    def neighborhood(self):
        c = self.canvas
        self.rect(0, 0, 480, 320, "#78B64B")
        self.rect(0, 245, 480, 38, "#BD9866")
        self.rect(0, 245, 480, 4, "#D9BF91")
        for x, top in ((90, 208), (240, 150), (390, 208)):
            self.rect(x-12, top, 24, 245-top, "#BD9866")
        self.rect(222, 280, 36, 40, "#BD9866")
        for x, y, size in ((18, 50, .8), (465, 60, .9), (150, 58, .65), (325, 65, .65),
                           (24, 300, .7), (160, 303, .65), (322, 306, .75), (452, 295, .8)):
            self.tree(x, y, size)
        self.building(32, 130, 116, 83, "01 CORNER STORE", "#B74732", "shop")
        self.building(190, 63, 100, 93, "03 THE KITCHEN", "#28657D", "home")
        self.building(332, 130, 116, 83, "02 GROCERY RUN", "#24563B", "market")
        # A small green connects the buildings; no movement/collision is implied.
        self.rect(192, 185, 97, 43, "#B1CF68")
        c.create_oval(221, 192, 258, 224, fill="#92958C", outline="#563B30")
        c.create_oval(226, 196, 253, 218, fill="#438DAD", outline="")
        self.rect(159, 217, 29, 6, "#AD7848")
        self.rect(161, 223, 3, 9, "#563B30")
        self.rect(182, 223, 3, 9, "#563B30")
        for x, y in ((65, 236), (122, 224), (300, 211), (421, 230), (284, 293)):
            self.rect(x, y, 2, 6, "#24563B")
            c.create_oval(x-2, y-3, x+4, y+2, fill="#FFF1D5", outline="")

    def building(self, x, y, width, height, title, roof, kind):
        c = self.canvas
        self.rect(x+5, y+6, width, height, "#563B30")
        self.rect(x, y, width, height, "#E4D6B5")
        c.create_polygon(x-8, y+3, x+9, y-30, x+width-9, y-30, x+width+8, y+3,
                         fill=roof, outline="#563B30")
        for offset in (9, 19):
            c.create_line(x+8, y-offset, x+width-8, y-offset, fill="#594638")
        self.rect(x+5, y+7, width-10, 19, "#24563B" if kind != "market" else "#194454")
        self.label(x+width/2, y+17, title, 8)
        self.rect(x+width/2-10, y+38, 23, height-38, "#563B30")
        self.rect(x+width/2-7, y+42, 17, 24, "#438DAD")
        for wx in (x+10, x+width-33):
            self.rect(wx, y+43, 23, 22, "#194454")
            self.rect(wx+3, y+46, 17, 16, "#438DAD")
        self.rect(x+width/2-14, y+height, 32, 5, "#92958C")
        if kind == "home":
            self.rect(x+width-24, y-42, 10, 24, "#B74732")
            for wx in (x+9, x+width-34):
                self.rect(wx, y+68, 26, 9, "#AD7848")
                c.create_oval(wx+3, y+62, wx+19, y+72, fill="#478C45", outline="")
        else:
            for i in range(8):
                self.rect(x+i*width/8, y+28, width/8, 11, roof if i % 2 else "#FFF1D5")
            if kind == "market":
                for px in (x+3, x+width-28):
                    self.rect(px, y+height-15, 25, 17, "#AD7848")
                    for j in range(3):
                        c.create_oval(px+3+j*6, y+height-19, px+10+j*6, y+height-12,
                                      fill="#D98040" if j % 2 else "#478C45", outline="")

    def store(self):
        c = self.canvas
        self.rect(0, 0, 480, 320, "#D9BF91")
        for y in range(104, 320, 24):
            c.create_line(0, y, 480, y, fill="#BD9866")
            for x in range((y // 24 % 2) * 24, 480, 48):
                c.create_line(x, y, x, y+24, fill="#BD9866")
        self.rect(0, 0, 480, 103, "#E4D6B5")
        self.rect(0, 96, 480, 10, "#563B30")
        self.rect(176, 19, 137, 36, "#24563B")
        self.label(244, 37, "THE CORNER STORE", 10)
        for sx in (22, 340):
            self.rect(sx, 24, 115, 139, "#563B30")
            self.rect(sx+5, 28, 105, 129, "#AD7848")
            for y in (55, 96, 137):
                for i, color in enumerate(("#B74732", "#E8B54B", "#28657D", "#478C45")):
                    self.rect(sx+13+i*25, y-20, 16, 22, color)
                    self.rect(sx+16+i*25, y-13, 10, 7, "#FFF1D5")
                self.rect(sx+4, y+3, 107, 6, "#563B30")
        # A temporary merchant silhouette, not a committed character design.
        c.create_oval(224, 82, 252, 111, fill="#856344", outline="")
        c.create_oval(224, 79, 252, 92, fill="#563B30", outline="")
        self.rect(219, 109, 38, 37, "#28657D")
        self.rect(183, 143, 139, 18, "#D9BF91")
        self.rect(183, 161, 139, 53, "#AD7848")
        self.rect(190, 169, 125, 36, "#856344")
        self.rect(278, 125, 28, 20, "#292D30")
        self.rect(281, 128, 22, 10, "#B1CF68")
        # Snack props and labels stay separate from answer validation.
        c.create_oval(198, 132, 213, 145, fill="#D9BF91", outline="#856344")
        c.create_oval(232, 132, 246, 145, fill="#B74732", outline="")
        self.rect(239, 128, 2, 5, "#563B30")
        self.rect(189, 217, 126, 17, "#FFF1D5")
        self.label(252, 226, "BISCUIT 87¢  ·  APPLE 46¢", 7, "#292D30")
        self.rect(190, 279, 114, 41, "#24563B")
        self.rect(195, 285, 104, 30, "#478C45")
        self.label(247, 299, "WELCOME", 10)

    def grocery(self):
        c = self.canvas
        self.rect(0, 0, 480, 320, "#D9BF91")
        for y in range(110, 320, 30):
            c.create_line(0, y, 480, y, fill="#BD9866")
        self.rect(0, 0, 480, 110, "#E4D6B5")
        self.rect(0, 100, 480, 10, "#24563B")
        self.rect(145, 17, 190, 36, "#24563B")
        self.label(240, 35, "GROCERY RUN", 15)
        for x in (20, 355):
            self.rect(x, 43, 105, 120, "#563B30")
            self.rect(x+5, 48, 95, 110, "#AD7848")
            for y in (67, 106, 143):
                for i in range(4):
                    self.rect(x+12+i*22, y-8, 14, 20, "#E4D6B5")
                    self.rect(x+14+i*22, y-3, 10, 7, "#478C45" if i % 2 else "#B74732")
                self.rect(x+5, y+13, 95, 5, "#563B30")
        for x, color in ((28, "#478C45"), (350, "#D98040")):
            self.rect(x, 218, 100, 55, "#AD7848")
            self.rect(x+4, 208, 92, 23, "#856344")
            for row in range(2):
                for i in range(6):
                    px, py = x+9+i*14, 206+row*12
                    c.create_oval(px, py, px+13, py+13, fill=color, outline="#563B30")
            self.rect(x+8, 237, 83, 21, "#FFF1D5")
            self.label(x+50, 248, "FRESH PRODUCE", 8, "#292D30")
        self.rect(169, 153, 145, 74, "#AD7848")
        self.rect(162, 144, 159, 14, "#563B30")
        for x, w, h in ((187, 34, 43), (252, 44, 60)):
            self.rect(x, 144-h, w, h, "#D9BF91", "#563B30")
            self.rect(x+3, 147-h, w-6, 6, "#478C45")
            self.label(x+w/2, 144-h/2, "OATS", 8, "#292D30")
        self.rect(172, 173, 137, 31, "#FFF1D5")
        self.label(240, 189, "COMPARE & SAVE", 10, "#292D30")
        self.rect(195, 283, 91, 37, "#24563B")
        self.label(241, 301, "MARKET", 11)

    def kitchen(self):
        c = self.canvas
        self.rect(0, 0, 480, 320, "#D9BF91")
        for y in range(140, 320, 24):
            c.create_line(0, y, 480, y, fill="#BD9866")
        self.rect(0, 0, 480, 140, "#E4D6B5")
        self.rect(0, 135, 480, 8, "#563B30")
        for x in (20, 100, 320, 400):
            self.rect(x, 18, 61, 75, "#AD7848", "#563B30")
            self.rect(x+6, 24, 49, 58, "#D9BF91", "#856344")
            self.rect(x+48, 47, 3, 10, "#563B30")
        self.rect(185, 13, 110, 78, "#563B30")
        self.rect(191, 19, 98, 66, "#438DAD")
        c.create_oval(233, 25, 251, 43, fill="#FFF1D5", outline="")
        c.create_polygon(191, 76, 217, 49, 241, 70, 264, 46, 289, 72, 289, 85, 191, 85,
                         fill="#478C45", outline="")
        c.create_line(240, 19, 240, 85, fill="#FFF1D5", width=3)
        self.rect(20, 103, 440, 24, "#92958C")
        self.rect(20, 127, 440, 53, "#AD7848")
        for x in (27, 104, 320, 397):
            self.rect(x, 135, 56, 36, "#D9BF91", "#856344")
        self.rect(193, 102, 99, 14, "#292D30")
        for x in (214, 266):
            c.create_oval(x-10, 103, x+10, 113, outline="#92958C", width=2)
        self.rect(194, 127, 97, 52, "#292D30")
        self.rect(202, 139, 81, 29, "#194454")
        self.rect(117, 218, 247, 76, "#856344")
        self.rect(110, 206, 261, 18, "#AD7848")
        # Measuring tools and lemon juice are independent of conversion data.
        self.rect(138, 174, 26, 31, "#FFF1D5", "#563B30")
        self.rect(140, 195, 22, 8, "#E8B54B")
        c.create_line(164, 181, 173, 181, 173, 199, 164, 199, fill="#563B30", width=2)
        for x, size in ((201, 7), (228, 5)):
            c.create_oval(x-size, 181-size, x+size, 181+size, fill="#92958C", outline="#563B30")
            c.create_line(x, 186, x, 204, fill="#92958C", width=4)
        c.create_oval(277, 178, 305, 198, fill="#E8B54B", outline="#856344")
        self.rect(307, 179, 38, 25, "#FFF1D5", "#563B30")
        self.label(326, 191, "RECIPE", 7, "#292D30")
        self.rect(157, 240, 166, 27, "#FFF1D5")
        self.label(240, 254, "THE KITCHEN", 12, "#292D30")
