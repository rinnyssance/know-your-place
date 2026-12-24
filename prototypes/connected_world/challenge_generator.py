"""Pure prototype: six destinations × six grade levels, no GUI dependency.

A generated problem is immutable while open. The UI should call new_problem only
on starting a fresh practice round, not while rendering/hinting/validating.
Use the saved parameters and answer for the active challenge.
"""
from dataclasses import dataclass
from fractions import Fraction
import random
import re
from typing import Any

LOCATIONS=("corner_store","grocery","kitchen","music_studio","fishing_pier","garden_sewing")
GRADES=range(3,9)

@dataclass(frozen=True)
class Problem:
    location: str
    grade: int
    skill: str
    prompt: str
    unit: str
    answer: Fraction
    hint: str
    params: tuple[tuple[str, Any], ...]
    @property
    def fingerprint(self):
        return (self.location,self.grade,self.skill,self.params)

def money(cents):
    return f"${cents//100}.{cents%100:02d}"

def frac(value):
    q=Fraction(value)
    return str(q.numerator) if q.denominator==1 else f"{q.numerator}/{q.denominator}"

def new_problem(location, grade, rng=None, previous=None):
    """Avoid immediate repetition when the template has alternatives.

    rng supports deterministic replay/testing. Store prompt, parameters and exact
    answer with active challenge progress; previous is a Problem or None.
    """
    if location not in LOCATIONS or type(grade) is not int or grade not in GRADES:
        raise ValueError("Choose one of six destinations and a grade from 3 to 8.")
    rng = rng if rng is not None else random.Random()
    for _ in range(50):
        p = _build(location,grade,rng)
        if previous is None or p.fingerprint!=previous.fingerprint:
            return p
    raise RuntimeError("Could not generate a distinct practice problem; retry.")

