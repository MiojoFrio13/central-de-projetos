// Confere os projetos da Central: data e histórico de cada um no GitHub e se os links abrem.
// Uso: node scripts/conferir.mjs saida.json   (GITHUB_TOKEN é opcional, mas evita o limite da API)
import {readFileSync,writeFileSync} from 'node:fs';
import vm from 'node:vm';
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
const lista=html.replace(/\r/g,'').match(/const BASE=(\[\n[\s\S]*?\n\]);/);
if(!lista)throw new Error('Não achei a lista BASE no index.html');
const BASE=vm.runInNewContext(lista[1]);
const H={'User-Agent':'central-de-projetos',...(process.env.GITHUB_TOKEN&&{Authorization:`Bearer ${process.env.GITHUB_TOKEN}`})};
const espera=ms=>new Promise(r=>setTimeout(r,ms));
// Links que pedem login não dizem se estão no ar para quem está de fora
const pula=u=>/^https:\/\/claude\.ai\//.test(u)||/-completo$/.test(u);
async function abre(u){
  for(let i=0;i<3;i++){
    try{const r=await fetch(u,{headers:{'User-Agent':'Mozilla/5.0 central-de-projetos'},signal:AbortSignal.timeout(25000)});
      if(r.ok)return true;if([401,403,429].includes(r.status))return null;}catch{}
    await espera(4000);
  }
  return false;
}
// O robô do GitHub não lê os repositórios privados: para eles vale a última conferência feita no PC (dados/status.json)
let antes={};try{antes=JSON.parse(readFileSync(new URL('../dados/status.json',import.meta.url),'utf8')).projetos}catch{}
const projetos={},links={};
for(const p of BASE){
  const g=p.links.map(l=>l.u.match(/^https:\/\/github\.com\/([^/]+\/[^/]+)(?:\/tree\/[^/]+\/(.+))?$/)).find(Boolean);
  if(g){
    const r=await fetch(`https://api.github.com/repos/${g[1]}/commits?per_page=5${g[2]?`&path=${encodeURIComponent(g[2])}`:''}`,{headers:H});
    if(r.ok){const c=(await r.json()).map(x=>({d:x.commit.committer.date,m:x.commit.message.split('\n')[0]}));if(c.length)projetos[p.id]={data:c[0].d,commits:c}}
    else{console.error(`${p.id}: GitHub respondeu ${r.status}${antes[p.id]?'; mantive a data anterior':''}`);if(antes[p.id])projetos[p.id]=antes[p.id]}
    const d=await fetch(`https://api.github.com/repos/${g[1]}/${g[2]?`contents/${g[2]}/README.md`:'readme'}`,{headers:H});
    if(projetos[p.id]&&(d.ok||d.status===404))projetos[p.id].readme=d.ok;
  }
  for(const l of p.links){if(pula(l.u)||/privado/i.test(l.t)||l.u in links)continue;const ok=await abre(l.u);if(ok!==null)links[l.u]=ok;if(ok===false)console.log(`FORA DO AR  ${p.name}: ${l.u}`)}
}
if(!Object.keys(projetos).length)throw new Error('Nenhum projeto respondeu; mantenho os dados anteriores');
writeFileSync(process.argv[2]||'status.json',JSON.stringify({em:new Date().toISOString(),projetos,links},null,1));
console.log(`${Object.keys(projetos).length} projetos, ${Object.keys(links).length} links, ${Object.values(links).filter(x=>!x).length} fora do ar`);
