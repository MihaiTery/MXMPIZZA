from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import json,re
from menu_editorial import polish_item
from menu_client_2026_12_10 import apply_client_recipe, pizza_50_recipe, plate_products, cheese_mixed_product
root=Path(__file__).resolve().parent
files=[('pizza','Meniu Pizza 32 cm.docx'),('shaorma','Shaorma fastfood bucuresti site.docx'),('meniu','Meniu fastfood bucuresti.docx'),('paste','meniu paste fastfood site.docx'),('salate','Salate fast food bucuresti site.docx'),('deserturi','Deserturi si bauturi fastfood bucuresti site.docx')]
items=[]
for category,name in files:
 with ZipFile(root/'source-docs'/name) as z: doc=ET.fromstring(z.read('word/document.xml'))
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 lines=[''.join(x.text or '' for x in p.findall('.//w:t',ns)).strip() for p in doc.findall('.//w:p',ns)]
 subcat=category
 for line in lines:
  if not line: continue
  if category=='deserturi':
   if line.lower().strip()=='bauturi':subcat='bauturi';continue
   title=line.strip(); detail=''
  else:
   if line.lower().strip()=='meniu pizza':continue
   line=re.sub(r'^\s*\d+\.\s*','',line)
   parts=re.split(r'\s*[.(]\s*',line,maxsplit=1)
   title=parts[0].strip().rstrip('. ').replace('Paste cu pui si ciuoerci','Paste cu pui și ciuperci').replace('ciuoerci','ciuperci')
   detail=parts[1].strip(' )') if len(parts)>1 else ''
  if title:
   detail=re.sub(r'\s+',' ',detail).replace('ciuoerci','ciuperci').replace('uesturoi','usturoi').replace('ketchp','ketchup')
   items.append({'id':f'p{len(items)+1:02d}','category':subcat,'name':title[0].upper()+title[1:],'description':detail,'price':None,'available':None})
items=[apply_client_recipe(polish_item(item)) for item in items]
# Product extensions requested for the website preview. The 50 cm recipes and
# later gram corrections are maintained separately from the original DOCX files.
pizza50=[]
for n, item in enumerate((x for x in items if x['category']=='pizza'), 1):
 ingredients=pizza_50_recipe(item['id'])
 pizza50.append({'id':f'p50-{n:02d}','category':'pizza50','name':item['name']+' 50 cm','description':ingredients,'price':None,'available':None,'source':'client-request'})
# Add the size only after deriving the 50 cm names from the original pizza names.
for item in items:
 if item['category']=='pizza':item['name']+=' 32 cm'
soups=[
 {'id':'soup-01','category':'supe','name':'Supă cremă de roșii','description':'Ingrediente: usturoi, ceapă, pulpă de roșii, busuioc, ulei de măsline, sare, piper și crutoane.','price':None,'available':None,'source':'client'},
 {'id':'soup-02','category':'supe','name':'Supă cremă de ciuperci','description':'Ingrediente: ceapă, ulei de măsline, unt, ciuperci champignon, hribi, nucșoară, Gran Cucina, crutoane, sare și piper alb.','price':None,'available':None,'source':'client'},
 {'id':'soup-03','category':'supe','name':'Supă cremă de legume','description':'Ingrediente: păstârnac, cartof, morcov, țelină, Knorr, ulei de măsline, ceapă, usturoi, pătrunjel, ardei gras, unt, Gran Cucina, sare, piper și crutoane.','price':None,'available':None,'source':'client'}
]
pizza_end=next(i for i,x in enumerate(items) if x['category']!='pizza')
items[pizza_end:pizza_end]=pizza50
cheese_at=next(i for i,x in enumerate(items) if x['id']=='p26')+1
items.insert(cheese_at,cheese_mixed_product())
plate_at=next(i for i,x in enumerate(items) if x['category']=='meniu')
items[plate_at:plate_at]=plate_products()
soup_at=next(i for i,x in enumerate(items) if x['category']=='deserturi')
items[soup_at:soup_at]=soups
new_drinks=[
 {'id':'drink-fresh-orange','category':'bauturi','name':'Fresh de portocale','description':'','price':None,'available':None,'source':'client'},
 {'id':'drink-ayran','category':'bauturi','name':'Ayran','description':'','price':None,'available':None,'source':'client'},
 {'id':'drink-heineken','category':'bauturi','name':'Heineken 0,33 l','description':'','price':None,'available':None,'source':'client'},
 {'id':'drink-stella','category':'bauturi','name':'Stella Artois 0,33 l','description':'','price':None,'available':None,'source':'client'},
 {'id':'drink-ursus','category':'bauturi','name':'Ursus 0,33 l','description':'','price':None,'available':None,'source':'client'}
]
items.extend(new_drinks)
fries=[
 {'id':'fries-plain','category':'cartofi','name':'Cartofi prăjiți simpli','description':'Cartofi prăjiți simpli.','price':None,'available':None,'source':'client'},
 {'id':'fries-garlic','category':'cartofi','name':'Cartofi prăjiți cu usturoi, parmezan și pătrunjel','description':'Cartofi prăjiți cu usturoi, parmezan și pătrunjel.','price':None,'available':None,'source':'client'}
]
fries_at=next(i for i,x in enumerate(items) if x['category']=='paste')
items[fries_at:fries_at]=fries
(root/'menu.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
print(len(items))
