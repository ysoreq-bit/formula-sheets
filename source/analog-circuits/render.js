// Usage: node render.js in.html out.html  — replaces $$..$$ and $..$ with KaTeX HTML
const fs = require('fs');
const katex = require('/home/claude/pdfwork/web/node_modules/katex');
let src = fs.readFileSync(process.argv[2], 'utf8');
src = src.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => katex.renderToString(t, {displayMode: true, throwOnError: true}));
src = src.replace(/\$([^$]+?)\$/g, (_, t) => katex.renderToString(t, {displayMode: false, throwOnError: true}));
fs.writeFileSync(process.argv[3], src);
