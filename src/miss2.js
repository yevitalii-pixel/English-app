const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(300);
const m=await p.evaluate(()=>{const c={};let tot=0,kn=0;LIB.sherlock.parts.forEach(x=>["A1","A2","B1"].forEach(L=>(x.text[L].join(" ").match(/[A-Za-z]+(?:[’'][a-z]+)?/g)||[]).forEach(w=>{tot++;if(lookup(w))kn++;else{const k=w.toLowerCase().replace(/[’']s$/,"");c[k]=(c[k]||0)+1}})));return [tot,kn,Object.keys(c)]});
console.log('parts',await p.evaluate(()=>LIB.sherlock.parts.length),'coverage',(100*m[1]/m[0]).toFixed(1)+'%','missing',m[2].length);console.log(m[2].join(" "));console.log('errors',errs);await b.close()})();
