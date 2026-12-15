import json,html,re,sys
inv=json.load(open('inventory.json')); s=open(sys.argv[1]).read()
txt=html.unescape(re.sub(r'<[^>]+>',' ',s.split('<script id="checklist-data"')[0])); txt2=html.unescape(s)
miss=[]
for p in inv['places']:
    if p not in txt: miss.append(('place',p))
n=0
for d,lst in inv['stops'].items():
    for t in lst:
        n+=1
        if t not in txt: miss.append(('stop '+d,t))
for f in inv['facts']:
    if f not in txt2: miss.append(('fact',f))
data=json.loads(re.search(r'id="checklist-data" type="application/json">(.*?)</script>',s,re.S).group(1))
print('places',len(inv['places']),'stop-terms',n,'facts',len(inv['facts']),'checklist rows',len(data),'tasks in html',s.count('class="task"'))
print('MISSING',len(miss)); [print(m) for m in miss]
