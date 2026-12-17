import assert from "node:assert/strict";
import { readFileSync, mkdirSync } from "node:fs";
import axe from "axe-core";
import { chromium } from "playwright-core";

const baseURL = process.env.SITE_URL;
assert.equal(new URL(baseURL).hostname, "127.0.0.1");
const browser = await chromium.launch({channel: "chrome"});
try {
  const context = await browser.newContext({baseURL, reducedMotion:"reduce"});
  await context.addCookies([{name:"sessionid",value:readFileSync(0,"utf8"),url:baseURL}]);
  const page = await context.newPage();
  page.setDefaultTimeout(6000);
  const failures = [];
  page.on("pageerror", e => failures.push(e.message));
  page.on("response", r => { if (r.status() >= 400) failures.push(new URL(r.url()).pathname); });
  mkdirSync(".qa", {recursive:true});
  page.on("console",m=>{if (m.type()==="error") failures.push(m.text().slice(0,100));});
  for (const [width,height] of [[1920,1080],[1440,900],[1366,768],[1024,768],[768,1024],
    [430,932],[390,844],[375,812],[360,800],[320,800]]) {
    await page.setViewportSize({width,height});
    await page.goto("/admin/");
    await page.locator(".ne-board").waitFor();
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({path:".qa/admin-"+width+".png",fullPage:true});
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    if ([390,1440].includes(width)) {
      await page.evaluate(axe.source);
      const violations = await page.evaluate(async()=> (await window.axe.run(document,{
        runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]},
      })).violations.map(v=>[v.id,v.nodes[0].target,v.nodes[0].failureSummary]));
      if (violations.length) failures.push({width,violations});
    }
    await page.locator(".ne-banner a").focus();
    await page.keyboard.press("Tab");
    assert(await page.locator(".ne-stats a").first().evaluate(el=>el===document.activeElement));
  }
  await page.setViewportSize({width:1440,height:900});
  await page.locator(".ne-actions a").first().click();
  await page.waitForURL("**/admin/projects/project/add/", {waitUntil:"load"});
  const actions = page.locator('[x-ref="relatedWidgetWrappercategory"]');
  assert.equal(await actions.getAttribute("tabindex"),"0");
  await actions.press("Enter");
  await page.locator("#add_id_category:focus").waitFor();
  assert.equal(await actions.getAttribute("aria-expanded"),"true");
  await page.keyboard.press("Escape");
  await page.locator('[x-ref="relatedWidgetWrappercategory"]:focus').waitFor();
  await page.locator("#add_id_category").waitFor({state:"hidden"});
  await actions.press("Space");
  await page.locator("#add_id_category:focus").waitFor();
  await page.keyboard.press("Enter");
  const popup = page.frameLocator("iframe:visible");
  await popup.locator("#id_title").fill("Sample category");
  await popup.locator("#id_title").press("Tab");
  await popup.locator('button[name="_save"],input[name="_save"]').first().click();
  await page.waitForFunction(()=>document.querySelector("#id_category").value);
  await page.locator("iframe:visible").waitFor({state:"hidden"});
  assert.equal(await page.locator("#id_category option:checked").innerText(),"Sample category");
  await page.locator("#id_title").fill("Sample practice");
  await page.keyboard.press("Tab");
  assert.equal(await page.inputValue("#id_slug"),"sample-practice");
  await page.goto("/admin/projects/project/");
  await page.getByRole("link",{name:/Kamal Palace/}).first().click();
  assert.equal(await page.locator(".ne-thumb").count(),5);
  await page.evaluate(()=>document.querySelectorAll(".ne-thumb").forEach(img=>img.loading="eager"));
  await page.waitForFunction(()=>[...document.querySelectorAll(".ne-thumb")].every(img=>img.naturalWidth));
  const photo = page.locator('#images-group strong[role="button"]');
  assert.equal(await photo.count(),5);
  assert.equal(await photo.first().getAttribute("aria-expanded"),"false");
  await photo.first().press("Enter");
  await page.locator("#id_images-0-position").fill("17");
  assert.equal(await photo.first().getAttribute("aria-expanded"),"true");
  await page.locator("#images-group .add-row a, #images-group a.add-row").first().click();
  await page.locator("#id_images-5-title").waitFor();
  await page.locator('button[name="_save"],input[name="_save"]').first().click();
  await page.waitForURL("**/admin/projects/project/");
  await page.getByRole("link",{name:/Kamal Palace/}).first().click();
  assert.equal(await page.locator('#images-group input[value="17"]').count(),1);
  assert.deepEqual(failures,[]);
} finally {
  await browser.close();
}