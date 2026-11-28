// Region country borders from world-atlas 50m -> compact GeoJSON.
// Usage: node tools/borders.js vendor data/borders.geojson
const fs = require('fs'), tj = require(require('path').resolve(process.argv[2], 'topojson-client.min.js'));
const topo = JSON.parse(fs.readFileSync(process.argv[2] + '/countries-50m.json'));
const fc = tj.feature(topo, topo.objects.countries);
const B = [-20, 0, 75, 46], SKIP = ['United States of America', 'Kiribati'];
function bb(g){ let a = [1e9, 1e9, -1e9, -1e9]; JSON.stringify(g.coordinates).replace(/-?[\d.]+,-?[\d.]+/g, m => { const [x, y] = m.split(',').map(Number); a = [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)]; }); return a; }
const r = v => Math.round(v * 1000) / 1000;
function rnd(c){ return typeof c[0] === 'number' ? [r(c[0]), r(c[1])] : c.map(rnd); }
const out = fc.features.filter(f => f.geometry && !SKIP.includes(f.properties.name) && (b => b[0] < B[2] && b[2] > B[0] && b[1] < B[3] && b[3] > B[1])(bb(f.geometry)))
  .map(f => ({type:'Feature', properties:{n:f.properties.name}, geometry:{type:f.geometry.type, coordinates:rnd(f.geometry.coordinates)}}));
fs.writeFileSync(process.argv[3], JSON.stringify({type:'FeatureCollection', features:out}));
console.log(out.length, 'countries');
