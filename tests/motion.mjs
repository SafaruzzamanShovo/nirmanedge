import assert from "node:assert/strict";
import { mkdirSync } from "node:fs";
import { chromium } from "playwright-core";

const baseURL = process.env.SITE_URL || "http://127.0.0.1:8000";
assert.equal(new URL(baseURL).hostname, "127.0.0.1");
const browser = await chromium.launch({channel:"chrome"});
mkdirSync(".qa/motion", {recursive:true});
const errors = [];
async function open(options = {}) {
  const page = await browser.newPage({baseURL, viewport:{width:1440,height:900}, ...options});
  page.setDefaultTimeout(5000);
  page.on("pageerror", err => errors.push(err.message));
  page.on("response", r => { if (r.status() >= 400) errors.push(new URL(r.url()).pathname); });
  return page;
}
const scroll = (page, selector, offset) => page.locator(selector).first().evaluate(
  (el, top) => window.scrollBy({top:el.getBoundingClientRect().top-top,behavior:"instant"}), offset);
const loaded = page => page.evaluate(()=>!!document.querySelector('script[src*="motion.js"]'));
try {
  const page = await open();
  await page.addInitScript(()=>{
    window.shifts = [];
    new PerformanceObserver(list=>list.getEntries().forEach(e=>{
      if (!e.hadRecentInput) window.shifts.push([e.startTime,e.value,e.sources.map(s=>[s.node?.nodeName,s.node?.className,s.previousRect.y,s.currentRect.y])]);
    })).observe({type:"layout-shift",buffered:true});
  });
  await page.goto("/");
  assert.equal(await loaded(page),false);
  const drawingView = page.locator(".trace-switch");
  const divider = page.locator("#cut");
  // The opening sweep runs once, settles on the slider's own position and stays dark on light.
  assert(await page.locator(".cinema.scanning").count());
  assert.equal(await page.locator(".hero-copy h1").evaluate(el=>getComputedStyle(el).color),"rgb(0, 6, 30)");
  await page.waitForFunction(()=>!document.querySelector(".cinema.scanning"));
  assert.equal(await page.locator(".cinema").evaluate(el=>getComputedStyle(el).getPropertyValue("--fraction").trim()),"0.54");
  assert(await divider.isVisible());
  await divider.press("ArrowRight");
  assert.equal(await divider.inputValue(), "55");
  await divider.press("Escape");
  assert(await drawingView.evaluate(el=>el===document.activeElement));
  await drawingView.press("Enter");
  await page.waitForFunction(()=>getComputedStyle(document.querySelector(".outline-study")).opacity==="1");
  await page.screenshot({path:".qa/motion/cover-lines.png"});
  await drawingView.press("Space");
  await page.getByLabel("Next study").click();
  await page.locator(".slide.active:not(.cantilever) img").waitFor();
  await page.getByLabel("Previous study").click();
  await page.locator(".slide.cantilever.active").waitFor();
  assert.equal(await page.locator(".slide.active").count(),1);
  await page.goto("/services");
  await page.locator('[data-group="Review"]').press("Enter");
  assert.equal(await page.locator(".sheet li:visible").count(),3);
  assert.match(await page.locator(".filter-guide").innerText(),/Check existing work/);
  await page.locator(".filters button").first().click();
  assert.equal(await page.locator(".sheet li:visible").count(),10);
  await page.locator(".sheet a").first().hover();
  await page.waitForFunction(()=>getComputedStyle(document.querySelector(".sheet .hi[pathLength]")).animationName==="trace");
  await page.screenshot({path:".qa/motion/service.png"});
  await scroll(page,".drawing",50);
  await page.locator("[data-note]").last().press("Space");
  assert.match(await page.locator("#note").innerText(),/Slab/);
  const toggle = page.locator(".drawing button");
  for (let i=0;i<3;i++) await toggle.press("Enter");
  await page.waitForTimeout(1000);
  assert.equal(await toggle.innerText(),"Show blueprint");
  assert.equal(await page.locator("#slab .roof").evaluate(el=>getComputedStyle(el).fill),"rgb(245, 237, 222)");
  await page.locator(".drawing").screenshot({path:".qa/motion/model.png"});
  // The portfolio has one project near the top, so a short window keeps the reveal below the fold.
  await page.setViewportSize({width:1440,height:420});
  await page.goto("/project");
  await scroll(page,".cover",400);
  await page.waitForFunction(()=>document.querySelector('script[src*="motion.js"]'));
  await page.waitForFunction(()=>document.querySelector(".structure path").style.strokeDasharray);
  await page.locator(".cover img").evaluate(img=>img.decode());
  const cdp = await page.context().newCDPSession(page);
  await cdp.send("Performance.enable");
  const metrics = async()=>Object.fromEntries((await cdp.send("Performance.getMetrics")).metrics.map(m=>[m.name,m.value]));
  const trace = [];
  cdp.on("Tracing.dataCollected", ({value})=>trace.push(...value));
  await cdp.send("Tracing.start",{categories:"devtools.timeline",transferMode:"ReportEvents"});
  const before = await metrics();
  await scroll(page,".cover",24);
  await page.waitForFunction(()=>getComputedStyle(document.querySelector(".elevation")).visibility==="visible");
  await page.waitForFunction(()=>parseFloat(document.querySelector(".structure path").style.strokeDashoffset)<.9);
  await page.waitForTimeout(650);
  await page.screenshot({path:".qa/motion/trace.png"});
  await page.waitForFunction(()=>getComputedStyle(document.querySelector(".elevation")).visibility==="hidden");
  const after = await metrics();
  const done = new Promise(resolve=>cdp.once("Tracing.tracingComplete",resolve));
  await cdp.send("Tracing.end");
  await done;
  const layouts = trace.filter(e=>e.name==="Layout" && e.dur);
  console.log("Longest layout (ms)",Math.max(0,...layouts.map(e=>e.dur))/1000);
  console.log("Reveal layouts",after.LayoutCount-before.LayoutCount,"layout ms",(after.LayoutDuration-before.LayoutDuration)*1000,
    "shifts",await page.evaluate(()=>JSON.stringify(window.shifts)));
  await page.screenshot({path:".qa/motion/final.png"});
  await page.setViewportSize({width:1440,height:900});
  await page.goto("/why-us");
  // The study sits below the client reasons, so its motion loads only on approach.
  await scroll(page,".process",850);
  await page.waitForFunction(()=>document.querySelector(".study img").style.transform);
  const start = await page.locator(".study img").evaluate(img=>img.style.transform);
  await scroll(page,".process",350);
  await page.waitForFunction(()=>parseFloat(document.querySelector(".process li").style.getPropertyValue("--draw"))>0);
  // The first step may already be drawn before the scroll, so wait for the image itself to move.
  await page.waitForFunction(before=>document.querySelector(".study img").style.transform!==before,start);
  await page.emulateMedia({reducedMotion:"reduce"});
  await page.waitForFunction(()=>!document.querySelector(".study img").style.transform);
  await page.goto("/project/kamal-palace");
  assert.equal(await loaded(page),false);
  await page.emulateMedia({reducedMotion:"no-preference"});
  await page.waitForFunction(()=>document.querySelector('script[src*="motion.js"]'));
  await page.locator(".gallery a").first().press("Enter");
  for (const key of ["ArrowRight","ArrowRight","ArrowLeft"]) await page.keyboard.press(key);
  assert.match(await page.locator("dialog span").innerText(),/2 \/ 5/);
  await page.keyboard.press("Escape");
  assert(await page.locator(".gallery a:focus").count());
  await page.goto("/services/structural-design");
  await page.locator(".model-study summary").press("Enter");
  await page.locator(".drawing button").click();
  assert(await page.locator(".drawing.built").count());
  await page.goto("/team");
  await page.locator(".person").first().hover();
  await page.waitForFunction(()=>getComputedStyle(document.querySelector(".person > :first-child")).transform!=="none");
  await page.close();

  for (const javaScriptEnabled of [true,false]) {
    const mobile = await open({javaScriptEnabled,viewport:{width:390,height:844},hasTouch:true});
    await mobile.goto("/");
    if (javaScriptEnabled) {
      const slider = mobile.locator("#cut");
      await slider.tap({position:{x:80,y:28}});
      assert(Number(await slider.inputValue()) < 40);
      await mobile.locator("#menu").tap();
      await mobile.keyboard.press("Escape");
      assert(await mobile.locator("#menu:focus").count());
    } else {
      assert.equal(await mobile.locator("#cut").isVisible(),false);
      await mobile.locator(".fallback-menu summary").tap();
      assert(await mobile.locator("#nav").isVisible());
      assert.equal(await mobile.locator("#cut").isVisible(),false);
      await mobile.locator(".fallback-menu summary").tap();
    }
    assert.equal(await mobile.locator(".slides a:visible").count(),10);
    await mobile.goto("/project");
    await mobile.locator(".cover").scrollIntoViewIfNeeded();
    assert.equal(await loaded(mobile),false);
    assert.equal(await mobile.locator(".elevation").isVisible(),false);
    await mobile.locator(".cover").tap();
    await mobile.waitForURL("**/project/kamal-palace");
    if (!javaScriptEnabled) {
      await mobile.locator(".gallery a").first().tap();
      await mobile.waitForURL("**/*.webp");
    }
    await mobile.close();
  }
  assert.deepEqual(errors,[]);
} finally { await browser.close(); }