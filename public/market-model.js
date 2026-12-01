import {design36} from './templates36.js';
import {aeCallout,aeChart,aeFlow,aeHeading} from './advanced-editor.js';
// Portable, local resource packages. No account, payment or publication authority.
export const RESOURCE_TYPES=Object.freeze({note:'Apunte',template:'Plantilla',collection:'Colección',deck:'Flashcards',sticker:'Sticker'});
export const MAX_PACKAGE=6*1024*1024;
const str=(x,n)=>typeof x==='string'?x.trim().slice(0,n):'';
const color=x=>/^#[a-f0-9]{6}$/i.test(x)?x:'#5a0f14';
export function cleanResource(raw,cleanHtml=x=>x){if(!raw||typeof raw!=='object'||!Object.hasOwn(RESOURCE_TYPES,raw.kind))throw Error('Tipo de recurso no compatible.');const title=str(raw.title,120),author=str(raw.author,80);if(!title||!author)throw Error('Se requiere título y autor.');const price=Number(raw.price??0);if(!Number.isFinite(price)||price<0||price>99999||Math.round(price*100)!==price*100&&Math.abs(Math.round(price*100)-price*100)>1e-7)throw Error('Precio de referencia inválido.');const r={kind:raw.kind,title,author,description:str(raw.description,1000),subject:str(raw.subject,80),price,color:color(raw.color),license:str(raw.license,150)||'Permiso del autor para uso personal'};if(['note','template','collection'].includes(r.kind)){const a=raw.documents;if(!Array.isArray(a)||!a.length||a.length>(r.kind==='collection'?20:1))throw Error('Cantidad de documentos inválida.');r.documents=a.map(d=>{if(!d||typeof d.html!=='string'||d.html.length>500000)throw Error('Documento inválido o demasiado grande.');return {title:str(d.title,120)||'Sin título',html:cleanHtml(d.html)};});}else if(r.kind==='deck'){if(!Array.isArray(raw.cards)||!raw.cards.length||raw.cards.length>500)throw Error('El paquete debe incluir de 1 a 500 tarjetas.');r.cards=raw.cards.map(c=>{const front=str(c?.front,8000),back=str(c?.back,8000);if(!front||!back)throw Error('Tarjeta sin pregunta o respuesta.');return {front,back};});}else{if(typeof raw.image!=='string'||raw.image.length>2000000||!/^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(raw.image))throw Error('Sticker no válido (PNG, JPG o WebP, máximo 1.4 MB).');r.image=raw.image;}return r;}
export function encodePackage(raw,cleanHtml){const result=JSON.stringify({format:'kundari-resource',version:1,resource:cleanResource(raw,cleanHtml)});if(new TextEncoder().encode(result).length>MAX_PACKAGE)throw Error('Paquete demasiado grande (máximo 6 MiB).');return result;}
export function decodePackage(text,cleanHtml){if(typeof text!=='string'||new TextEncoder().encode(text).length>MAX_PACKAGE)throw Error('Paquete demasiado grande.');let obj;try{obj=JSON.parse(text);}catch{throw Error('Archivo JSON inválido.');}if(obj?.format!=='kundari-resource'||obj.version!==1)throw Error('No es un paquete Kundari compatible.');return cleanResource(obj.resource,cleanHtml);}
export function marketState(state){if(!state.marketData||typeof state.marketData!=='object'||Array.isArray(state.marketData))state.marketData={};const m=state.marketData;for(const k of ['resources','favorites','history'])if(!Array.isArray(m[k]))m[k]=[];if(!m.creator||typeof m.creator!=='object')m.creator={name:'',bio:''};return m;}
export function filterResources(items,{query='',kind='',free=false,sort='recent'}={}){const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();const q=norm(query);return items.filter(r=>(!kind||r.kind===kind)&&(!free||r.price===0)&&(!q||norm(`${r.title} ${r.author} ${r.subject} ${r.description}`).includes(q))).sort((a,b)=>sort==='price'?a.price-b.price:sort==='title'?a.title.localeCompare(b.title,'es'):(b.created||0)-(a.created||0));}
export const exampleResources=Object.freeze([
{id:'example-guide',kind:'template',title:'Guía de estudio esencial',author:'Kundari · ejemplos',subject:'Organización',description:'Una estructura editable para ordenar definiciones, conceptos y preguntas.',price:0,color:'#5a0f14',license:'Ejemplo original para uso personal',documents:[{title:'Guía de estudio esencial',html:'<h1>Guía de estudio</h1><h2>Conceptos clave</h2><p>Escribe aquí.</p><h2>Preguntas</h2><ul><li>¿Qué debo recordar?</li></ul><h2>Resumen</h2><p>Explica con tus palabras.</p>'}]},
{id:'example-planner',kind:'collection',title:'Semana de estudio',author:'Kundari · ejemplos',subject:'Productividad',description:'Dos hojas para planificar una sesión y revisar lo aprendido.',price:39,color:'#694335',license:'Ejemplo original para uso personal',documents:[{title:'Plan semanal',html:'<h1>Plan semanal</h1><p>Objetivos y prioridades.</p>'},{title:'Revisión semanal',html:'<h1>Revisión semanal</h1><p>Logros, dudas y próximos pasos.</p>'}]},
{id:'example-cards',kind:'deck',title:'Técnicas de aprendizaje',author:'Kundari · ejemplos',subject:'Estudio',description:'Tres tarjetas para repasar técnicas de aprendizaje.',price:0,color:'#3d6555',license:'Ejemplo original para uso personal',cards:[{front:'¿Qué es recuperación activa?',back:'Intentar recordar la información sin consultarla.'},{front:'¿Qué es repaso espaciado?',back:'Distribuir los repasos a lo largo del tiempo.'},{front:'¿Para qué sirve registrar errores?',back:'Identificar contenidos que requieren más práctica.'}]},
{id:'example-summary',kind:'note',title:'Ficha de lectura',author:'Kundari · ejemplos',subject:'Lectura',description:'Organiza una lectura con ideas, dudas y referencias.',price:0,color:'#365b83',license:'Ejemplo original para uso personal',documents:[{title:'Ficha de lectura',html:'<h1>Ficha de lectura</h1><p>Fuente:</p><h2>Ideas principales</h2><ol><li>Idea 1</li><li>Idea 2</li></ol><h2>Dudas</h2><p>Escribe preguntas.</p>'}]}]);

