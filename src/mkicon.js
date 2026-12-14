const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [n,s,mask] of [["icon-192.png",192,0],["icon-512.png",512,0],["icon-maskable-512.png",512,1]]){
 await p.setViewportSize({width:s,height:s});
 const pad=mask?0.2:0.08, r=mask?0:0.22;
 await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${s}" height="${s}" viewBox="0 0 100 100">
 <rect width="100" height="100" rx="${r*100}" fill="#3347c9"/>
 <g transform="translate(${pad*100} ${pad*100}) scale(${1-2*pad})">
  <path d="M50 30 C40 22 24 22 14 26 L14 78 C24 74 40 74 50 82 Z" fill="#ffffff"/>
  <path d="M50 30 C60 22 76 22 86 26 L86 78 C76 74 60 74 50 82 Z" fill="#e7eafb"/>
  <text x="32" y="62" font-family="Georgia,serif" font-weight="700" font-size="26" text-anchor="middle" fill="#3347c9">A</text>
  <text x="68" y="62" font-family="Georgia,serif" font-weight="700" font-size="22" text-anchor="middle" fill="#3347c9">Б</text>
 </g></svg></body>`);
 await p.screenshot({path:'app/'+n,omitBackground:true});}
await b.close()})();
