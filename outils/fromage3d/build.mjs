import * as esbuild from 'esbuild';
import path from 'path';
const src = path.resolve('node_modules/three/src/Three.js');
await esbuild.build({
  entryPoints: ['src/fromage.js'], bundle: true, minify: true, format: 'iife', target: 'es2018',
  legalComments: 'none', outfile: '../../js/fromage-3d.min.js', treeShaking: true,
  plugins: [{ name: 'three-src', setup(b) { b.onResolve({ filter: /^three$/ }, () => ({ path: src })); } }],
});
