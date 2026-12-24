"""Independent location, collision, portal and practice-session model."""
from pathlib import Path
from collections import deque
import json, math, random
if __package__:
    from .challenge_generator import LOCATIONS, new_problem, check_answer
else:
    from challenge_generator import LOCATIONS, new_problem, check_answer

ASSETS=Path(__file__).resolve().parent/"assets"

def contains(rect,x,y):
    a,b,w,h=rect
    return a<=x<a+w and b<=y<b+h

def open_point(data,x,y):
    r=data["player"]["feetCollisionRadius"]
    if not all(any(contains(rect,x+dx,y+dy) for rect in data["groundRegions"])
               for dx,dy in [(-r,-r),(-r,r),(r,-r),(r,r),(0,0)]):
        return False
    return not any(x+r>=a and x-r<a+w and y+r>=b and y-r<b+h
                   for a,b,w,h in (c["rect"] for c in data["colliders"]))

def reachable(data):
    start=tuple(data["player"]["spawn"])
    if not open_point(data,*start): raise ValueError("Blocked spawn")
    q=deque([start]); seen={start}
    while q:
        x,y=q.popleft()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if p not in seen and open_point(data,*p):
                seen.add(p);q.append(p)
    return seen

def near(a,b,r):
    return (a[0]-b[0])**2+(a[1]-b[1])**2<=r*r

class World:
    def __init__(self,grade=3,seed=None,destinations=LOCATIONS):
        self.maps={loc:json.loads((ASSETS/"maps"/f"{loc}.json").read_text())
                   for loc in ("neighborhood",*destinations)}
        self.location="neighborhood"
        self.position=tuple(self.data["player"]["spawn"])
        self.facing="down"
        self.grade=grade
        self.rng=random.Random(seed)
        self.active={}
        self.completed=set()
        self.friendship={loc:0 for loc in LOCATIONS}
        self.attempts={}
    @property
    def data(self):
        return self.maps[self.location]
    def move(self,dx,dy):
        if dx and dy or (not dx and not dy):
            return False
        self.facing="right" if dx>0 else "left" if dx<0 else "down" if dy>0 else "up"
        steps=abs(dx or dy)
        sx,sy=(1 if dx>0 else -1 if dx<0 else 0),(1 if dy>0 else -1 if dy<0 else 0)
        moved=False
        for _ in range(steps):
            p=(self.position[0]+sx,self.position[1]+sy)
            if not open_point(self.data,*p): break
            self.position=p;moved=True
        return moved
    def nearby_portal(self):
        if self.location!="neighborhood": return None
        return next((p for p in self.data["portals"] if near(self.position,p["approach"],p["radius"])),None)
    def enter(self,target,accessible=False):
        if self.location!="neighborhood" or target not in LOCATIONS or target not in self.maps: return False
        portal=next(p for p in self.data["portals"] if p["target"]==target)
        if not accessible and not near(self.position,portal["approach"],portal["radius"]): return False
        self.location=target;self.position=tuple(self.data["player"]["spawn"]);self.facing="up"
        return True
    def exit(self,accessible=False):
        if self.location=="neighborhood": return False
        if not accessible and not near(self.position,self.data["exit"]["approach"],17): return False
        prior=self.location;self.location="neighborhood"
        portal=next(x for x in self.data["portals"] if x["target"]==prior)
        self.position=tuple(portal["return"]);self.facing="down"
        return True
    def nearby_station(self):
        if self.location=="neighborhood": return None
        return next((s for s in self.data["stations"] if near(self.position,s["approach"],s.get("interactionRadius",16))),None)
    def practice(self,fresh=False):
        if self.location=="neighborhood": raise ValueError("Visit a destination first.")
        key=(self.location,self.grade)
        prev=self.active.get(key)
        # A retry/hint or navigating back to the same place must not change numbers.
        if fresh or prev is None:
            self.active[key]=new_problem(*key,self.rng,previous=prev)
            self.attempts[key]=0
        return self.active[key]
    def submit(self,value):
        p=self.practice();key=(self.location,self.grade)
        self.attempts[key]+=1
        if not check_answer(p,value): return False
        if p.fingerprint not in self.completed:
            self.completed.add(p.fingerprint);self.friendship[self.location]+=1
        return True
