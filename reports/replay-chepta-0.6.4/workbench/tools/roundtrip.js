// usage: node roundtrip.js <project0.json> <outdir> [solveWaitS]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [, , p0, outdir, solveWait] = process.argv;
fs.mkdirSync(outdir, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1500, height: 950 } });
  await ctx.addInitScript(() => { try { delete window.showSaveFilePicker; window.showSaveFilePicker = undefined; } catch (e) {} });
  const p = await ctx.newPage();
  const log = [];
  p.on('console', m => { if (m.type() === 'error') log.push('console error: ' + m.text().slice(0, 300)); });
  p.on('pageerror', e => log.push('page error: ' + e.message.slice(0, 300)));
  await p.goto('file:///tmp/claude-0/s/226306656182/scratchpad/wb/workbench.html');
  await p.waitForTimeout(2500);
  async function openDrawer() {
    const c = p.locator('button:visible', { hasText: /^\s*Project\s*$/ }).first();
    if (await c.count()) await c.click(); else await p.locator('[data-fk="util-project"]').first().click({ force: true });
    await p.waitForTimeout(800);
  }
  async function openFile(file, tag) {
    await openDrawer();
    await p.waitForSelector('[data-fk="proj-file"]', { state: 'attached' });
    await p.setInputFiles('[data-fk="proj-file"]', file);
    await p.waitForTimeout(3000);
    const txt = await p.textContent('body');
    const m = txt.match(/(Opened [^.]*\.[^.]*\.|Not opened:[^\n]{0,300})/);
    log.push(`${tag}: ${m ? m[0] : 'no open message found'}`);
    await p.screenshot({ path: path.join(outdir, `${tag}.png`) });
  }
  async function save(tag) {
    if (!(await p.locator('[data-fk="proj-save"]:visible').count())) await openDrawer();
    await p.locator('[data-fk="proj-save"]:visible').first().waitFor();
    const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.locator('[data-fk="proj-save"]:visible').first().click()]);
    const f = path.join(outdir, `${tag}.chepta.json`);
    await dl.saveAs(f);
    log.push(`${tag}: saved ${dl.suggestedFilename()} -> ${f}`);
    return f;
  }
  async function closeDrawer() { await p.keyboard.press('Escape'); await p.waitForTimeout(500); }
  await openFile(p0, 'open-P0');
  await closeDrawer();
  async function waitSolve(tag) {
    const t0 = Date.now(); const until = t0 + Number(solveWait || 0) * 1000;
    await p.waitForTimeout(3000);
    while (Date.now() < until) {
      const busy = await p.evaluate(() => /Solving in the background/.test(document.body.innerText));
      if (!busy) break;
      await p.waitForTimeout(10000);
    }
    const st = await p.evaluate(() => { const t = document.body.innerText; return (t.match(/(Solved[^\n]{0,200}|Not solved[^\n]{0,300}|did not converge[^\n]{0,300}|Solving in the background[^\n]{0,80})/i) || [''])[0] + ' | footer: ' + (t.match(/(Ready[^\n]{0,60}|Error[^\n]{0,200})/) || [''])[0]; });
    log.push(`${tag}: solve wait ${((Date.now() - t0) / 1000).toFixed(0)} s: ${st}`);
    await p.screenshot({ path: path.join(outdir, `${tag}-solved.png`) });
  }
  if (solveWait) await waitSolve('P0');
  const f1 = await save('P1');
  await closeDrawer();
  await openFile(f1, 'open-P1');
  await closeDrawer();
  if (solveWait) await waitSolve('P1');
  await save('P2');
  fs.writeFileSync(path.join(outdir, 'log.txt'), log.join('\n') + '\n');
  console.log(log.join('\n'));
  await b.close();
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
