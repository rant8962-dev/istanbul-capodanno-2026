import re,sys,html
from urllib.parse import urlsplit,unquote
s=open(sys.argv[1]).read()
tags=re.findall(r'<a\s[^>]*>',s); bad=[]; ext=set(); n=0
for t in tags:
    m=re.search(r'href="([^"]*)"',t); h=html.unescape(m.group(1)); n+=1
    if h.startswith(('tel:','mailto:','#')):
        if h.startswith('tel:') and not re.fullmatch(r'tel:\+?\d+',h): bad.append(('tel',h))
        continue
    if not h.startswith('https://'): bad.append(('not https',h))
    if 'target="_blank"' not in t or 'rel="noopener"' not in t: bad.append(('no target/rel',h))
    if re.search(r"[\s'\"<>]",h): bad.append(('unescaped char',h))
    if re.search(r'%(?![0-9A-Fa-f]{2})',h): bad.append(('bad %',h))
    try: unquote(h,errors='strict')
    except Exception as e: bad.append(('decode',h))
    u=urlsplit(h)
    if 'google.com/maps' in h:
        if '/maps/dir/' in h and not re.search(r'api=1&origin=[^&]+&destination=[^&]+&travelmode=(walking|transit|driving)$',u.query): bad.append(('dir fmt',h))
        if '/maps/search/' in h and not re.fullmatch(r'api=1&query=[^&]+',u.query): bad.append(('search fmt',h))
    ext.add(h)
if 'geo:' in s: bad.append(('geo',''))
print('anchors',n,'external unique',len(ext),'maps',sum('google.com/maps' in e for e in ext)); print('BAD',len(bad)); [print(b) for b in bad]
open('ext_links.txt','w').write('\n'.join(sorted(ext)))
