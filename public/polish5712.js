// Presentation only: reuse the private profile already loaded in the active workspace.
export function profileAvatar5712(profile={},label='Mi espacio'){
 const value=profile.photo531;
 const photo=typeof value==='string'&&value.length<=500000&&/^data:image\/jpeg;base64,[A-Za-z0-9+/]+={0,2}$/.test(value)?value:'';
 const name=String(profile.name||label||'Kundari').trim()||'Kundari';
 const initials=name.split(/\s+/u).slice(0,2).map(s=>Array.from(s)[0]||'').join('').toLocaleUpperCase('es-MX');
 return {photo,initials:initials||'K'};
}
