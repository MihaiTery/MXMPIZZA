const destination=document.querySelector('#checkoutItems');
const modes=document.querySelectorAll('input[name="fulfilment"]');
modes.forEach(mode=>mode.addEventListener('change',()=>{document.querySelector('#addressField').hidden=document.querySelector('input[name="fulfilment"]:checked').value==='pickup'}));
function cartLines(){try{return JSON.parse(localStorage.getItem('mxm-demo-cart')||'[]')}catch{return []}}
Promise.all([fetch('menu.json?v=pizza32-size').then(r=>r.json()),fetch('options.json').then(r=>r.json())]).then(([products,options])=>{
  const all=[...products,...options.sauces.map(s=>({id:`sauce-${s.id}`,name:s.name}))];const lines=cartLines().filter(line=>line&&line.quantity>0);
  destination.replaceChildren();if(!lines.length){const empty=document.createElement('p');empty.textContent='Coșul este gol. Alege produse din meniu.';destination.append(empty);return}
  for(const line of lines){const product=all.find(p=>p.id===line.id);if(!product)continue;const row=document.createElement('div');row.className='prep-line';const name=document.createElement('strong');name.textContent=`${line.quantity} × ${product.name}`;row.append(name);const choice=[...(line.options?.shape?[line.options.shape]:[]),...(line.options?.extras||[]),...(line.options?.sauces||[])].map(id=>Object.values(options).flatMap(v=>Array.isArray(v)?v:[]).find(o=>o.id===id)?.name||id);if(choice.length){const detail=document.createElement('small');detail.textContent=choice.join(' · ');row.append(detail)}destination.append(row)}
}).catch(()=>{destination.textContent='Coșul nu s-a putut încărca.'});
