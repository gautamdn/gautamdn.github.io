import {build} from 'esbuild';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
await mkdir('../assets/gautam-city',{recursive:true});
await build({entryPoints:['city.js'],bundle:true,minify:true,legalComments:'inline',format:'iife',outfile:'../assets/gautam-city/city.bundle.js'});
await writeFile('../index.html',await readFile('index.template.html','utf8'));
