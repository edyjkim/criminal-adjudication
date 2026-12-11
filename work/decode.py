import sys,re
sys.stdout.reconfigure(encoding='utf8')
src,dst=sys.argv[1],sys.argv[2]
common={'the','and','of','to','a','in','that','is','for','was','court','not','his','he','be','on','by','with','plea','guilty','as','it'}
def dec(s):
    out=[]
    for ch in s:
        o=ord(ch)
        if 33<=o<=126-29: out.append(chr(o+29))
        else: out.append(ch)
    return ''.join(out)
def score(s):
    return sum(1 for w in re.findall(r"[a-z]+",s.lower()) if w in common)
lines=open(src,encoding='utf8',errors='replace').read().splitlines()
with open(dst,'w',encoding='utf8') as f:
    for l in lines:
        d=dec(l)
        f.write((d if score(d)>score(l)+1 else re.sub(r' {2,}',' ',l))+'\n')
