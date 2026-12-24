// Reads JSON [{tex, display}] from stdin, writes JSON [svgString] to stdout.
const MJ = process.env.MJ_DIR + '/node_modules/mathjax-full/js/';
const {mathjax} = require(MJ + 'mathjax.js');
const {TeX} = require(MJ + 'input/tex.js');
const {SVG} = require(MJ + 'output/svg.js');
const {liteAdaptor} = require(MJ + 'adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require(MJ + 'handlers/html.js');
const {AllPackages} = require(MJ + 'input/tex/AllPackages.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', {InputJax: new TeX({packages: AllPackages}), OutputJax: new SVG({fontCache: 'none'})});
let data = '';
process.stdin.on('data', c => (data += c));
process.stdin.on('end', () => {
  const out = JSON.parse(data).map(({tex, display}) =>
    adaptor.outerHTML(adaptor.firstChild(doc.convert(tex, {display, em: 16, ex: 8, containerWidth: 680}))));
  process.stdout.write(JSON.stringify(out));
});