// Original editable resources, independent from optional example listings.
const officialSpecs=[
['Apuntes académicos','Apuntes',['Tema y objetivos','Conceptos clave','Ejemplos','Preguntas de repaso']],
['Método Cornell','Apuntes',['Preguntas y pistas','Notas de clase','Resumen final']],
['Resumen de clase','Apuntes',['Fecha y materia','Ideas principales','Conclusiones','Dudas']],
['Guía de examen','Estudio',['Temario','Conceptos prioritarios','Preguntas tipo examen','Errores por repasar']],
['Formulario','Estudio',['Fórmula','Variables y unidades','Valores de referencia','Ejemplo resuelto']],
['Mapa conceptual','Estudio',['Concepto central','Conceptos relacionados','Relaciones y conexiones']],
['Comparación de conceptos','Apuntes',['Conceptos a comparar','Similitudes','Diferencias','Conclusión']],
['Ficha de lectura','Lectura',['Referencia bibliográfica','Tesis principal','Citas breves','Reflexión']],
['Plan semanal','Productividad',['Prioridades','Lunes a miércoles','Jueves y viernes','Fin de semana']],
['Agenda diaria','Productividad',['Objetivo del día','Horario','Pendientes','Cierre']],
['Seguimiento de hábitos','Productividad',['Hábito y motivo','Registro semanal','Ajustes']],
['Plan de proyecto','Productividad',['Objetivo','Entregables','Fechas','Responsables']],
['Control de calificaciones','Estudio',['Materia','Actividades y ponderaciones','Resultados','Objetivo']],
['Registro de concentración','Estudio',['Materia','Objetivo de sesión','Tiempo y pausas','Reflexión']],
['Plan de repaso espaciado','Estudio',['Tema','Primera revisión','Segunda revisión','Próxima revisión']],
['Ficha médica académica','Medicina',['Definición','Manifestaciones','Diagnóstico','Tratamiento y fuentes']],
['Caso clínico ficticio','Medicina',['Datos ficticios','Motivo de consulta','Hallazgos','Razonamiento diferencial','Plan de estudio']],
['Interpretación de laboratorio','Medicina',['Prueba y unidades','Valor de referencia','Resultado ficticio','Interpretación académica']],
['Ficha farmacológica','Medicina',['Principio activo','Mecanismo','Indicaciones','Contraindicaciones y fuentes']],
['Atlas de anatomía','Medicina',['Estructura','Localización','Relaciones','Función']],
['Exploración física','Medicina',['Sistema','Técnica','Hallazgos normales','Hallazgos anormales']],
['Planeación didáctica','Educación',['Propósito','Actividad inicial','Desarrollo','Evaluación']],
['Bitácora docente','Educación',['Fecha','Observaciones','Reflexión','Acuerdos']],
['Rúbrica de evaluación','Educación',['Criterios','Niveles de desempeño','Evidencias','Retroalimentación']],
['Registro de reunión','Educación',['Asistentes','Asuntos','Acuerdos','Seguimiento']],
['Diario personal','Bienestar',['Cómo me siento','Algo que agradezco','Reflexión','Mañana']],
['Página de ideas','Creatividad',['Idea','Boceto o descripción','Inspiración','Próximo paso']],
['Organizador de investigación','Lectura',['Pregunta','Fuentes','Método','Hallazgos']],
['Lista de verificación','Productividad',['Objetivo','Tareas pendientes','Revisión']],
['Cuaderno de vocabulario','Estudio',['Palabra','Definición','Ejemplo','Repaso']]
];
const officialColors=['#5a0f14','#635184','#3d6555','#365b83','#8b6b57'];
// Original examples: every document contains a useful worked example and editable areas.
const samples=[
['Aprendizaje activo','Explicar un concepto con palabras propias','Identificar la idea principal; relacionarla con un ejemplo','¿Puedo explicarlo sin mirar?'],
['Memoria y aprendizaje','¿Qué es la recuperación activa?','Recordar sin consultar; comprobar después','La práctica debe alternarse con descansos.'],
['Clase de ejemplo','Concepto central: organizar información','Distinguir definición, evidencia y ejemplo','¿Qué pregunta sigue abierta?'],
['Preparación de evaluación','Bloque 1: conceptos; bloque 2: aplicación','Practicar tres preguntas sin consultar','Revisar los errores antes del próximo repaso.'],
['Velocidad media','v = d / t','120 km ÷ 2 h = 60 km/h','Comprobar unidades y sentido del resultado.'],
['Aprendizaje significativo','Conocimiento previo','Concepto nuevo → ejemplo → aplicación','Relacionar ideas, no solo enumerarlas.'],
['Repaso activo vs lectura','Recuperación activa','Leer ayuda a familiarizarse; recuperar comprueba comprensión','Combinar ambos métodos.'],
['Lectura de ejemplo','Identificar la pregunta del autor','Anotar argumento, evidencia y limitación','Registrar la referencia completa.'],
['Semana de estudio','Prioridad: repasar dos temas','Lunes: lectura; miércoles: práctica; viernes: revisión','Reservar tiempo de descanso.'],
['Agenda de ejemplo','Objetivo: terminar un resumen','08:00 lectura; 10:00 repaso; 12:00 descanso','Ajustar según el día real.'],
['Hábito: lectura','Leer un fragmento cada día','Registrar con una marca si se completó','Revisar obstáculos sin penalizar descansos.'],
['Proyecto académico','Entregar una presentación','Investigación → borrador → revisión → entrega','Asignar responsables y fechas.'],
['Ejemplo de ponderación','Evaluación 1: 40%; evaluación 2: 60%','8 × 0.40 + 9 × 0.60 = 8.6','Modificar valores según tu curso.'],
['Sesión de estudio','Repasar un tema específico','30 min de estudio; pausa según necesidad','Anotar dudas para la siguiente sesión.'],
['Repaso de conceptos','Tema: sistema cardiovascular','Primer repaso: hoy; segundo: próxima sesión','Ajustar según dificultad.'],
['Ejemplo académico: comunicación clínica','Escucha activa y preguntas abiertas','Verificar comprensión; registrar información relevante','No contiene datos de pacientes ni indicaciones clínicas.'],
['Caso ficticio para practicar razonamiento','Persona ficticia consulta por cansancio','Recoger antecedentes y formular preguntas pertinentes','No sustituye valoración médica.'],
['Ejemplo de registro de laboratorio','Prueba: seleccionar analito','Registrar resultado, unidades y rango del laboratorio','Interpretar con el contexto y fuentes fiables.'],
['Ficha de medicamento','Seleccionar principio activo','Consultar fuente autorizada y registrar mecanismo','Verificar contraindicaciones y fecha de consulta.'],
['Anatomía: corazón','Órgano muscular del sistema cardiovascular','Cuatro cavidades: dos aurículas y dos ventrículos','Relacionar estructura con función.'],
['Exploración académica','Seleccionar sistema','Preparación → observación → registro','Practicar bajo supervisión.'],
['Actividad: explorar formas','Reconocer círculos y cuadrados','Inicio: observar; desarrollo: clasificar; cierre: explicar','Registrar evidencias de aprendizaje.'],
['Observación de clase','Actividad colaborativa','Describir hechos observables antes de interpretar','Acordar un siguiente paso.'],
['Rúbrica: presentación','Claridad, estructura y evidencia','Definir niveles de logro antes de evaluar','Dar retroalimentación concreta.'],
['Reunión de equipo','Revisar avances','Acuerdo: preparar materiales y compartirlos','Asignar fecha y responsable.'],
['Diario: un día a la vez','Hoy quiero recordar…','Una experiencia, una emoción y una idea','Escribir sin exigencias.'],
['Laboratorio de ideas','Diseñar una portada','Combinar dos colores y un símbolo','Guardar una versión y probar otra.'],
['Pregunta de investigación','¿Cómo se organiza un repaso?','Comparar fuentes y registrar criterios','Distinguir observación de conclusión.'],
['Preparación de una clase','Revisar material antes de salir','Apuntes; archivo; preguntas; descanso','Marcar solo lo que esté listo.'],
['Vocabulario académico','Hipótesis','Proposición que se somete a prueba','Escribe una oración con la palabra.']];
function officialDocBase(title,sections,i){const [topic,first,second,last]=samples[i],c=officialColors[i%officialColors.length],head=`<p style="color:${c};font-size:12px;font-weight:bold;letter-spacing:2px">KUNDARI · COLECCIÓN OFICIAL / ${String(i+1).padStart(2,'0')}</p><h1 style="color:${c};font-size:30px">${title}</h1><p style="color:${c};font-style:italic">${topic} · ejemplo editable</p><hr>`;const table=(cols,rows)=>`<table style="width:100%;border-color:${c};border-width:1px;border-style:solid"><thead><tr>${cols.map(x=>`<th style="background-color:${c};color:#ffffff;padding:8px">${x}</th>`).join('')}</tr></thead><tbody>${rows.map(row=>`<tr>${row.map(x=>`<td style="padding:8px;border-color:${c};border-width:1px;border-style:solid">${x}</td>`).join('')}</tr>`).join('')}</tbody></table>`;let body;if([1,6,8,9,10,11,12,14,17,23,24,29].includes(i)){body=`<h2 style="color:${c}">${sections[0]}</h2>${table([sections[0],sections[1]||'Detalle'],[[first,second],['Tu ejemplo','Escribe aquí']])}<h2 style="color:${c}">${sections.at(-1)}</h2><blockquote>${last}</blockquote>`;}else if([5,19,26,27].includes(i)){body=`<h2 style="color:${c};text-align:center">${first}</h2><p style="text-align:center;font-size:22px;color:${c}">↓</p>${table(['Idea','Conexión'],[[second,last],['Nuevo concepto','Añade tu relación']])}`;}else if([3,13,28].includes(i)){body=`<h2 style="color:${c}">${sections[0]}</h2><p>${first}</p><ul><li>☐ ${second}</li><li>☐ ${last}</li><li>☐ Añade tu objetivo</li></ul>`;}else{body=`<h2 style="color:${c}">${sections[0]}</h2><p><strong>${first}</strong></p><h2 style="color:${c}">${sections[1]||'Detalle'}</h2><p>${second}</p><blockquote style="background-color:#f1e9df;padding:12px;border-radius:6px">${last}</blockquote>`;}return head+body+`<h2>Mis notas</h2><p><br></p><details><summary>Cómo personalizar este diseño</summary><p>Selecciona el texto para cambiar fuente o color. Usa la barra de edición para insertar tablas, listas y bloques. Duplica el contenido y adapta los ejemplos.</p></details>`;}
// Rich original examples built with the real editor's portable blocks, not flat mockups.
function officialDoc(title,sections,i){
 const [topic,first,second,last]=samples[i],c=officialColors[i%officialColors.length];
 const bg=['#f4e4e4','#eee6f4','#e6efe6','#e5edf5','#f3ebe0'][i%5];
 const head=`<p style="font-size:11px;color:${c};letter-spacing:2px;font-weight:bold">KUNDARI / ATLAS DE DISEÑOS · ${String(i+1).padStart(2,'0')}</p>${aeHeading(title,'banner',bg,c)}<p style="color:${c};font-style:italic">${topic} · ejemplo editable</p>`;
 const cols=(a,b,wide=false)=>`<div class="k16-cols k16-cols-2" style="grid-template-columns:${wide?'3fr 2fr':'1fr 1fr'}"><div class="k16-col">${a}</div><div class="k16-col">${b}</div></div>`;
 const call=(a,b)=>aeCallout(a,b,bg,c);const h=x=>`<h3 style="color:${c}">${x}</h3>`;
 const table=(headers,rows)=>`<table style="width:100%;border-color:${c};border-style:solid;border-width:1px"><thead><tr>${headers.map(x=>`<th style="background-color:${c};color:#ffffff;padding:7px">${x}</th>`).join('')}</tr></thead><tbody>${rows.map((row,j)=>`<tr>${row.map(x=>`<td style="padding:7px;background-color:${j%2?bg:'#ffffff'};color:#342b26;border-color:${c};border-style:solid;border-width:1px">${x}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
 const toggle=(q,a)=>`<details class="note-toggle"><summary>${q}</summary><p>${a}</p></details>`;
 let body;
 switch(i){
 case 1:body=cols(h('Preguntas clave')+toggle(first,second)+h('Recordatorios')+'<p>Escribe tus dudas aquí.</p>',h('Notas de clase')+call('Recuperación activa',second)+`<p>${last}</p>`,true)+call('Resumen Cornell','Explica la idea principal en tres frases.');break;
 case 4:body=call('Fórmula',first)+cols(h('Ejemplo resuelto')+`<p>${second}</p>`,h('Comprobación')+`<p>${last}</p>`)+table(['Variable','Unidad'],[['Distancia','km'],['Tiempo','h'],['Velocidad','km/h']]);break;
 case 5:case 19:case 26:case 27:body=aeFlow('Conecta las ideas',`${first}\n${second}\n${last}`,c)+cols(call(sections[0],first),call(sections.at(-1),last));break;
 case 8:case 9:case 10:case 11:case 13:body=call('Objetivo',first)+table(['Día / bloque','Plan','Estado'],[['Lunes',second,'☐'],['Miércoles','Práctica','☐'],['Viernes','Revisión','☐']])+cols(call('Prioridad',last),h('Pendientes')+'<ul><li>☐ Preparar material</li><li>☐ Revisar avances</li></ul>');break;
 case 12:body=call('Ponderaciones de ejemplo',first)+aeChart('Peso de las evaluaciones','Evaluación 1 | 40\nEvaluación 2 | 60',c)+table(['Cálculo','Resultado'],[[second,'8.6'],['Tu calificación','—']])+`<p>${last}</p>`;break;
 case 14:body=call('Tema',first)+table(['Sesión','Actividad'],[['Primera',second],['Siguiente','Repaso sin consultar']])+toggle('¿Qué debo volver a practicar?',last);break;
 case 16:case 17:case 18:case 20:body=call('Ejemplo académico',first)+cols(h(sections[1])+`<p>${second}</p>`,h(sections.at(-1))+`<p>${last}</p>`)+table(['Hallazgo / concepto','Fuente o evidencia'],[['Añade información','Referencia'],['Verificar','Pendiente']])+toggle('Preguntas para discutir','¿Qué datos faltan? ¿Qué fuente debo consultar?');break;
 case 21:body=cols(call('Propósito',first),call('Evidencia',last))+aeFlow('Secuencia didáctica','Inicio\nDesarrollo\nCierre',c)+table(['Actividad','Observaciones'],[[second,'Registrar evidencia']]);break;
 case 23:body=call('Criterios',first)+table(['Criterio','Inicial','En desarrollo','Logrado'],[['Claridad','Por revisar','Parcial','Clara'],['Estructura','Sin orden','Parcial','Coherente'],['Evidencia','Ausente','Parcial','Suficiente']])+call('Retroalimentación',last);break;
 case 25:body=cols(call('Hoy',first),call('Reflexión',second))+aeHeading('Un espacio para mí','center',bg,c)+`<p>${last}</p><p><br></p>`;break;
 case 29:body=table(['Palabra','Definición','Ejemplo'],[[first,second,'Escribe una oración'],['Nueva palabra','Añade significado','Añade ejemplo']])+toggle('Comprueba tu recuerdo',last);break;
 default:body=cols(call(sections[0],first),h(sections[1]||'Detalle')+`<p>${second}</p>`,i%2===0)+aeHeading(sections.at(-1),'line',bg,c)+`<p>${last}</p>`+toggle('Repaso activo','Explica el concepto sin mirar y comprueba tu respuesta.');
 }
 return head+body+`<h2>Mi espacio de trabajo</h2><p><br></p><details><summary>Cómo está hecha esta plantilla</summary><p>Usa Editor avanzado para insertar recuadros, títulos, columnas, gráficas o diagramas. Selecciona un elemento para personalizarlo y duplica los bloques que necesites. Todo el ejemplo se puede editar.</p></details>`;
}
export const officialResources=Object.freeze(officialSpecs.map(([title,subject,sections],i)=>{const design=design36(i,title);return {id:`official-${i+1}`,kind:'template',title,subject,author:'Kundari',description:`${design.tools.join(' · ')}. Ejemplo editable y guía de uso.`,price:0,color:design.color,license:'Plantilla original gratuita para uso personal',origin:'official',created:1,settings:design.settings,tools:design.tools,documents:[{title,html:design.html}]};}));
