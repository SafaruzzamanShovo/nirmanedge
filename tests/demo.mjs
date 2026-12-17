import {chromium} from "playwright-core";
import {mkdirSync} from "node:fs";
import assert from "node:assert/strict";

const browser=await chromium.launch({channel:"chrome"});
try {
for(const mode of ["public","demo"]){
  const baseURL="http://127.0.0.1:"+(mode==="demo"?8017:8000);
  const dir=".qa/populated-"+mode;
  mkdirSync(dir,{recursive:true});
  const xml=await (await fetch(baseURL+"/sitemap.xml")).text();
  assert(!xml.includes("/demo/"));
  const paths=new Set([...xml.matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>new URL(m[1]).pathname));
  const failures=[];
  for(const width of [1440,390,320]){
    const page=await browser.newPage({baseURL,viewport:{width,height:width===1440?900:844},reducedMotion:"reduce"});
    page.on("pageerror",e=>failures.push(e.message));
    page.on("response",r=>{if(r.status()>=400) failures.push(r.status()+" "+r.url())});
    let count=0;
    for(const path of paths){
      const res=await page.goto(path);
      if(!res.ok()) throw Error(path+" "+res.status());
      if(mode==="demo")assert(res.headers()["x-robots-tag"].includes("noindex"));
      const result=await page.evaluate(async()=>{
        await document.fonts.ready;
        const pictures=[...document.images].filter(i=>i.src);
        await Promise.all(pictures.map(i=>{i.loading="eager";return i.decode()}));
        return {links:[...document.querySelectorAll('a[href^="/demo/"]:not([href^="/demo/art/"])')].map(a=>a.pathname),
          mode:!!document.querySelector(".demo-notice"),
          extras:document.querySelectorAll('[src^="/demo/"]').length,
          schema:!!document.querySelector('script[type="application/ld+json"]'),
          overflow:document.documentElement.scrollWidth-innerWidth,
          images:pictures.length};
      });
      if(result.overflow>1||result.mode!==(mode==="demo")||(mode==="public"&&(result.extras||result.links.length))||(mode==="demo"&&result.schema))failures.push([width,path,result]);
      count+=result.images;
      for(const link of result.links)paths.add(link);
      if(width!==320){
        const name=path==="/"?"-home":path.replace(/\/$/,"").replaceAll("/","-");
        await page.screenshot({path:dir+"/"+width+name+".png",fullPage:true});
      }
    }
    console.log(mode,width,paths.size,count,failures.slice(0,3));
    if(mode==="demo"){
      await page.goto("/demo/brick-veil-house/");
      await page.locator(".gallery figure a").first().press("Enter");
      await page.keyboard.press("ArrowLeft");
      assert.match(await page.locator("dialog [aria-live]").innerText(),/3 \/ 3/);
      await page.keyboard.press("Escape");
      await page.locator(".discipline-link").first().click();
      assert(await page.locator(".sample-service").count());
      await page.locator(".answers summary").first().press("Enter");
      assert(await page.locator(".answers details[open]").count());
      await page.goto("/team");
      await page.locator('[name=department]').selectOption("Architecture");
      await page.locator("#sample-team button").click();
      await page.waitForURL(/department=Architecture/);
      assert.equal(await page.locator(".portrait-row").count(),1);
    }
    await page.close();
  }
  assert.equal(paths.size,mode==="demo"?50:23);
  assert.deepEqual(failures,[]);
}
}finally{await browser.close()}
