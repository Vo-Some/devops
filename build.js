// "Build" step: creates dist/ with a result file that CI uploads as an artifact
const fs = require('fs');
const { greet } = require('./index');

fs.mkdirSync('dist', { recursive: true });
fs.writeFileSync('dist/result.txt', `build ok\n${greet('CI')}\nbuilt at ${new Date().toISOString()}\n`);
console.log('Build finished: dist/result.txt');
