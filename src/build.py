import re,sys,glob,os
D=os.path.dirname(os.path.abspath(__file__))
t=open(D+'/template.html').read()
chs="\n".join(open(f).read() for f in sorted(glob.glob(D+'/ch/*.js')))
page=t.replace('/*@@CHAPTERS@@*/',chs)
open(sys.argv[1],'w').write(page)
SUB='<p class="sub">Читайте книжки під свій рівень англійської: переклад слів, картки, тести й відео</p>'
assert SUB in page
off=page.replace(SUB,'<p class="sub">Офлайн-версія: книжки, переклад слів і картки працюють без інтернету</p>')
head='<!doctype html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
e=off.index('</title>')+8
open(sys.argv[2],'w').write(head+off[:e]+'</head><body>'+off[e:]+'</body></html>')

# ---- PWA (installable app) ----
if len(sys.argv)>3:
    APPSUB='<p class="sub">Офлайн-версія: книжки, переклад слів і картки працюють без інтернету</p>'
    assert APPSUB in off
    app=off.replace(APPSUB,'<p class="sub">Книжки під ваш рівень англійської. Працює без інтернету</p>\n      <button class="btn solid" id="installBtn" hidden>📲 Встановити застосунок</button>')
    pwa_head=('<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#3347c9">'
      '<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">'
      '<meta name="mobile-web-app-capable" content="yes">')
    pwa_js='''
<script>
if("serviceWorker" in navigator){window.addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))}
let deferredInstall=null;
window.addEventListener("beforeinstallprompt",e=>{e.preventDefault();deferredInstall=e;const b=document.getElementById("installBtn");if(b)b.hidden=false});
document.getElementById("installBtn").onclick=async()=>{if(!deferredInstall)return;deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;document.getElementById("installBtn").hidden=true};
window.addEventListener("appinstalled",()=>{const b=document.getElementById("installBtn");if(b)b.hidden=true});
</script>'''
    page2=head+app[:e]+pwa_head+'</head><body>'+app[e:]+pwa_js+'</body></html>'
    open(sys.argv[3],'w').write(page2)
