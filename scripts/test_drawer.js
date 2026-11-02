
const puppeteer = require('puppeteer-core');
const fs = require('fs');

(async () => {
    const browser = await puppeteer.launch({
        executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
        args: ['--window-size=1920,1080', '--no-sandbox', '--disable-setuid-sandbox']
    });
    const page = await browser.newPage();
    await page.setViewport({ width: 1920, height: 1080 });
    await page.goto('http://localhost:8000/tv-home/web/index.html?mock=1&alone=1&lang=pt', { waitUntil: 'networkidle0' });
    await page.waitForTimeout(1000);
    // Expand drawer
    await page.evaluate(() => {
        window.tv && window.tv.testExpand();
    });
    await page.waitForTimeout(500);
    await page.screenshot({ path: 'C:/Users/Trick/.gemini/antigravity/brain/8660abef-f9a6-4629-8eb2-83829ce5b728/panoramic_apps_drawer_preview.png' });
    await browser.close();
    console.log('Screenshot taken!');
})();
