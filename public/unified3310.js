// Unified interface: reusable, accessible controls without altering the document model.
export const imagePresets3310=Object.freeze({original:{brightness:100,contrast:100,saturate:100,grayscale:0,sepia:0,blur:0},soft:{brightness:108,contrast:90,saturate:80,grayscale:0,sepia:0,blur:0},vivid:{brightness:105,contrast:112,saturate:135,grayscale:0,sepia:0,blur:0},mono:{brightness:100,contrast:110,saturate:100,grayscale:100,sepia:0,blur:0},warm:{brightness:103,contrast:100,saturate:90,grayscale:0,sepia:35,blur:0}});
export const tableSize3310=(r,c)=>({rows:Math.max(2,Math.min(12,Math.round(Number(r)||3))),cols:Math.max(2,Math.min(8,Math.round(Number(c)||3)))});
export function unifyDialog3310(dialog){
 const formActions=dialog.querySelector('#dialog-form .k5713-form-actions');
 dialog.classList.toggle('k5713-form-dialog',Boolean(formActions));
 const footer=dialog.querySelector(':scope > .k3310-dialog-footer');
 if(footer)footer.hidden=Boolean(formActions||dialog.querySelector('.k539-more,.k326-context,.kr-context-menu'));
 const title=dialog.querySelector('h2');if(title){title.id='k3310-dialog-title';dialog.setAttribute('aria-labelledby',title.id);}else dialog.removeAttribute('aria-labelledby');
 if(dialog.querySelector('.k3310-close'))return;
 const close=document.createElement('button');close.type='button';close.className='k3310-close';close.setAttribute('aria-label','Cerrar ventana');close.title='Cerrar (Esc)';close.textContent='×';close.onclick=()=>dialog.close();dialog.prepend(close);
}
export function imageControls3310(form,preview){
 const names={original:'Original',soft:'Suave',vivid:'Intenso',mono:'Monocromo',warm:'Cálido'};const box=document.createElement('section');box.className='k3310-image-presets';box.setAttribute('aria-label','Acabados de imagen');box.innerHTML='<h3>Acabados rápidos</h3><div class="k3310-preset-grid"></div>';const grid=box.lastElementChild;
 for(const [key,p] of Object.entries(imagePresets3310)){const button=document.createElement('button');button.type='button';button.dataset.preset3310=key;button.setAttribute('aria-pressed','false');const sample=document.createElement('img');sample.alt='';sample.src=preview.src;sample.style.filter=`brightness(${p.brightness}%) contrast(${p.contrast}%) saturate(${p.saturate}%) grayscale(${p.grayscale}%) sepia(${p.sepia}%)`;const label=document.createElement('span');label.textContent=names[key];button.append(sample,label);button.onclick=()=>{for(const [k,v] of Object.entries(p)){const el=form.elements.namedItem('im_'+k);if(el)el.value=String(v);}form.dispatchEvent(new Event('input',{bubbles:true}));};grid.append(button);}
 function sync(){for(const b of grid.children){const p=imagePresets3310[b.dataset.preset3310];b.setAttribute('aria-pressed',String(Object.entries(p).every(([k,v])=>Number(form.elements.namedItem('im_'+k)?.value)===v)));}}
 form.querySelector('.k40-image-preview').after(box);form.addEventListener('input',sync);sync();
}
export function tableControls3310(form){
 const r=form.elements.r,c=form.elements.c;const section=document.createElement('section');section.className='k3310-table-size';section.innerHTML='<div class="k3310-table-size-head"><h3>Tamaño rápido</h3><output aria-live="polite"></output></div><div class="k3310-table-grid" role="group" aria-label="Elegir filas y columnas"></div><small>También puedes introducir las medidas manualmente.</small>';const grid=section.querySelector('.k3310-table-grid'),out=section.querySelector('output');
 function paint(rr,cc){out.textContent=`${rr} × ${cc}`;for(const b of grid.children){const active=Number(b.dataset.row)<=rr&&Number(b.dataset.col)<=cc;b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(Number(b.dataset.row)===rr&&Number(b.dataset.col)===cc));}}
 for(let row=1;row<=8;row++)for(let col=1;col<=8;col++){const b=document.createElement('button');b.type='button';b.dataset.row=row;b.dataset.col=col;b.disabled=row<2||col<2;b.title=`${row} filas × ${col} columnas`;b.setAttribute('aria-label',b.title);b.onclick=()=>{r.value=row;c.value=col;form.dispatchEvent(new Event('input',{bubbles:true}));};grid.append(b);}
 const sync=()=>{const size=tableSize3310(r.value,c.value);paint(size.rows,size.cols);};form.prepend(section);form.addEventListener('input',sync);sync();
}
