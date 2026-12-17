// Render the share card locally from the company mark, the cover and the site fonts.
import { chromium } from "playwright-core";
import { readFileSync } from "node:fs";
const data = (path, type) => `data:${type};base64,${readFileSync(path).toString("base64")}`;
const browser = await chromium.launch({channel:"chrome"});
try {
  const page = await browser.newPage({viewport:{width:1200,height:630}});
  const mark = readFileSync("templates/parts/mark.html", "utf8").replace(/{#.*?#}/, "");
  await page.setContent(`<style>
    @font-face{font-family:Archivo;src:url(${data("static/fonts/archivo-latin-wdth-normal.woff2", "font/woff2")});font-weight:100 900;font-stretch:62% 125%}
    @font-face{font-family:Ubuntu;src:url(${data("static/fonts/ubuntu-latin-700-normal.woff2", "font/woff2")});font-weight:700}
    body{margin:0;height:630px;box-sizing:border-box;padding:64px 70px;color:#00061e;background:url(${data("static/images/cover-1774.webp", "image/webp")}) 0 50%/auto 108% no-repeat}
    header{display:flex;align-items:center;gap:20px;font:700 45px/1 Ubuntu;color:#0b7fb3}
    header small{display:block;font-size:18px;letter-spacing:1.4px;color:#00061e;margin-top:8px}
    svg{height:96px}.sky{fill:#28aae1}.frame{fill:#00061e}
    h1{font:640 66px/1 Archivo;font-stretch:112%;letter-spacing:-3px;margin:104px 0 0}
    p{font:500 27px/1.4 Archivo;margin:30px 0 0}
  </style><header>${mark}<span>NIRMANEDGE<small>ENGINEERING CONSULTANTS</small></span></header>
  <h1>Where vision<br>meets foundation</h1><p>Cumilla, Bangladesh</p>`);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({path:"static/images/share.jpg",quality:92});
} finally { await browser.close(); }
