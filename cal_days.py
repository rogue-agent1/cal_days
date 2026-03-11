#!/usr/bin/env python3
"""cal_days - Calculate days between dates. Zero deps."""
import sys,datetime
def parse(s):
    for f in("%Y-%m-%d","%m/%d/%Y","%d.%m.%Y"):
        try:return datetime.datetime.strptime(s,f).date()
        except:pass
    raise ValueError(s)
def main():
    if len(sys.argv)<2:print("Usage: cal_days.py <date1> [date2] [--add N]");sys.exit(1)
    d1=parse(sys.argv[1])
    if "--add" in sys.argv:
        n=int(sys.argv[sys.argv.index("--add")+1]);print(f"{d1} + {n}d = {d1+datetime.timedelta(days=n)}")
    elif len(sys.argv)>2 and not sys.argv[2].startswith("-"):
        d2=parse(sys.argv[2]);diff=abs((d2-d1).days);print(f"{d1} → {d2}: {diff} days ({diff//7}w {diff%7}d)")
    else:
        diff=(d1-datetime.date.today()).days;print(f"{d1}: {abs(diff)} days {'from now' if diff>0 else 'ago'}")
if __name__=="__main__":main()
