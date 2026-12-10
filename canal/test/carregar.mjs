import vm from 'node:vm';import fs from 'node:fs';
const dir=new URL('../personagens/',import.meta.url);
export function carregar(...arquivos){const ctx=vm.createContext({});
 for(const a of ['lib.js',...arquivos])vm.runInContext(fs.readFileSync(new URL(a,dir),'utf8').replace(/^const /gm,'var ').replace(/^function /gm,'var _f=function ').replace(/var _f=function (\w+)/g,'var $1=function '),ctx);
 return ctx}
