// The server session, not billing demos or profile settings, establishes access.
export const tiers9951=Object.freeze({free:0,premium:1,pro:2});
export const features9951=Object.freeze([
 {id:'essential',label:'Apuntes, edición, biblioteca, PDF, respaldos y sincronización',tier:'free',state:'available'},
 {id:'manual',label:'Agenda, concentración, repaso y herramientas locales',tier:'free',state:'available'},
 {id:'fonts',label:'Importar fuentes personalizadas',tier:'premium',state:'available',action:'font-import',alternative:'Puedes seguir usando las fuentes incorporadas y las fuentes de tus apuntes existentes.'},
 {id:'word',label:'Exportación avanzada a Word',tier:'premium',state:'available',action:'export-docx',alternative:'Puedes compartir texto, imprimir en PDF o descargar tu respaldo.'},
 {id:'batch',label:'Exportación simultánea de apuntes',tier:'premium',state:'available',action:'k312-batch',alternative:'Puedes exportar cada apunte o descargar una copia de seguridad completa.'},
 {id:'cloud',label:'Kiremi en la nube',tier:'premium',state:'pilot',alternative:'Puedes utilizar las herramientas locales sin consumir IA.'},
 {id:'advanced',label:'Mayor capacidad de IA, audio e investigación',tier:'pro',state:'planned'},
 {id:'automation',label:'Procesamiento de varios recursos y automatizaciones de alto volumen',tier:'pro',state:'planned'}
].map(Object.freeze));
export function tier9951(session,authenticated=false,founder=false,now=Date.now()){
 if(authenticated&&founder)return 'pro';
 const a=session?.access;
 if(!authenticated||!a?.active||!Number.isFinite(a.end)||a.end<=now)return 'free';
 // Pro is not commercially enabled. Legacy verified passes and trials are Premium.
 return ['trial','day','week','fortnight','month','quarter','semester','year'].includes(a.plan)?'premium':'free';
}
export const actionFeature9951=action=>features9951.find(f=>f.action===action);
export const permits9951=(tier,feature)=>!feature||feature.state!=='planned'&&tiers9951[tier]>=tiers9951[feature.tier];
