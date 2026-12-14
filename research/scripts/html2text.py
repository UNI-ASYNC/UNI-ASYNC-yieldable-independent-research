import sys,re,html
s=open(sys.argv[1],encoding="utf-8",errors="replace").read()
s=re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>"," ",s)
s=re.sub(r"(?i)<br\s*/?>|</(p|div|h[1-6]|li|tr|section)>","\n",s)
s=re.sub(r"<[^>]+>"," ",s); s=html.unescape(s)
s="\n".join(l.strip() for l in s.splitlines() if l.strip())
open(sys.argv[2],"w",encoding="utf-8").write(re.sub(r"[ \t]+"," ",s))
