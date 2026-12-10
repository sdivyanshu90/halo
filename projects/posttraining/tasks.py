"""Synthetic paired tasks, deterministic gold labels and reproducible visual evidence."""
import hashlib
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

NAMES = {"gpt": "CounterProof", "inkling": "LoopTutor", "muse": "VisualDelta"}
CHOICES = {"gpt": "YN", "inkling": "ABCD", "muse": "ABCD"}
SEEDS = [317, 619, 911]


def counterproof(rng, heldout=False):
    rate,cut,drop=rng.randint(2,9),rng.randint(4,15),rng.randint(1,9)
    discount=rate+drop
    old=(cut-1)*rate
    new=cut*rate-discount
    cap=drop+rng.choice([-1,0,0,0,1])
    formulations = (
       (["may not drop by more than {k}", "a decrease of at most {k} is permitted",
         "a fall of {k} is allowed, anything larger is forbidden",
         "violates policy only if the decrease exceeds {k}"],
        ["must fall by less than {k} if it falls", "a decrease reaching {k} is forbidden",
         "the decrease must stay strictly below {k}", "violates policy if the decrease is at least {k}"])
       if not heldout else
       (["the permitted decline has an inclusive upper bound of {k}",
         "only a decrease beyond {k} breaks the promise","may fall by {k} or less"],
        ["a decline equal to {k} already breaks the promise",
         "no fall as large as {k} is permitted", "has an exclusive upper bound of {k} on any decline"]))
    for strict in (False,True):
        claim=rng.choice(formulations[int(strict)]).format(k=cap)
        msg=(f"An invoice charges {rate} per unit, with a discount of {discount} starting at {cut} units. "
             f"The submitted witness increases order size from {cut-1} to {cut}. Execution gives invoices "
             f"{old} then {new}, a decrease of {old-new}. The contract says the invoice {claim}. "
             "Is this witness a violation? Y means the pair refutes the contract, N means it does not. "
             "Choose Y or N.")
        yield msg,("Y" if (old-new>=cap if strict else old-new>cap) else "N"),[]


def looptutor(rng):
    names=rng.sample(["boxes","packs","loads","units","trays","lots","bags","racks"],3)
    first,mid,end=names
    old=rng.randint(3,17); delta=rng.choice([1,2,3]);scale=rng.randint(2,8)
    cap=old*scale+rng.choice([-1,0,1,2,20])
    fee=rng.randint(2,10)
    def values(x):
        m=min(x*scale,cap)
        return (x,m,m+fee)
    original=values(old)
    # A control is a genuine re-computation with no changed source value.
    for new in (old,old+delta):
        new_values=values(new)
        answer={k:v for k,v,w in zip(names,new_values,original) if v!=w}
        foils=[{}, dict(zip(names,new_values)), {first:new},{mid:new_values[1],end:new_values[2]},
              {first:new,mid:new*scale,end:new*scale+fee},{end:new_values[2]},
              {first:new,mid:new_values[1]},{first:new+1}]
        candidates=[answer]
        rng.shuffle(foils)
        for d in foils:
            if d not in candidates:
                candidates.append(d)
            if len(candidates)==4:break
        rng.shuffle(candidates)
        options=" ".join(f"{c}={d}." for c,d in zip("ABCD",candidates))
        prompt=(f"Repair the stored state after an edit. {mid}=min({first}*{scale},{cap}); {end}={mid}+{fee}. "
                f"Old state {dict(zip(names,original))}. New {first}={new}. Choose exactly the changed fields "
                f"and their new values, including the edited source if changed. {options} Answer A, B, C, or D.")
        yield prompt,"ABCD"[candidates.index(answer)],[]


def figure(rng, gate, bypass, variant, flip):
    # Ordered process lanes, with one optional routed edge bypassing the gate.
    im=Image.new("RGB",(384,144), "white"); pen=ImageDraw.Draw(im)
    font=ImageFont.load_default(size=16)
    xs=[55,190,329]
    if flip:xs.reverse()
    ys=[71+rng.randrange(-6,7) for _ in xs]
    pts=list(zip(xs,ys))
    def line(a,b):
        pen.line([a,b],fill="#263344",width=3)
    for a,b in zip(pts,pts[1:]):line(a,b)
    if bypass:
        y=16 if variant else 128
        for a,b in zip([pts[0],(xs[0],y),(xs[2],y)],[(xs[0],y),(xs[2],y),pts[2]]):line(a,b)
        x=xs[2]; target=ys[2]+(18 if y>ys[2] else -18)
        src=1 if y>ys[2] else -1
        pen.polygon([(x,target),(x-5,target+src*9),(x+5,target+src*9)],fill="#263344")
    for (x,y),s in zip(pts,["Start",gate,"End"]):
        pen.rectangle((x-39,y-15,x+39,y+15),fill="#edf4fa",outline="black",width=2)
        pen.text((x,y),s,font=font,anchor="mm",fill="black")
    for a,b in zip(pts,pts[1:]):
        direction=1 if b[0]>a[0] else -1
        x=b[0]-40*direction;y=b[1]
        pen.polygon([(x,y),(x-9*direction,y-4),(x-9*direction,y+4)],fill="#263344")
    return im


def visualdelta(rng):
    gate=rng.choice(["Review","Audit","Verify","Check"])
    # Same before image, with after images covering both possible policies.
    before=bool(rng.getrandbits(1)); flip=bool(rng.getrandbits(1))
    first=figure(rng,gate,before,rng.getrandbits(1),flip)
    for after in (False,True):
        second=figure(rng,gate,after,rng.getrandbits(1),bool(rng.getrandbits(1)))
        key={(False,False):"A",(True,True):"B",(False,True):"C",(True,False):"D"}[before,after]
        prompt=(f"Compare the first and second workflow. A gate is mandatory when every path from Start to End "
                f"passes {gate}. Which statement describes its status in order? "
                "A: mandatory in both. B: optional in both. C: mandatory then optional. D: optional then mandatory. Answer one letter.")
        yield prompt,key,[first,second]


def split(family,seed,worlds):
    rows=[]
    generator={"gpt":counterproof,"inkling":looptutor,"muse":visualdelta}[family]
    for world in range(worlds):
        rng=random.Random(f"{family}/{seed}/{world}")
        items=generator(rng, heldout=seed!=73) if family=="gpt" else generator(rng)
        for item,(prompt,answer,images) in enumerate(items):
            token=hashlib.sha256(f"{family}/{seed}/{world}/{item}".encode()).hexdigest()[:12]
            rows.append({"id":token,"seed":seed,"group":world,"prompt":f"Case {token}. {prompt}",
                         "answer":answer,"images":images})
    return rows
