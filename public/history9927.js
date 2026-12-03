// Per-document, bounded history. Snapshots contain only the sanitized editable document.
export function sameEdit(a,b){return !!a&&!!b&&a.html===b.html&&a.title===b.title&&JSON.stringify(a.style)===JSON.stringify(b.style);}
export class EditHistory{
 constructor({limit=50,budget=32*1024*1024}={}){this.limit=limit;this.budget=budget;this.entries=[];this.index=-1;}
 reset(snapshot){this.entries=[snapshot];this.index=0;}
 record(snapshot){if(sameEdit(this.entries[this.index],snapshot))return false;this.entries.splice(this.index+1);this.entries.push(snapshot);this.index=this.entries.length-1;let size=this.entries.reduce((n,x)=>n+2*(x.html.length+x.title.length+JSON.stringify(x.style).length),0);while(this.entries.length>2&&(this.entries.length>this.limit||size>this.budget)){const x=this.entries.shift();size-=2*(x.html.length+x.title.length+JSON.stringify(x.style).length);this.index--;}return true;}
 step(direction){const i=this.index+direction;if(i<0||i>=this.entries.length)return null;this.index=i;return this.entries[i];}
 can(direction){const i=this.index+direction;return i>=0&&i<this.entries.length;}
}
export function historyDirection(event){if(!(event.metaKey||event.ctrlKey)||event.altKey)return 0;const key=event.key.toLowerCase();return key==='z'?(event.shiftKey?1:-1):key==='y'&&event.ctrlKey&&!event.metaKey?1:0;}
