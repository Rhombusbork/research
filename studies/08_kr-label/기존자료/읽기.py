import zipfile,re,html
def rows(p):
    """xlsx 첫 시트를 (엑셀 줄번호, {열:값})으로 낸다. 값은 적힌 글자 그대로."""
    z=zipfile.ZipFile(p)
    ss=[html.unescape(''.join(re.findall(r'<t(?: [^>]*)?>(.*?)</t>',x,re.S))) for x in re.findall(r'<si>(.*?)</si>',z.read('xl/sharedStrings.xml').decode(),re.S)]
    buf=''
    with z.open('xl/worksheets/sheet1.xml') as f:
        import codecs
        dec=codecs.getincrementaldecoder('utf-8')()
        while True:
            b=f.read(1<<20); buf+=dec.decode(b)
            parts=buf.split('</row>'); buf=parts.pop()
            for r in parts:
                m=re.search(r'<row r="(\d+)"',r)
                if not m: continue
                d={}
                for a,body in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)',r[m.start():],re.S):
                    col=re.search(r'r="([A-Z]+)',a)[1]; v=re.search(r'<v>(.*?)</v>',body,re.S)
                    t=re.search(r'<t[^>]*>(.*?)</t>',body,re.S)
                    if v: d[col]=ss[int(v[1])] if 't="s"' in a else html.unescape(v[1])
                    elif t: d[col]=html.unescape(t[1])
                yield int(m[1]),d
            if not b: break
