const fs=require('fs'),path=require('path'),root=path.resolve(__dirname,'..'),S=require('../components/registry.js');
const css=fs.readFileSync(path.join(root,'design-system/tokens.css'),'utf8')+'\n'+fs.readFileSync(path.join(root,'components/components.css'),'utf8');
if(process.argv.length!==4){console.error('node scripts/build.js config.json output.html');process.exit(2)}
const d=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));fs.mkdirSync(path.dirname(process.argv[3]),{recursive:true});fs.writeFileSync(process.argv[3],S.documentHTML(d,css));
