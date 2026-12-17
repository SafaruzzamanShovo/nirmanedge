import assert from "node:assert/strict";
import { chromium } from "playwright-core";

const browser = await chromium.launch({channel: "chrome"});
const baseURL = process.env.SITE_URL || "http://127.0.0.1:8000";
const paths = ["/", "/about", "/services", "/services/structural-design",
  "/project", "/project/kamal-palace", "/team", "/advisor", "/why-us",
  "/contact-us", "/contact-us/consultation", "/blog", "/blog/writing-a-project-brief"];
const failures = [];
if (!["localhost","127.0.0.1"].includes(new URL(baseURL).hostname)) throw Error("Local preview only");
try {
  console.log(browser.version());
  for (const width of [1440, 390, 768, 320, 900, 901, 1024, 844]) {
    const page = await browser.newPage({baseURL, viewport:{width, height:width===844?390:width===390?844:900},
      hasTouch:width<901, reducedMotion:"reduce"});
    page.setDefaultTimeout(4000);
    page.on("pageerror",e=>failures.push(e.message));
    page.on("response",r=>{if(r.status()>=400) failures.push(r.url());});
    for(const path of paths){
      const response=await page.goto(path);
      assert.equal(response.status(),200);
      await page.evaluate(async()=>{
        document.querySelectorAll("img[loading]").forEach(img=>img.loading="eager");
        await document.fonts.ready;
      });
      assert.equal(await page.locator("h1").count(),1);
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
      if(overflow>0) failures.push([width,path,overflow]);
      if([390,768,1440].includes(width)){
        await page.evaluate(()=>Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode())));
        const name=".qa/backend/"+width+(path.replaceAll("/","-")||"-");
        await page.screenshot({path:name+".png",fullPage:true});
        if(path==="/") await page.screenshot({path:name+"hero.png"});
      }
    }
    console.log(width,failures);
    if([390,768,1440].includes(width)){
      await page.goto("/");
      await page.keyboard.press("Tab");
      assert(await page.locator(".skip:focus").count());
      if(width<=900){
        await page.locator("#menu").tap();
        await page.keyboard.press("Escape");
        assert(await page.locator("#menu:focus").count());
        await page.locator("#menu").tap();
        await page.locator('#nav a[href="/services"]').tap();
        await page.waitForURL("**/services");
        await page.goto("/");
      }
      await page.getByLabel("Next study").click();
      assert.equal(await page.locator("#count").innerText(),"02");
      const names=page.locator("[data-stage] .names button");
      if(width===1440){
        await names.nth(6).click();
        await page.waitForFunction(()=>document.querySelector("[data-stage] article.on h3").textContent==="Soil Investigation");
        assert.equal(await page.locator("[data-stage] article:not([inert])").count(),1);
      } else assert.equal(await page.locator("[data-stage] article:not([inert])").count(),10);
      await page.goto("/services");
      await page.locator(".filters button").last().click();
      assert.equal(await page.locator(".sheet li:visible").count(),3);
      const service=await page.locator(".sheet a:visible").first().getAttribute("href");
      await page.locator("[data-note]").first().scrollIntoViewIfNeeded();
      await page.locator("[data-note]").first().press("Enter");
      assert.match(await page.locator("#note").innerText(),/Roof/);
      await page.locator(".drawing button").click();
      assert(await page.locator(".built").count());
      await page.goto(service);
      await page.locator('a[href*="?service="]').click();
      assert.equal(await page.locator("select").inputValue(),"soil-investigation");
      await page.locator("form button").click();
      assert.equal(await page.locator(".errorlist").count(),3);
      if (process.env.DJANGO_TEST_SERVER === "1") {
        await page.locator("#id_name").fill("Demo");
        await page.locator("#id_email").fill("demo@example.com");
        await page.locator("#id_message").fill("Example only, for browser tests.");
        await page.locator("form button").click();
        await page.locator(".confirmation").waitFor();
        assert.match(await page.locator(".confirmation").innerText(), /received your enquiry/);
      }
      await page.goto("/contact-us");
      const chat=page.locator(".direct .whatsapp");
      assert(await chat.isVisible());
      assert.match(await chat.getAttribute("href"),/^https:\/\/wa\.me\/\d+\?text=Hello%20NirmanEdge/);
      await page.goto("/project/kamal-palace");
      await page.locator(".gallery a").first().click();
      await page.keyboard.press("ArrowLeft");
      assert.match(await page.locator("dialog span").innerText(),/5 \/ 5/);
      await page.screenshot({path:".qa/backend/"+width+"-lightbox.png"});
      await page.keyboard.press("Escape");
      assert(await page.locator(".gallery a:focus").count());
    }
    await page.close();
  }
  assert.deepEqual(failures,[]);
} finally { await browser.close(); }