import assert from "node:assert/strict";
import { chromium } from "playwright-core";

const browser = await chromium.launch({channel:"chrome"});
console.log(browser.version());
try {
  for (const key of "abc") {
    const url = "http://127.0.0.1:8000/concept-" + key + "/";
    for (const width of [1440,390,320,768,800,801,844,1024]) {
      const page = await browser.newPage({
        viewport:{width,height:width===844?390:width===390?844:900},
        hasTouch:width<801, reducedMotion:"reduce"
      });
      const errors = [];
      page.on("pageerror", e => errors.push(e.message));
      assert.equal((await page.goto(url)).status(),200);
      await page.evaluate(()=>document.fonts.ready);
      const overflow = await page.evaluate(()=>document.documentElement.scrollWidth - innerWidth);
      assert.equal(overflow,0,key+width+" overflow "+overflow);
      if ([1440,390].includes(width)){
        const path = ".qa/"+key+"-"+width;
        await page.screenshot({path:path+".png"});
        await page.screenshot({path:path+"-full.png",fullPage:true});
        await page.keyboard.press("Tab");
        assert(await page.locator(".skip:focus").count());
        if (width===390){
          await page.locator(".menu").tap();
          await page.keyboard.press("Escape");
          assert(await page.locator(".menu:focus").count());
          await page.locator(".menu").tap();
          await page.locator("nav a").first().tap();
          assert(page.url().endsWith("#practice"));
          await page.evaluate(()=>scrollTo(0,0));
        }
        if(key==="a"){
          await page.getByLabel("Next image").click();
          assert.equal(await page.locator("#counter").innerText(),"02");
          await page.getByLabel("Previous image").click();
        }
        if(key==="b"){
          await page.locator(".sort").click();
          assert.match(await page.locator("summary").first().innerText(),/Architectural/);
          await page.locator(".sort").click();
          assert.match(await page.locator("summary").first().innerText(),/Structural/);
        }
        if(key==="c"){
          for(const m of await page.locator("[data-note]").all()){
            if(width===390) await m.tap();
            await m.focus();
            await page.keyboard.press("Enter");
            assert.equal(await page.locator("#note").innerText(),await m.getAttribute("data-note"));
          }
          await page.getByText("Reveal building").click();
          assert(await page.locator(".built").count());
          await page.screenshot({path:path+"-built.png"});
        }
        await page.locator("summary").first().click();
        assert(await page.locator("details[open] p").first().isVisible());
        assert.equal(await page.locator("details").count(),10);
        assert.deepEqual(errors,[]);
      }
      await page.close();
    }
    const plain=await browser.newPage({javaScriptEnabled:false,viewport:{width:320,height:720}});
    await plain.route("**/*.png",r=>r.abort());
    await plain.goto(url);
    assert(await plain.locator("nav").isVisible());
    assert(await plain.locator("h1").isVisible());
    await plain.close();
    const motion=await browser.newPage();
    await motion.goto(url);
    if(key==="c"){
      await motion.locator("[data-note]").first().click();
      await motion.locator("figure button").click();
      await motion.locator("figure button").click();
      assert.equal(await motion.locator("figure button").textContent(),"Reveal building");
    }
    await motion.close();
    console.log(key,"passed");
  }
} finally {await browser.close()}