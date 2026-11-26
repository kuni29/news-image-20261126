// Screenshot design.html at exactly 1024x1024 and save it as entry.png.
// Local helper only: the grader runs main.py, never this file.
// Usage: node render.mjs
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { createRequire } from 'node:module';

const here = dirname(fileURLToPath(import.meta.url));
const pkg = new URL('../token-radar-tools/package.json', import.meta.url);
const load = createRequire(pkg);
const puppeteer = load('puppeteer-core');

const chromePath = join(
  process.env.HOME,
  'workspace/makefun/token-radar-tools/chrome/linux-157.0.8103.78/chrome-linux64/chrome',
);

const browser = await puppeteer.launch({
  executablePath: chromePath,
  headless: 'new',
  args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1'],
});
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1024, height: 1024 });
  await page.goto('file://' + join(here, 'design.html'), { waitUntil: 'networkidle0', timeout: 30000 });
  await new Promise((resolve) => setTimeout(resolve, 500));
  const out = join(here, 'entry.png');
  await page.screenshot({ path: out, type: 'png' });
  console.log('saved ' + out);
} finally {
  await browser.close();
}
