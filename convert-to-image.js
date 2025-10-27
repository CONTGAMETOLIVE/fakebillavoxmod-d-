const puppeteer = require('puppeteer');
const path = require('path');

async function convertHtmlToImage() {
    console.log('Starting conversion...');
    
    const browser = await puppeteer.launch({
        headless: true,
        args: ['--no-sandbox', '--disable-setuid-sandbox']
    });
    
    try {
        const page = await browser.newPage();
        
        // Set viewport to 1920x1080
        await page.setViewport({
            width: 1920,
            height: 1080,
            deviceScaleFactor: 1
        });
        
        // Load the HTML file
        const htmlPath = path.join(__dirname, 'suvip-banner-horizontal.html');
        await page.goto(`file://${htmlPath}`, {
            waitUntil: 'networkidle0'
        });
        
        // Wait for animations to settle
        await page.waitForTimeout(2000);
        
        // Take screenshot
        await page.screenshot({
            path: 'suvip-banner-1920x1080.png',
            fullPage: false,
            type: 'png'
        });
        
        console.log('✅ Banner converted successfully!');
        console.log('📁 Output file: suvip-banner-1920x1080.png');
        
    } catch (error) {
        console.error('❌ Error converting banner:', error);
    } finally {
        await browser.close();
    }
}

// Check if Puppeteer is available
try {
    require.resolve('puppeteer');
    convertHtmlToImage();
} catch (e) {
    console.log('📦 Puppeteer not found. Installing...');
    console.log('💡 Run: npm install puppeteer');
    console.log('💡 Then run: node convert-to-image.js');
}