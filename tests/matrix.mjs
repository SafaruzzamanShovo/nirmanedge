import assert from "node:assert/strict";
import { mkdirSync, writeFileSync } from "node:fs";
import { chromium } from "playwright-core";
import axe from "axe-core";

const baseURL = process.env.SITE_URL;
assert.equal(new URL(baseURL).hostname, "127.0.0.1");
assert.equal(process.env.DJANGO_TEST_SERVER, "1");
const screens = [[2560,1080],[1920,1080],[1280,800],[320,720],[844,390],[901,900],[1440,900],[1366,768],[1024,768],[768,1024],
  [430,932],[390,844],[375,812],[360,800]];
const browser = await chromium.launch({channel:"chrome"});
const output = ".qa/matrix";
mkdirSync(output,{recursive:true});
const failures = new Set();
const findings = [];
const links = new Set();
let inspected = 0;
const report = () => writeFileSync(output+"/results.json",JSON.stringify({
  chrome:browser.version(),screens,inspected,links:links.size,failures:[...failures],findings
},null,2));

async function scan(page,label) {
  await page.evaluate(axe.source);
  const results = await page.evaluate(async()=>{
    const {violations,incomplete} = await window.axe.run(document,{
      runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]},
    });
    return {issues:violations.map(v=>({rule:v.id,targets:v.nodes.map(n=>n.target),
      reason:v.nodes[0].failureSummary})),manual:incomplete.map(v=>v.id)};
  });
  findings.push({label,...results});
  for(const issue of results.issues) failures.add(label+" "+issue.rule);
}
try {
  const context = await browser.newContext({baseURL,reducedMotion:"reduce"});
  const icon = await context.request.get("/favicon.ico");
  assert.equal(icon.status(),200);
  assert.match(icon.headers()["content-type"],/image\/svg\+xml/);
  const map = await context.request.get("/sitemap.xml");
  assert.equal(map.status(),200);
  const paths = [...(await map.text()).matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>new URL(m[1]).pathname);
  assert.equal(paths.length,23);
  for (const [width,height] of screens) {
    const page = await context.newPage();
    page.setDefaultTimeout(5000);
    await page.setViewportSize({width,height});
    let label;
    page.on("pageerror",e=>failures.add(label+" "+e.message));
    page.on("console",m=>{if(m.type()==="error") failures.add(label+" "+m.text().slice(0,140));});
    page.on("response",r=>{if(r.status()>=400) failures.add(label+" "+r.status()+" "+new URL(r.url()).pathname);});
    for (const path of paths) {
      label = width+path;
      const response = await page.goto(path);
      assert.equal(response.status(),200);
      const {issues,hrefs} = await page.evaluate(async()=>{
        const issues = [];
        await document.fonts.ready;
        await Promise.all([...document.images].filter(img=>img.src).map(async img=>{
          img.loading="eager";
          try {await img.decode();} catch {issues.push("decode "+img.alt);}
          if(!img.hasAttribute("alt") || !img.naturalWidth) issues.push("image "+img.src);
        }));
        if(document.documentElement.scrollWidth>innerWidth) issues.push("horizontal overflow");
        if(document.querySelectorAll("h1").length!==1) issues.push("h1");
        let level=0;
        for(const h of document.querySelectorAll("h1,h2,h3,h4")){
          if(+h.tagName[1]>level+1) issues.push("heading "+h.tagName);
          level=+h.tagName[1];
        }
        for(const el of document.querySelectorAll("h1,h2,h3,nav a,button,summary,input,select,textarea")){
          if(el.clientWidth && el.scrollWidth>el.clientWidth+2) issues.push("clipped "+el.tagName+" "+el.textContent.trim().slice(0,28));
        }
        for (const link of document.querySelectorAll("#nav a:not(.outline)")){
          if(link.offsetHeight>60) issues.push("navigation wrap "+link.textContent);
        }
        const hrefs = [];
        for (const a of document.links) {
          const url = new URL(a.href);
          if(url.origin!==location.origin) continue;
          if(url.hash && url.pathname===location.pathname && !document.getElementById(url.hash.slice(1)))
            issues.push("anchor "+url.hash);
          hrefs.push(url.pathname+url.search);
        }
        return {issues,hrefs};
      });
      inspected++;
      issues.forEach(i=>failures.add(label+" "+i));
      hrefs.forEach(h=>links.add(h));
      if (path==="/" || ([390,1440].includes(width) && ["/team","/services","/project/kamal-palace","/contact-us","/about","/blog"].includes(path))) {
        await page.screenshot({path:output+"/"+width+(path==="/"?"-home":path.replaceAll("/","-"))+".png"});
      }
      if ([390,1440].includes(width)) await scan(page,label);
      if(path==="/") {
        const trace = page.locator(".trace-switch");
        assert.equal(await trace.getAttribute("aria-expanded"),"true");
        await trace.press("Enter");
        assert.equal(await trace.getAttribute("aria-expanded"),"false");
        assert(await page.locator("#cut").isHidden());
        await trace.press("Space");
        assert.equal(await trace.getAttribute("aria-expanded"),"true");
        assert(await page.locator("#cut").isVisible());
      }
      if(path==="/" && width<=900) {
        await page.locator("#menu").press("Enter");
        await page.keyboard.press("Tab");
        assert(await page.locator("#nav a:focus").count());
        if(width===390) await page.screenshot({path:output+"/menu.png"});
        await page.keyboard.press("Escape");
        assert(await page.locator("#menu:focus").count());
      }
    }
    if ([390,1440].includes(width)) {
      await page.goto("/contact-us/consultation");
      await page.locator("form button").click();
      await page.locator('[role="alert"]').waitFor();
      await page.locator(".error").first().press("Enter");
      assert(await page.locator("#id_name:focus").count());
      const rect = await page.locator('label[for="id_name"]').boundingBox();
      assert(rect.y>=0 && rect.y+rect.height<height, "Error link hid its field label");
      await page.screenshot({path:output+"/"+width+"-invalid.png"});
      await scan(page,width+" invalid");
    }
    await page.close();
    console.log(width,inspected,failures.size);
    report();
  }
  for (const url of links) {
    const r=await context.request.get(url,{maxRedirects:0});
    if(r.status()!==200) failures.add(url+" "+r.status());
    await r.dispose();
  }
  console.log("Internal GETs",links.size);
  assert.deepEqual([...failures],[]);
} finally {report(); await browser.close();}