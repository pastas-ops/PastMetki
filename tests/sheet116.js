const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:760}});
const ids=['strawberry','rose','paws','snow','ornament','ginger'];
let h='<body style="margin:0;background:#888;display:flex;flex-wrap:wrap;gap:6px;padding:6px">';
for(const i of ids){h+=`<div style="width:240px;background:#fff"><img src="file:///home/claude/p/www/decor/${i}_bg.svg" style="width:240px;height:336px;display:block"><div style="display:flex;gap:4px;align-items:center;background:#222;padding:4px"><img src="file:///home/claude/p/www/decor/${i}_ch.svg" height="112"><img src="file:///home/claude/p/www/decor/${i}_c1.svg" height="68" style="background:#555"><img src="file:///home/claude/p/www/decor/${i}_c2.svg" height="68" style="background:#555"></div></div>`}
require('fs').writeFileSync('/home/claude/sheet116.html',h);await p.goto('file:///home/claude/sheet116.html');await p.waitForTimeout(1500);await p.screenshot({path:'/home/claude/sheet116.png'});await b.close()})();
