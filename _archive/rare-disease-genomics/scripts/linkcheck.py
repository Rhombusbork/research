import re,os,sys,urllib.request,urllib.error,glob,concurrent.futures as cf
rows=[]
for f in sorted(glob.glob('**/*.md',recursive=True)):
    s=open(f).read()
    for u in dict.fromkeys(re.findall(r'https?://[^\s)>\]`|,]+',s)): rows.append((f,'url',u.rstrip('.')))
    for m in re.findall(r'\]\(([^)#\s]+)',s):
        if not m.startswith('http'): rows.append((f,'rel',m))
    for m in re.findall(r'`(\.\./[^`\s]+|[\w/.-]+\.(?:md|tsv|py))`',s):
        rows.append((f,'code',m))
def chk(r):
    f,k,t=r
    if k!='url':
        p=os.path.normpath(os.path.join(os.path.dirname(f),t)); ok=os.path.exists(p) or os.path.exists(t) or os.path.exists(os.path.join('../..',t)) or os.path.exists(os.path.join('..',t))
        return (f,k,t,'OK' if ok else 'MISSING')
    for meth in ('HEAD','GET'):
        try:
            c=urllib.request.urlopen(urllib.request.Request(t,method=meth,headers={'User-Agent':'Mozilla/5.0 link-check'}),timeout=20).status
            return (f,k,t,str(c))
        except urllib.error.HTTPError as e:
            c=e.code
            if meth=='GET': return (f,k,t,str(c))
        except Exception as e:
            if meth=='GET': return (f,k,t,'ERR '+type(e).__name__)
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(chk,rows): print('\t'.join(r))
