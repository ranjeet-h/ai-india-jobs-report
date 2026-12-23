"""Page model v3: pay bands, village money, farm chain. N is an industry-body figure; the rest are assumptions."""
N=59.5e5
# share of workers, gross pay (Rs lakh), take-home share, share of take-home spent with city businesses
BANDS=[(.35,4.5,.88,.60),(.35,9,.90,.50),(.20,18,.82,.40),(.08,35,.72,.30),(.02,65,.65,.25)]
HOME=.05; MULT=1.5; CITYJOB=4e5; VILJOB=2e5; VLOCAL=.7; FOOD=.15; FARMER=1/3; PFCE=196.51e12
S={"slow":(.05,.10,.60),"medium":(.15,.30,.40),"fast":(.40,.70,.25)}
pay=sum(s*p for s,p,_,_ in BANDS)*1e5
take=sum(s*p*t for s,p,t,_ in BANDS)*1e5
city=sum(s*p*t*c for s,p,t,c in BANDS)*1e5
print("avg pay",pay/1e5,"take",take/pay,"city share",city/take)
for s,p,_,_ in BANDS: print(" band",p,"pay share",round(100*s*p*1e5/pay,1))
for k,(a,b,r) in S.items():
    for y,sh in ((2028,a),(2031,b)):
        g=N*sh; lost=g*take*(1-r); c=g*city*(1-r); h=lost*HOME; f=lost*FOOD*FARMER
        print(k,y,f"gone {g/1e5:.1f}L city {c/1e7:,.0f}cr home {h/1e7:,.0f}cr farm {f/1e7:,.0f}cr cj {c*MULT/CITYJOB/1e5:.1f} vj {h*MULT*VLOCAL/VILJOB/1e5:.1f} pfce {100*(c+h)*MULT/PFCE:.2f} remit {100*h/4.6e12:.1f}-{100*h/2.4e12:.1f} farmgva {100*f/57e12:.2f}")

# Central prediction (judgement): share gone and income replaced
print("--- prediction: low / central / high")
for y,(lo,mid,hi) in {2027:((.03,.45),(.10,.40),(.15,.35)),2028:((.15,.45),(.30,.35),(.40,.25)),2031:((.30,.40),(.55,.30),(.70,.25))}.items():
    for n,(sh,r) in zip(("low","mid","high"),(lo,mid,hi)):
        g=N*sh; c=g*city*(1-r); h=g*take*(1-r)*HOME
        print(y,n,f"gone {g/1e5:.1f} city {c*MULT/CITYJOB/1e5:.1f} vil {h*MULT*VLOCAL/VILJOB/1e5:.1f} spend {c/1e7:,.0f} home {h/1e7:,.0f} pfce {100*(c+h)*MULT/PFCE:.2f}")
print("--- horizon extrapolation from 27h, Nov 2026 to Dec 2028 (25 months)")
for d in (6.5,4.3,3.0): print(d, round(27*2**(25/d)))
