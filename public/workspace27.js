import {visualShapes} from './visual42.js';
import {agendaForDay,localDay} from './academic-model.js';
export function parentOf(f,folders){return f?.parentId&&folders.some(x=>x.id===f.parentId)&&f.parentId!==f.id?f.parentId:'';}
export function canParent(folders,id,parent){const seen=new Set([id]);while(parent){if(seen.has(parent))return false;seen.add(parent);const f=folders.find(x=>x.id===parent);if(!f)return false;parent=f.parentId||'';}return true;}
export function notebookRoots(folders){return folders.filter(f=>!parentOf(f,folders)||!canParent(folders,f.id,f.parentId));}
export const glyphGroups={Medicina:'🫀 🧠 🫁 🩺 💊 💉 🩹 🩻 🦴 🦷 👁️ 👂 🧬 🦠 🔬 🧪 🧫 🩸 🏥 ⚕️ 🌡️ 🧴 🧼 🧤 🧑‍⚕️',Estudio:'📚 📖 📕 📗 📘 📙 📓 📔 📒 📝 ✏️ 🖊️ 🖋️ 🖍️ 📐 📏 🧮 🎓 🏫 🔎 🔍 💡 🗒️ 📋 📌 📍 🔖 🗂️ 🗃️ 🗄️ 📁 📑 📄 📃 📜 🗞️ 📰 📊 📈 📉',Naturaleza:'☀️ 🌙 ⭐ 🌟 🌈 ☁️ 🌧️ ⛈️ ❄️ 🔥 💧 🌊 🌿 🍃 🍀 🌱 🌵 🌴 🌳 🌲 🌷 🌹 🌻 🌼 🪻 🪷 🍄 🪴 🏔️ 🌋 🏝️ 🏕️ 🌍 🌎 🌏 🪐 ☄️',Animales:'🐶 🐱 🐭 🐹 🐰 🦊 🐻 🐼 🐨 🐯 🦁 🐮 🐷 🐸 🐵 🐔 🐧 🐦 🐤 🦆 🦉 🦋 🐝 🐞 🐢 🐍 🦎 🦖 🦕 🐙 🐠 🐬 🐳 🦈 🦝 🦦 🦔 🐾 🦜 🦩 🐿️',Vida:'☕ 🍵 🥛 🥐 🍎 🍓 🍒 🍋 🍊 🍇 🥑 🥦 🥕 🍉 🍰 🍪 🍫 🍜 🍱 🍕 🥗 🍳 🏠 🛏️ 🛋️ 🪞 🛁 🧺 🛍️ 🎁 🎀 🧸 💌 💎 👑 👜 👓 🧢 👗 👟',Arte:'🎨 🖼️ 🖌️ 🎭 🎬 🎥 📷 📸 🎞️ 🎵 🎶 🎧 🎤 🎹 🎸 🎻 🥁 🎺 🎷 🎮 🧩 ♟️ 🎲 🎯 🏆 🥇 ⚽ 🏀 🎾 🏐 🏊 🏃 🚲 🛹 🧘',Trabajo:'💻 🖥️ ⌨️ 🖱️ 📱 📞 ✉️ 📩 📅 🗓️ ⏰ ⏱️ ⌛ 🧭 🗺️ ✈️ 🚗 🚆 🚀 🛠️ ⚙️ 🔧 🔑 🔒 🛡️ ⚖️ 💼 🪪 🏷️ 💰 💳 🧾 📦 🧰 🔗 🧲 🔋 💾 📡 🛰️',Símbolos:'❤️ 🧡 💛 💚 💙 💜 🤎 🖤 🤍 💗 💖 💫 ✨ ⚡ ☘️ ♻️ ✅ ❎ ❗ ❓ ➕ ➖ ➗ ✖️ ♾️ 🔔 🎉 🎈 🏁 🔴 🟠 🟡 🟢 🔵 🟣 🟤 ⚪ ⚫ 🔶 🔷 🔺 🔻'};
export const glyphs=new Set(Object.values(glyphGroups).flatMap(s=>s.split(' ')));
export function routineData(state){const r=state.routines27&&typeof state.routines27==='object'?state.routines27:{};state.routines27=r;if(!Array.isArray(r.items))r.items=[];if(!r.done||typeof r.done!=='object'||Array.isArray(r.done))r.done={};return r;}
export function routineForDay(state,day=localDay()){const r=routineData(state),weekday=(new Date(day+'T12:00:00').getDay()+6)%7;return r.items.filter(x=>!x.paused&&Array.isArray(x.days)&&x.days.includes(weekday)).map(x=>({...x,done:r.done[day]?.includes(x.id)||false})).sort((a,b)=>(a.time||'99:99').localeCompare(b.time||'99:99'));}
export function toggleRoutine(state,id,day=localDay()){const r=routineData(state);if(!routineForDay(state,day).some(x=>x.id===id))return;const s=new Set(r.done[day]||[]);s.has(id)?s.delete(id):s.add(id);r.done[day]=[...s];}
export function todaySummary(state,day=localDay()){const agenda=agendaForDay(state,day),routines=routineForDay(state,day);return {agenda,routines,pending:agenda.filter(x=>x.kind==='task'&&!x.done).length,events:agenda.filter(x=>x.kind!=='task').length,done:routines.filter(x=>x.done).length};}
export function progress27(state,now=Date.now()){const start=new Date(now);start.setHours(0,0,0,0);start.setDate(start.getDate()-6);const reviews=(state.studyData?.reviews||[]).filter(x=>x.at>=+start&&x.at<=now);const attempts=(state.studyData?.attempts||[]);return {reviews:reviews.length,notes:state.notes.filter(x=>!x.demo362&&x.updated>=+start&&x.updated<=now).length,attempts:attempts.length};}
// Local reminders: per-activity lead time, including the preceding date.
export function dueNotices(state,now=new Date(),lead=15){const result=[];for(let offset=0;offset<=1;offset++){const date=new Date(now);date.setDate(date.getDate()+offset);const day=localDay(date),{agenda,routines}=todaySummary(state,day);for(const x of [...agenda.filter(x=>!x.done).map(x=>({...x,category:x.kind==='task'?'tasks':'agenda'})),...routines.filter(x=>!x.done).map(x=>({...x,kind:'routine',category:'routines'}))]){const setting=x.reminder9930;if(setting==='none')continue;const advance=['0','5','15','30','60','1440'].includes(String(setting))?Number(setting):Math.max(0,Math.min(1440,Number(lead)||0));let due=false;if(/^([01]\d|2[0-3]):[0-5]\d$/.test(x.time||'')){const target=new Date(day+'T'+x.time+':00');due=+target-advance*60000<=+now;}else due=offset===0&&x.kind==='task';if(due)result.push({id:day+':'+x.category+':'+x.id,title:x.title,time:x.time||'',category:x.category});}}return result;}
// Original, locally bundled outline pictograms; no CDN or icon font dependency.
export const outlineIcons={
 ...Object.fromEntries(Object.entries(visualShapes).map(([k,[name,path]])=>['line-v42-'+k,[name,path]])),
 'line-heart':['Corazón','M12 21S2 15 2 8a5 5 0 0 1 10-1 5 5 0 0 1 10 1c0 7-10 13-10 13z'],
 'line-pulse':['Pulso','M2 12h5l3-8 4 16 3-8h5'],
 'line-stethoscope':['Estetoscopio','M4 3v7a5 5 0 0 0 10 0V3M2 3h4M12 3h4M9 15v2a5 5 0 0 0 10 0v-2M17 13a2 2 0 1 0 4 0 2 2 0 0 0-4 0'],
 'line-pill':['Cápsula','M5 19a5 5 0 0 1 0-7l7-7a5 5 0 1 1 7 7l-7 7a5 5 0 0 1-7 0zM8 9l7 7'],
 'line-cross':['Salud','M9 3h6v6h6v6h-6v6H9v-6H3V9h6z'],
 'line-flask':['Laboratorio','M9 3h6M10 3v7L4 20h16L14 10V3M7 15h10'],
 'line-eye':['Ojo','M2 12s4-7 10-7 10 7 10 7-4 7-10 7-10-7-10-7zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z'],
 'line-drop':['Gota','M12 2C9 7 5 11 5 15a7 7 0 0 0 14 0c0-4-4-8-7-13z'],
 'line-dna':['ADN','M5 2c0 10 14 10 14 20M19 2C19 12 5 12 5 22M7 5h10M8 9h8M8 15h8M7 19h10'],
 'line-thermometer':['Termómetro','M10 4a2 2 0 0 1 4 0v10a4 4 0 1 1-4 0zM12 8v10'],
 'line-book':['Cuaderno','M5 3h14v18H5zM8 3v18M11 8h5M11 12h5'],
 'line-openbook':['Libro abierto','M12 6C8 3 5 3 2 4v15c4-1 7 0 10 2 3-2 6-3 10-2V4c-3-1-6-1-10 2zM12 6v15'],
 'line-pencil':['Lápiz','M3 21l2-7L17 2l5 5L10 19zM14 5l5 5M5 14l5 5'],
 'line-grad':['Graduación','M2 8l10-5 10 5-10 5zM6 10v7l6 3 6-3v-7M22 8v8'],
 'line-clipboard':['Lista','M8 5H5v17h14V5h-3M8 3h8v4H8zM8 12h8M8 16h8'],
 'line-calculator':['Calculadora','M5 2h14v20H5zM8 5h8v4H8zM8 13h1M12 13h1M16 13h1M8 17h1M12 17h1M16 17h1'],
 'line-light':['Idea','M8 16c0-3-3-4-3-8a7 7 0 0 1 14 0c0 4-3 5-3 8zM9 19h6M10 22h4'],
 'line-atom':['Átomo','M12 3a4 9 0 1 0 .01 0zM4 8a9 4 30 1 0 .01 0zM4 16a9 4 -30 1 0 .01 0zM12 12h.01'],
 'line-ruler':['Regla','M2 16L16 2l6 6L8 22zM6 12l3 3M10 8l3 3M14 4l3 3'],
 'line-chart':['Gráfica','M3 3v18h18M7 16l4-5 4 2 6-8'],
 'line-sun':['Sol','M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 1v3M12 20v3M1 12h3M20 12h3M4 4l2 2M18 18l2 2M4 20l2-2M18 6l2-2'],
 'line-moon':['Luna','M20 15A9 9 0 1 1 9 3a8 8 0 0 0 11 12z'],
 'line-leaf':['Hoja','M3 21C3 5 11 3 21 3c0 11-5 18-14 14M3 21L16 8'],
 'line-flower':['Flor','M12 8C5 0 1 9 8 12c-7 4-3 12 4 4 7 8 11 0 4-4 7-3 3-12-4-4zM12 11v2'],
 'line-tree':['Árbol','M12 2L4 13h4l-5 7h18l-5-7h4zM12 20v3'],
 'line-cloud':['Nube','M6 19a5 5 0 0 1-1-10 7 7 0 0 1 13 1 5 5 0 0 1 0 9z'],
 'line-mountain':['Montaña','M2 21L10 4l5 10 2-4 5 11zM7 10l3 3 3-3'],
 'line-flame':['Llama','M12 2c1 6 8 7 8 13a8 8 0 1 1-16 0c0-4 3-7 6-9-1 4 1 6 2 6 2-2 1-6 0-10z'],
 'line-paw':['Huella','M5 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 7a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM19 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM5 18c0-3 4-7 7-7s7 4 7 7c0 5-5 2-7 2s-7 3-7-2z'],
 'line-bird':['Ave','M2 17l7-7 4 2 3-7 5 2-3 2c0 9-7 13-16 8zM16 7h.01'],
 'line-coffee':['Café','M3 8h14v8a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5zM17 9h2a3 3 0 1 1 0 6h-2M7 2v3M12 2v3'],
 'line-home':['Casa','M2 10l10-8 10 8v11h-7v-8H9v8H2z'],
 'line-clock':['Reloj','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 6v6l4 2'],
 'line-calendar':['Calendario','M3 5h18v17H3zM7 2v6M17 2v6M3 10h18M7 14h2M12 14h2M17 14h1'],
 'line-music':['Música','M9 18V5l12-3v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM21 15a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM9 8l12-3'],
 'line-camera':['Cámara','M3 6h5l2-3h4l2 3h5v15H3zM12 9a4 4 0 1 0 0 8 4 4 0 0 0 0-8z'],
 'line-palette':['Paleta','M12 3a9 9 0 0 0 0 18c3 0 3-4 0-4s-1-3 2-3h4c6 0 2-11-6-11zM6 10h.01M10 6h.01M15 7h.01M18 10h.01'],
 'line-headphone':['Audífonos','M3 14v-3a9 9 0 0 1 18 0v3M3 12h5v9H3zM16 12h5v9h-5z'],
 'line-briefcase':['Maletín','M3 7h18v14H3zM8 7V3h8v4M3 12h18M10 11v3h4v-3'],
 'line-laptop':['Computadora','M4 3h16v14H4zM4 17l-3 4h22l-3-4'],
 'line-globe':['Mundo','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM2 12h20M12 2c-7 5-7 15 0 20M12 2c7 5 7 15 0 20'],
 'line-compass':['Brújula','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM16 8l-2 6-6 2 2-6z'],
 'line-key':['Llave','M8 3a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 12l9 9M17 17l3-3'],
 'line-star':['Estrella','M12 2l3 7 7 .5-5 5 2 7-7-4-7 4 2-7-5-5L9 9z'],
 'line-shield':['Escudo','M12 2l9 4v7c0 4-5 8-9 10-4-2-9-6-9-10V6zM8 12l3 3 5-5'],
 'line-gem':['Gema','M2 8l5-5h10l5 5-10 14zM2 8h20M7 3l5 19 5-19'],
 'line-bell':['Campana','M6 8a6 6 0 0 1 12 0c0 7 3 7 3 10H3c0-3 3-3 3-10M10 21h4'],
 'line-target':['Objetivo','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 12h.01']
};
