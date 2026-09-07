const fs = require('fs');
const b64 = fs.readFileSync('_jsx_b64.txt', 'utf8').trim();
const content = Buffer.from(b64, 'base64').toString('utf8');
fs.writeFileSync('AIEnginesTab.jsx', content);
console.log('Written', content.split('\n').length, 'lines');