def _build(l,g,r):
    R=r.randint; C=r.choice
    def P(skill, prompt, unit, answer, hint, **params):
        return Problem(l,g,skill,prompt,unit,Fraction(answer),hint,tuple(sorted(params.items())))
    if l=="corner_store":
        if g==3:
            a,b=R(15,225),R(15,225)
            return P("add_money",f"A snack costs {a}¢ and a fruit costs {b}¢. How many cents altogether?","cents",a+b,"Add the tens and ones, regrouping if needed.",a=a,b=b)
        if g==4:
            n,k=R(2,8),R(25,175)
            return P("multiply_cost",f"Buy {n} notebooks at {k}¢ each. How many cents total?","cents",n*k,"Multiply the number of items by each price.",n=n,k=k)
        if g==5:
            a,b=R(110,395),R(105,390); pay=100*((a+b+99)//100+R(1,4))
            return P("decimal_change",f"Two items cost {money(a)} and {money(b)}. You pay {money(pay)}. How many cents in change?","cents",pay-a-b,"Add the prices; subtract from what you paid.",a=a,b=b,pay=pay)
        if g==6:
            n,k=R(3,10),R(40,225)
            return P("unit_price",f"{n} identical items cost {money(n*k)}. How many cents for one?","cents",k,"Divide the total by the number of items.",n=n,k=k)
        if g==7:
            price=100*R(4,35); discount=C([10,15,20,25,30,40])
            return P("discount",f"An item costs {money(price)} with {discount}% off. What is its sale price in cents?","cents",price*(100-discount)//100,"Find the discount, then subtract.",price=price,discount=discount)
        n,k,d=R(3,12),R(50,135),C([25,50,75])
        fee=n*d
        return P("linear_break_even",f"Supply option A costs {money(k+d)} per item. Option B has a {money(fee)} setup fee plus {money(k)} per item. At how many items are the totals equal?","items",n,"Set the two total-cost expressions equal and solve.",n=n,k=k,d=d,fee=fee)
    if l=="grocery":
        if g==3:
            bags,each=R(2,9),R(2,10)
            return P("equal_groups",f"{bags} bags each hold {each} oranges. How many oranges?","oranges",bags*each,"Add equal groups or multiply.",bags=bags,each=each)
        if g==4:
            total,size=R(26,96),R(4,12)
            return P("whole_groups",f"Pack {total} apples into bags of {size}. How many full bags can be made?","bags",total//size,"Divide, keeping only complete groups.",total=total,size=size)
        if g==5:
            half_lb=R(3,12); cents=2*R(70,175)
            return P("decimal_multiply",f"Produce costs {money(cents)} per pound. Buy {frac(Fraction(half_lb,2))} lb. What is the price in cents?","cents",cents*half_lb//2,"Multiply the quantity in pounds by the price per pound.",half_lb=half_lb,cents=cents)
        if g==6:
            oz,rate=C([6,8,10,12,16]),R(15,55)
            return P("unit_rate",f"A {oz} oz package costs {money(oz*rate)}. What is its cost per ounce in cents?","cents/oz",rate,"Divide cost in cents by ounces.",oz=oz,rate=rate)
        if g==7:
            oz=C([8,10,12,16]); disco=C([10,20,25,40]); base_rate=20*R(2,7)
            # Construct exact original and sale unit prices in integer cents.
            net=100-disco; price=oz*base_rate
            discounted=price*net//100
            return P("discount_unit_rate",f"A {oz} oz package costs {money(price)} before a {disco}% coupon. Find the discounted unit price in cents per ounce (exact fraction or decimal).","cents/oz",Fraction(discounted,oz),"Apply coupon first, then divide by ounces.",oz=oz,price=price,discount=disco)
        n,k,delivery=R(4,15),100*R(2,10),100*R(1,6)
        total=n*k+delivery
        return P("linear_budget",f"Delivery costs {money(delivery)}, plus {money(k)} per produce box. A bill totals {money(total)}. How many boxes?","boxes",n,"Subtract the fixed fee then divide.",k=k,delivery=delivery,total=total)
    if l=="kitchen":
        if g==3:
            n,k=R(2,9),R(2,10)
            return P("recipe_groups",f"Make {n} plates with {k} berries each. How many berries?","berries",n*k,"Multiply plates by berries per plate.",n=n,k=k)
        if g==4:
            d=C([4,6,8,10,12]); a=R(1,d-2); b=R(1,d-a)
            return P("like_fractions",f"Add {a}/{d} cup of oats and {b}/{d} cup. How many cups?","cups",Fraction(a+b,d),"Combine numerators with the same denominator.",a=a,b=b,d=d)
        if g==5:
            d=C([2,3,4,5,8]); a=R(1,d-1); batch=R(2,4)
            return P("multiply_fraction",f"One batch needs {a}/{d} cup of flour. How many cups for {batch} batches?","cups",Fraction(a*batch,d),"Multiply the fraction by the number of batches.",a=a,d=d,batch=batch)
        if g==6:
            cups=C([Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1),Fraction(3,2),Fraction(2)])
            return P("volume_conversion",f"A recipe uses {frac(cups)} cup of lemon juice. Given 16 tablespoons per cup and 3 teaspoons per tablespoon, how many teaspoons?","tsp",cups*48,"Multiply cups by 16, then by 3.",cups=frac(cups))
        if g==7:
            base=C([4,6,8]); target=base*C([Fraction(1,2),Fraction(3,2),Fraction(2)])
            cups=Fraction(R(2,9),2)
            return P("proportional_recipe",f"A recipe serves {base} and uses {frac(cups)} cups of broth. Scale it to {frac(target)} servings. How many cups?","cups",cups*target/base,"Multiply the ingredient by target servings/base servings.",base=base,target=frac(target),cups=frac(cups))
        n,prep,each=R(2,10),R(5,20),R(3,8)
        return P("linear_time",f"Preparation takes {prep} min, then each batch takes {each} min (one after another). Total time is {prep+n*each} min. How many batches?","batches",n,"Subtract fixed prep time, then divide.",n=n,prep=prep,each=each)
    if l=="music_studio":
        if g==3:
            beats,loops=C([3,4,6,8]),R(2,8)
            return P("rhythm_repeat",f"A rhythm contains {beats} beats. Repeat it {loops} times. How many beats?","beats",beats*loops,"Multiply beats per repeat by repeats.",beats=beats,loops=loops)
        if g==4:
            q,e=R(1,3),R(2,12)
            return P("note_duration",f"In a quarter-note beat system, a quarter note lasts 1 beat and an eighth note 1/2 beat. How many beats do {q} quarters and {e} eighths last?","beats",q+Fraction(e,2),"Two eighth notes equal one beat.",q=q,e=e)
        if g==5:
            count=R(2,14)
            return P("pad_fraction",f"{count} pads out of 16 are active. What fraction of the grid is active?","fraction",Fraction(count,16),"Active pads divided by all pads.",count=count)
        if g==6:
            tempo=C([60,75,80,90,100,120,150]); beats=R(4,16)
            return P("tempo_rate",f"At {tempo} beats per minute, how many seconds do {beats} complete beat intervals last?","seconds",Fraction(60*beats,tempo),"A minute has 60 seconds. Multiply beats by 60/tempo.",tempo=tempo,beats=beats)
        if g==7:
            drum,melody=C([(1,3),(2,3),(3,2),(1,4),(3,5),(2,6)])
            return P("mix_percent",f"A classroom sound mix has {melody} equal parts melody and {drum} parts drums. What percent is melody?","percent",Fraction(100*melody,drum+melody),"Divide melody parts by total, then multiply by 100.",drum=drum,melody=melody)
        n,intro,loop=R(3,12),R(4,16),R(4,10)
        return P("linear_recording",f"A recording has an intro of {intro} s and {loop}-second loops. Total is {intro+n*loop} s. How many loops?","loops",n,"Subtract intro duration then divide by loop duration.",n=n,intro=intro,loop=loop)
    if l=="fishing_pier":
        if g==3:
            a,b,c=R(3,16),R(3,16),R(3,16)
            return P("catch_total",f"Virtual catch logs show {a} silver, {b} blue and {c} golden fish. How many in total?","fish",a+b+c,"Add the three color counts.",a=a,b=b,c=c)
        if g==4:
            cm=R(12,49)
            return P("length_conversion",f"A virtual fish measures {cm} cm. How many millimeters? (1 cm = 10 mm.)","mm",cm*10,"Multiply by 10.",cm=cm)
        if g==5:
            a,b=R(5,32),R(3,28)
            return P("weight_decimal",f"Two virtual fish weigh {a/10:.1f} lb and {b/10:.1f} lb. Combined weight?","lb",Fraction(a+b,10),"Line up tenths and add.",a=a,b=b)
        if g==6:
            total=C([10,12,15,20,24]); blue=R(2,total-2)
            return P("observed_frequency",f"{blue} of {total} simulated casts returned blue fish. What fraction of casts were blue?","fraction",Fraction(blue,total),"Divide blue outcomes by all trials.",blue=blue,total=total)
        if g==7:
            total=C([10,12,16,20]); blue=R(2,total-3); silver=R(1,total-blue-1); gold=total-blue-silver
            return P("probability",f"A fictional ticket model has {blue} blue, {silver} silver, and {gold} golden tickets. All are equally likely, replaced after each cast. Probability of blue on one cast?","fraction",Fraction(blue,total),"Blue tickets divided by all tickets.",blue=blue,silver=silver,gold=gold)
        n=R(6,12); offsets=[R(-2,2) for _ in range(3)]
        others=[n+x for x in offsets]; missing=4*n-sum(others)
        return P("inverse_mean",f"Four simulated sessions average {n} catches. Three counts are {others[0]}, {others[1]}, and {others[2]}. What is the fourth?","fish",missing,"Multiply the mean by four, then subtract known counts.",n=n,others=tuple(others))
    # garden_sewing
    if g==3:
        a,b=R(2,10),R(2,10)
        return P("rectangle_area",f"A rectangular garden bed is {a} m long and {b} m wide. Find the area.","m²",a*b,"Multiply length by width.",a=a,b=b)
    if g==4:
        a,b=R(2,12),R(2,12)
        return P("rectangle_perimeter",f"A rectangular bed is {a} m by {b} m. How many meters of edging go all the way around?","m",2*(a+b),"Add all four sides.",a=a,b=b)
    if g==5:
        start=Fraction(R(6,16),4); cut=Fraction(R(1,int(start*4)-1),4)
        return P("fabric_subtract",f"Lena has {frac(start)} yd of fabric and cuts off {frac(cut)} yd. How many yards remain?","yd",start-cut,"Use a common denominator and subtract.",start=frac(start),cut=frac(cut))
    if g==6:
        rows=R(2,5); total_m=R(2,6); cell=C([Fraction(1,2),Fraction(1,4)])
        return P("plant_spacing",f"{rows} classroom planting rows are each {total_m} m long. Divide each into {frac(cell)} m cells, one seedling per cell. How many seedlings?","seedlings",rows*Fraction(total_m,cell),"Find cells per row, then multiply by rows.",rows=rows,total_m=total_m,cell=frac(cell))
    if g==7:
        k=R(3,9); base=2*k; factor=C([Fraction(3,2),Fraction(5,2),Fraction(2)])
        return P("scale_pattern",f"A pattern width is {base} in. Enlarge by scale factor {frac(factor)}. What is the new width?","in",base*factor,"Multiply original length by scale factor.",base=base,factor=frac(factor))
    a,b,c=C([(3,4,5),(5,12,13),(6,8,10),(8,15,17),(7,24,25)])
    factor=R(1,3)
    return P("pythagorean_diagonal",f"A rectangular garden bed is {a*factor} ft by {b*factor} ft. Find the exact diagonal length in feet.","ft",c*factor,"Square both legs, add, and take the square root.",a=a*factor,b=b*factor)

def check_answer(problem, user_text):
    """Exact equivalent numbers only; UI must display unit next to field."""
    s=user_text.strip()
    if len(s)>40 or not re.fullmatch(r"[+-]?(?:\d+(?:\.\d+)?|\d+/\d+|\.\d+)",s):
        return False
    try:
        return Fraction(s)==problem.answer
    except (ValueError,ZeroDivisionError):
        return False

if __name__=="__main__":
    rng=random.Random(42)
    for grade in GRADES:
        print(f"Grade {grade}:")
        for loc in LOCATIONS:
            p=new_problem(loc,grade,rng)
            print(f"  {loc}: {p.prompt} | {frac(p.answer)} {p.unit}")
