// Run from the organisation repository with Node 22, Git and npm.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import assert from 'node:assert/strict';
import './check.mjs';
const pins = JSON.parse(fs.readFileSync(new URL('./baseline.json',import.meta.url)));
const root = fs.mkdtempSync(path.join(os.tmpdir(),'addons-bundle-'));
const local = process.env.ADDON_ROOT;
const seen = new Map();
const run = (cmd,args,cwd=root) => execFileSync(cmd,args,{cwd,stdio:'inherit'});
try {
  for (const repo of ['ui-toolkit','app-basis-tools','app-sql-console','abap-cloud-gui','app-admin-cockpit','app-interface-monitor']) {
    const {commit} = pins.find(r=>r.repo===repo);
    const home = local ? path.resolve(local,repo) : path.join(root,repo);
    if (!local) {
      run('git',['init','-q',repo]);
      run('git',['fetch','--depth=1','https://github.com/abap2UI5-addons/'+repo,commit],home);
      run('git',['checkout','--detach','FETCH_HEAD'],home);
    }
    const src = path.join(home,'src');
    for (const file of fs.readdirSync(src,{recursive:true})) {
      const name = path.basename(file).toLowerCase();
      if (!/\.(clas|intf|tabl|dtel|doma|ttyp|msag|enqu)\.xml$/.test(name)) continue;
      assert.ok(!seen.has(name), name+' occurs in '+seen.get(name)+' and '+repo);
      seen.set(name,repo);
    }
    fs.cpSync(src,path.join(root,'src',repo),{recursive:true,filter:f=>!f.endsWith('.testclasses.abap')});
  }
  console.log(seen.size+' repository objects checked for collisions');
  for (const version of ['v750','Cloud']) {
    const config = {
      // The native SQL package is Standard only. Use the shared 702/Cloud API intersection.
      global:{files:'/src/**/*.*',exclude:version==='Cloud'?['/src/app-sql-console/02/']:[]},
      dependencies:[
        {url:'https://github.com/abapedia/steampunk-2305-api-intersect-702',folder:'/api-'+version,files:'/src/**/*.*'},
        {url:'https://github.com/abap2UI5/abap2UI5',branch:pins.find(row => row.repo === 'ui-toolkit').core,folder:'/core',files:'/src/0[0-2]/**/*.*'}
      ],
      syntax:{version,errorNamespace:'^(Z|Y|LCL_|LIF_)'},
      rules:{check_syntax:true,check_ddic:true,parser_error:true,implement_methods:true,unknown_types:true}
    };
    fs.writeFileSync(path.join(root,'abaplint.json'),JSON.stringify(config));
    run('npx',['--yes','--package=@abaplint/cli@2.120.149','abaplint','abaplint.json']);
  }
} finally {
  fs.rmSync(root,{recursive:true,force:true});
}
