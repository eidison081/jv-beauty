import os,re,sys
R=os.path.expanduser('~/workspace/jv-beauty/jv-beauty-static');fails=[];checks=0
def ck(c,m):
 global checks;checks+=1
 if not c:fails.append(m)
htmls=[]
for d,_,fs in os.walk(R):
 for f in fs:
  if f.endswith('.html'):htmls.append(os.path.join(d,f))
ck(len(htmls)==24,f'html count {len(htmls)}')
for p in htmls:
 s=open(p,encoding='utf-8').read();rel=os.path.relpath(p,R)
 for attr in re.findall(r'(?:href|src)="([^"]+)"',s):
  if attr.startswith(('http','data:','#')):continue
  t=attr.split('#')[0].split('?')[0]
  if not t:continue
  target=os.path.join(R,t.lstrip('/')) if t.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(p),t))
  ck(os.path.exists(target),f'{rel} -> {attr}')
 ck('FAF5E8' in open(os.path.join(R,'assets/css/site.css')).read(),'creme')
 ck('<?php' not in s,f'php em {rel}')
cfg=open(os.path.join(R,'config.js'),encoding='utf-8').read()
for slug in ['social','noivas','daminhas','madrinhas','formaturas','debutantes','baladas','fim-de-ano','natal-reveillon','ensaios','eventos','outras','fotografia']:
 ck(f'"{slug}"' in cfg,f'msg {slug}')
ck('5581000000000' in cfg,'whatsapp demo')
ck(open(os.path.join(R,'CNAME')).read().strip()=='jvbeauty.js.org','CNAME')
ck(os.path.exists(os.path.join(R,'.nojekyll')),'.nojekyll')
port=open(os.path.join(R,'portfolio.html'),encoding='utf-8').read()
ck(port.count('data-f=')>=4 and 'lightbox' in port,'portfolio filtros/lightbox')
print(checks,'checks,',len(fails),'falhas');[print('FAIL',f) for f in fails];sys.exit(1 if fails else 0)
