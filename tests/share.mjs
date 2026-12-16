// Render the original brand card locally with the same licensed fonts as the site.
import { chromium } from "playwright-core";
import { readFileSync } from "node:fs";
const browser = await chromium.launch({channel:"chrome"});
try {
  const page = await browser.newPage({viewport:{width:1200,height:630}});
  const font = readFileSync("static/concepts/manrope-latin-wght-normal.woff2").toString("base64");
  const mark = readFileSync("static/mark.svg").toString("base64");
  const drawing = readFileSync("static/office/frame.svg").toString("base64");
  await page.setContent(`<style>
    @font-face{font-family:Manrope;src:url(data:font/woff2;base64,${font})}
    body{margin:0;padding:72px;color:white;font:600 47px Manrope;
      background:linear-gradient(#79f8e810 1px,transparent 1px),linear-gradient(90deg,#79f8e810 1px,transparent 1px),#081b30;background-size:48px 48px}
    header{display:flex;align-items:center;gap:20px;font-weight:800;letter-spacing:-2px}
    h1{font-size:91px;letter-spacing:-4px;line-height:1.05;margin:74px 0 54px}
    p{font:26px monospace;color:#79f8e8;letter-spacing:2px}
    p:before{content:"";display:inline-block;width:62px;height:3px;background:#ff8946;vertical-align:middle;margin-right:22px}
    aside{position:absolute;bottom:-35px;left:610px}
  </style><header><img width="64" src="data:image/svg+xml;base64,${mark}">NirmanEdge</header>
  <h1>Engineering<br>Consultants</h1><p>CUMILLA, BANGLADESH</p>
  <aside><img width="930" src="data:image/svg+xml;base64,${drawing}"></aside>`);
  await page.evaluate(()=>document.fonts.ready);
  await page.screenshot({path:"static/images/share.jpg",quality:92});
} finally { await browser.close(); }