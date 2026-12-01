// Availability is a transport check, not a claim that PDF rendering succeeded.
export async function readerAvailability570(request=globalThis.fetch){
 const paths=['/vendor/pdfjs/pdf.mjs','/vendor/pdfjs/pdf.worker.mjs'];
 const checks=await Promise.all(paths.map(async path=>{try{const r=await request(path,{method:'HEAD',cache:'no-store',signal:AbortSignal.timeout(5000)});return r.ok&&/^(text|application)\/(javascript|ecmascript)\b/i.test(r.headers.get('content-type')||'')&&Number(r.headers.get('content-length'))>0;}catch{return false;}}));
 return {id:'reader',title:'Lector PDF avanzado',state:checks.every(Boolean)?'ready':'pending',detail:checks.every(Boolean)?'Motor y worker accesibles. Falta comprobar el renderizado de un PDF real.':'Vista básica disponible según el navegador. El motor avanzado no está instalado o no es accesible; instalación opcional en la Mac: npm run lector:instalar.'};
}
// Limit huge PDF pages before allocating canvas pixels (max dimension and area).
export function pdfScale570(width,height){
 if(!Number.isFinite(width)||!Number.isFinite(height)||width<=0||height<=0)throw Error('Dimensiones de PDF no válidas.');
 const scale=Math.min(1.35,4095/width,4095/height,Math.sqrt(7_990_000/width/height));
 if(!Number.isFinite(scale)||scale<=0)throw Error('Dimensiones de PDF no válidas.');return scale;
}

// CSS layout is independent of the backing bitmap. Bound memory for Safari.
export function pdfLayout571(width,height,{availableWidth=800,availableHeight=900,fit='width',zoom=100,dpr=1,quality='auto'}={}){
 if(![width,height,availableWidth,availableHeight].every(v=>Number.isFinite(v)&&v>0))throw Error('Dimensiones de lectura no válidas.');
 const z=Math.max(.5,Math.min(3,(Number(zoom)||100)/100));
 const cssScale=Math.min(availableWidth/width,fit==='page'?availableHeight/height:Infinity)*z;
 const cssWidth=width*cssScale,cssHeight=height*cssScale;
 const density=Math.max(1,Math.min(4,Number(dpr)||1));
 const target=quality==='max'?Math.max(3,density):quality==='high'?Math.max(2,Math.min(3,density)):Math.min(2,density);
 const scale=Math.min(cssScale*target,4095/width,4095/height,Math.sqrt(7_990_000/width/height));
 if(![cssWidth,cssHeight,scale].every(v=>Number.isFinite(v)&&v>0))throw Error('Dimensiones de lectura no válidas.');
 return {cssWidth,cssHeight,scale,pixelWidth:Math.ceil(width*scale),pixelHeight:Math.ceil(height*scale),limited:scale<cssScale*target*.999};
}
