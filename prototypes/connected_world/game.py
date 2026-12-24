"""Standalone navigation and random-math prototype; run python game.py.

Uses copied owner-approved art. This is not a patch to the existing repository.
One generated grade-level challenge per destination, not all station activities.
"""
import json
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from world_model import World, ASSETS
from challenge_generator import LOCATIONS, frac

REG=json.loads((ASSETS/"characters/registry.json").read_text())
RESIDENTS={r["home"]:r for r in REG["residents"]}
TITLES={loc: {"corner_store":"Corner Store","grocery":"Grocery Run","kitchen":"Tami's Kitchen",
    "music_studio":"Jade's Music Studio","fishing_pier":"Darnell's Fishing Pier","garden_sewing":"Lena's Garden & Sewing"}[loc] for loc in LOCATIONS}

class Game:
    def __init__(self,root):
        self.root=root;self.world=World();self.dialog=None
        root.title("Know Your Place — neighborhood navigation prototype")
        root.configure(bg="#f3e4c9")
        self.large=root.winfo_screenwidth()>=1320 and root.winfo_screenheight()>=790
        self.width,self.height=(960,640) if self.large else (480,320)
        self.images={};self.sprites={};self.frame=0
        self.layout=ttk.Frame(root,padding=8);self.layout.pack(fill="both",expand=True)
        self.title=ttk.Label(self.layout,text="Neighborhood Commons",font=("Arial",17,"bold"));self.title.pack(anchor="w")
        b=ttk.Frame(self.layout);b.pack(fill="both",expand=True,pady=(6,0))
        self.canvas=tk.Canvas(b,width=self.width,height=self.height,highlightthickness=2,highlightbackground="#5f4634",bg="#d6bf8e")
        self.canvas.pack(side="left",anchor="n")
        self.panel=ttk.Frame(b,padding=(12,0,0,0));self.panel.pack(side="left",fill="y")
        ttk.Label(self.panel,text="Grade level",font=("Arial",12,"bold")).pack(anchor="w")
        self.grade=tk.StringVar(value="3")
        self.selector=ttk.Combobox(self.panel,textvariable=self.grade,values=tuple(str(i) for i in range(3,9)),width=10,state="readonly")
        self.selector.pack(anchor="w",pady=(4,10))
        self.selector.bind("<<ComboboxSelected>>",self.change_grade)
        self.greeting=ttk.Label(self.panel,wraplength=240,justify="left");self.greeting.pack(fill="x",pady=(0,10))
        self.interact_button=ttk.Button(self.panel,text="Interact (E)",command=self.interact);self.interact_button.pack(fill="x",pady=3)
        self.near_label=ttk.Label(self.panel,wraplength=240,justify="left");self.near_label.pack(fill="x",pady=(0,5))
        self.buttons=ttk.Frame(self.panel);self.buttons.pack(fill="x")
        self.status=ttk.Label(self.panel,wraplength=240,justify="left");self.status.pack(fill="x",pady=10)
        ttk.Label(self.panel,text="Move: arrow keys / WASD\nE: enter, interact or leave\nDirect visit buttons are accessible alternatives.",wraplength=240,justify="left").pack(anchor="w",pady=3)
        self.canvas.bind("<Button-1>",lambda e:self.canvas.focus_set())
        for k,d in {"Up":(0,-4),"Down":(0,4),"Left":(-4,0),"Right":(4,0),"w":(0,-4),"s":(0,4),"a":(-4,0),"d":(4,0)}.items():
            root.bind(f"<KeyPress-{k}>",lambda event,d=d:self.on_move(event,d))
        root.bind("<KeyPress-e>",lambda event:self.key_interact(event))
        self.load_art();self.show_scene();self.canvas.focus_set()

    def load_art(self):
        for loc in ("neighborhood",*LOCATIONS):
            img=tk.PhotoImage(file=str(ASSETS/"scenes"/f"{loc}.png"))
            if loc=="neighborhood":
                self.images[loc]=img if self.large else img.subsample(2)
            else:self.images[loc]=img.zoom(2) if self.large else img
        for art_id in ("malik","jade","darnell","tami","lena"):
            folder=ASSETS/"characters"/art_id/"sprites"/"frames"
            for f in folder.glob("*.png"):
                original=tk.PhotoImage(file=str(f))
                # Stored 64px frames. Exterior displays 32 logical pixels; interiors 32 logical px.
                for factor in (1,2,4):
                    self.sprites[(art_id,f.stem,factor)]=original.subsample(factor)
    def scale(self):
        return self.width/self.world.data["coordinateSystem"]["width"]
    def points(self,p):
        s=self.scale();return p[0]*s,p[1]*s
    def sprite(self,art,key,x,y,tag):
        s=self.scale()
        factor=1 if s==2 else 2 if s==1 else 4
        img=self.sprites.get((art,key,factor)) or self.sprites.get((art,"down-idle",factor))
        if img:
            self.canvas.create_image(x,y+2*s,image=img,anchor="s",tags=(tag,))
    def show_scene(self):
        w=self.world;self.title.config(text=w.data["displayName"])
        self.canvas.delete("all")
        self.canvas.create_image(0,0,anchor="nw",image=self.images[w.location],tags=("base",))
        if w.location=="neighborhood":
            for p in w.data["portals"]:
                x,y=self.points(p["approach"]);r=5*self.scale()
                self.canvas.create_oval(x-r,y-r,x+r,y+r,fill="#edc75d",outline="#664822",tags=("door",))
            self.greeting.config(text="Welcome to the neighborhood! Visit the six places to help your neighbors.")
        else:
            resident=RESIDENTS[w.location]
            self.greeting.config(text=f"{resident['name']}\n{resident['greeting']}")
            position=w.data.get("optionalCharacterPosition",{}).get("feet")
            if resident.get("artId") and position:
                self.sprite(resident["artId"],"down-idle",*self.points(position),"npc")
            for station in w.data["stations"]:
                x,y=self.points(station["approach"]);r=max(5,4*self.scale())
                self.canvas.create_oval(x-r,y-r,x+r,y+r,fill="#e9ba45",outline="#57432c",tags=("station",))
        self.refresh_controls();self.draw_player()
    def refresh_controls(self):
        for child in self.buttons.winfo_children():child.destroy()
        if self.world.location=="neighborhood":
            for loc in LOCATIONS:
                ttk.Button(self.buttons,text=TITLES[loc],command=lambda loc=loc:self.visit(loc)).pack(fill="x",pady=2)
        else:
            ttk.Button(self.buttons,text="Practice grade challenge",command=self.practice).pack(fill="x",pady=2)
            ttk.Button(self.buttons,text="Return outside",command=self.leave).pack(fill="x",pady=2)
        self.status.config(text=f"Completed practice rounds: {len(self.world.completed)}")
    def draw_player(self,walking=False):
        self.canvas.delete("player")
        key=self.world.facing+("-walk-a" if self.frame%2==0 else "-walk-b") if walking else self.world.facing+"-idle"
        self.sprite("malik",key,*self.points(self.world.position),"player")
        w=self.world;p=w.nearby_portal();station=w.nearby_station()
        if p: self.near_label.config(text=f"Press E: {p['name']}")
        elif station:self.near_label.config(text=f"Near {station['name']}; E opens the sample grade challenge.")
        elif w.location!="neighborhood":self.near_label.config(text="Walk to a marked station or bottom exit.")
        else:self.near_label.config(text="Walk to a gold entrance marker.")
    def on_move(self,event,d):
        if self.dialog or isinstance(event.widget,(ttk.Combobox,ttk.Entry,tk.Entry)):return
        moved=self.world.move(*d);self.frame+=1;self.draw_player(moved)
        return "break"
    def key_interact(self,event):
        if not self.dialog and not isinstance(event.widget,(ttk.Combobox,ttk.Entry,tk.Entry)):
            self.interact();return "break"
    def change_grade(self,event=None):
        self.world.grade=int(self.grade.get());self.canvas.focus_set()
    def visit(self,loc):
        if self.world.enter(loc,accessible=True):self.show_scene()
        self.canvas.focus_set()
    def leave(self):
        if self.world.exit(accessible=True):self.show_scene()
        self.canvas.focus_set()
    def interact(self):
        w=self.world
        if w.location=="neighborhood":
            p=w.nearby_portal()
            if p and w.enter(p["target"]):self.show_scene()
        else:
            if w.exit():self.show_scene()
            elif w.nearby_station():self.practice()
        self.canvas.focus_set()
    def practice(self):
        if self.dialog or self.world.location=="neighborhood":return
        top=tk.Toplevel(self.root);self.dialog=top
        top.title(TITLES[self.world.location]+" — practice")
        top.transient(self.root);top.grab_set()
        panel=ttk.Frame(top,padding=18);panel.pack(fill="both",expand=True)
        prompt=ttk.Label(panel,font=("Arial",14,"bold"),wraplength=470,justify="left");prompt.pack(anchor="w",pady=(0,12))
        row=ttk.Frame(panel);row.pack(fill="x")
        entry=ttk.Entry(row,width=18);entry.pack(side="left")
        unit=ttk.Label(row);unit.pack(side="left",padx=8)
        feedback=ttk.Label(panel,wraplength=470,justify="left");feedback.pack(fill="x",pady=(10,10))
        def show(fresh=False):
            p=self.world.practice(fresh)
            prompt.config(text=f"Grade {p.grade}\n{p.prompt}");unit.config(text=p.unit)
            feedback.config(text="Enter a number, decimal, or fraction. The unit is shown beside the answer.")
            entry.delete(0,"end");entry.focus_set()
        def submit():
            p=self.world.practice()
            correct=self.world.submit(entry.get())
            feedback.config(text=f"Correct! {frac(p.answer)} {p.unit}." if correct else "Not quite. Try a hint or another calculation. The numbers stay the same.")
            self.status.config(text=f"Completed practice rounds: {len(self.world.completed)}")
        controls=ttk.Frame(panel);controls.pack(fill="x",pady=(5,0))
        ttk.Button(controls,text="Check answer",command=submit).pack(side="left",padx=2)
        ttk.Button(controls,text="Hint",command=lambda:feedback.config(text=self.world.practice().hint)).pack(side="left",padx=2)
        ttk.Button(controls,text="New problem",command=lambda:show(True)).pack(side="left",padx=2)
        def close():
            top.grab_release();top.destroy();self.dialog=None;self.canvas.focus_set()
        ttk.Button(controls,text="Close",command=close).pack(side="left",padx=2)
        top.protocol("WM_DELETE_WINDOW",close);entry.bind("<Return>",lambda event:submit())
        show()

if __name__=="__main__":
    root=tk.Tk();Game(root);root.mainloop()
