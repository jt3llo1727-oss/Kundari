// ECB informational reference rates, not transaction quotes. No personal information leaves the server.
const url='https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml';
export function parseFx910(xml,now=Date.now()){
 if(typeof xml!=='string'||xml.length>65536)throw Error('Invalid exchange-rate document');
 const date=xml.match(/<Cube\s+time=['"](\d{4}-\d{2}-\d{2})['"]\s*>/)?.[1];
 const time=Date.parse(date+'T00:00:00Z');if(!Number.isFinite(time)||new Date(time).toISOString().slice(0,10)!==date||time>now+86400000||now-time>7*86400000)throw Error('Exchange-rate date unavailable');
 const rates={EUR:1};for(const match of xml.matchAll(/<Cube\s+currency=['"]([A-Z]{3})['"]\s+rate=['"](\d+(?:\.\d+)?)['"]\s*\/>/g)){const rate=Number(match[2]);if(rate>0&&Number.isFinite(rate))rates[match[1]]=rate;}
 if(!rates.MXN||Object.keys(rates).length<3)throw Error('Exchange-rate base missing');return {date,rates,source:'ECB',base:'EUR'};
}
export function createFx910({fetcher=fetch,clock=Date.now}={}){let cache,until=0,pending;return async(req,res,path)=>{if(path!=='/api/region910/rates')return false;const send=(status,data)=>{res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});res.end(JSON.stringify(data));};if(req.method!=='GET'||req.headers['sec-fetch-site']==='cross-site'){send(403,{error:'Solicitud no autorizada.'});return true;}try{if(clock()>=until){pending??=(async()=>{try{const r=await fetcher(url,{redirect:'error',signal:AbortSignal.timeout(5000),headers:{Accept:'application/xml'}});if(!r.ok)throw Error('FX unavailable');cache=parseFx910(await r.text(),clock());until=clock()+3600000;}finally{pending=null;}})();await pending;}send(200,cache);}catch{until=0;send(503,{error:'Cotización no disponible. Los precios se mantienen en MXN.'});}return true;};}
