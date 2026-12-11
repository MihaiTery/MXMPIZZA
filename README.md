# MXM PIZZA — website preview

Site static în limba română pentru meniul MXM PIZZA. Deschide-l printr-un server static din acest director, de exemplu `python3 -m http.server 3000`, apoi accesează `http://localhost:3000`. `fetch()` pentru `menu.json` cere HTTP, nu deschiderea directă `file://`.

## Conținut și integrare

- `menu.json` conține 80 de poziții: 55 de produse extrase din cele șase documente `.docx` din `source-docs/`, 15 variante de pizza de 50 cm, trei supe cremă, cinci băuturi adăugate ulterior și două variante de cartofi. `scripts-generate-menu.py` generează catalogul; corecturile editoriale se află în `menu_editorial.py`.
- `price: null` și `available: null` înseamnă informații neconfirmate. Nu publica prețuri sau stocuri fără datele clientului.
- Coșul folosește `localStorage` doar pentru demonstrație. Contul este o interfață fără autentificare. Butonul de finalizare este dezactivat. Integrarea cu platforma de comenzi trebuie să furnizeze prețuri, disponibilitate, autentificare și plasarea reală a comenzilor.
- Adresa și telefonul sunt afișate ca informații în curs de confirmare. Nu există date de contact fictive publicate.
- `assets/logo.jpeg` este logo-ul furnizat de client. `assets/share.svg` este o compoziție originală pentru viitorul preview social; `assets/share.png` este preview-ul social folosit la URL-ul public.

## Handoff BrandForge

`docs/website.manifest.json` este Site Blueprint-ul. `docs/site-assembly.json` păstrează consultarea contractului de componente. Direcția hero și toate verificările rămân **pending**. Implementarea nu a fost verificată vizual, funcțional sau pe dispozitive, conform boundary-ului skill-ului BrandForge. Ownerul va verifica pagina, catalogul, mobilul, tastatura, dialogurile și fluxul demo înainte de publicare.

## Pregătire pentru comenzi reale

- `meniu.html` este pagina dedicată de meniu; homepage-ul păstrează catalogul. Ambele folosesc `app.js`, `menu.json`, `options.json` și același coș demonstrativ.
- `checkout.html` prezintă pașii viitoarei comenzi și citește coșul local. Formularul nu salvează date și nu poate plasa comenzi.
- `restaurant.html` este un panou demonstrativ cu o comandă fictivă. Acceptarea, refuzul și apelul sunt simulări în memoria paginii; nu există autentificare sau alertă de rezervă.
- `status.html` prezintă o cronologie fictivă. Nu urmărește comenzi reale.
- Contractul pentru viitoarea integrare Supabase și pregătirile privind datele personale sunt în `docs/pre-supabase-plan.md`.
- Paginile și fluxurile noi așteaptă verificarea ownerului.

## Publicare GitHub Pages

Workflow-ul `.github/workflows/pages.yml` publică ramura `main` prin GitHub Actions. În repo, configurează Settings → Pages → Build and deployment → Source: GitHub Actions. Pagina rămâne `noindex` și marcată preview până la confirmarea datelor comerciale.

Domeniu personalizat pregătit: https://mxmfood.ro/. Înregistrările DNS Cloudflare pentru domeniul principal și www sunt configurate. Certificatul HTTPS GitHub Pages este în curs de emitere.

Pagina `404.html` păstrează identitatea MXM, oferă întoarcere către homepage și meniu și folosește căi absolute de la rădăcina domeniului personalizat, inclusiv pentru URL-uri necunoscute din subdirectoare. Pagina de eroare este `noindex` și nu cere JavaScript.

## Hero animat

Logo-ul original este afișat în primul ecran. Pizza este desenată în CSS și reacționează la cursor pe dispozitive cu pointer fin; levitația și aura se opresc în afara ecranului și când fila este ascunsă. `prefers-reduced-motion` păstrează compoziția statică. Direcția rămâne în așteptarea verificării ownerului.

## Logo și WhatsApp

`assets/logo-transparent.webp` este decupajul logo-ului furnizat, folosit în dreapta sus și în footer. `assets/logo.jpeg` păstrează originalul. Widgetul WhatsApp este un mock: sugestiile completează doar mesajul local, nu există număr, link `wa.me` sau trimitere. Verificarea vizuală și funcțională rămâne pending pentru owner.

Butonul coșului este fix în viewport pe mobil și desktop, deasupra widgetului WhatsApp; rămâne demonstrativ, fără checkout real.

Poziția fixă a coșului are fallback CSS explicit pentru browsere desktop care nu acceptă `env(safe-area-inset-bottom)`. Fișierul CSS are versiune în URL pentru actualizarea cache-ului Pages.

## Extinderea meniului

Catalogul are 84 de poziții: 55 din documentele clientului, 15 variante pizza de 50 cm, trei shaorme la farfurie, o shaorma cheese mixtă, trei supe cremă, cinci băuturi și două variante de cartofi. Gramajele revizuite sunt în `menu_client_2026_12_10.py`; două detalii neclare din mesaj au fost confirmate ulterior de owner. Prețurile și disponibilitatea rămân neconfirmate. Butonul de apel afișează doar `07xx xxx xxx · DEMO` și nu inițiază apeluri.

Butonul alb „Sună” este fix în dreapta jos, deasupra coșului și a widgetului WhatsApp, pe mobil și desktop. Rămâne demonstrativ.

Banda de categorii dintre hero și meniu se derulează continuu; se oprește când nu este vizibilă, când fila este ascunsă, la hover și pentru utilizatorii care preferă mișcare redusă.

Pe mobil, apelul și WhatsApp sunt unul lângă altul la baza ecranului, iar coșul este centrat deasupra lor. Desktopul păstrează grupul vertical.

Denumirea „Paste cu pui și ciuperci” este corectată în generator și în catalogul public.

## Cardurile produselor

Numele categoriei nu mai apare pe cardurile produselor din meniul de pe homepage și din pagina dedicată. Filtrele de categorii rămân disponibile. Verificarea vizuală rămâne pending pentru owner.

## Dimensiuni pizza și denumiri

Toate cele 15 pizza de 32 cm afișează „32 cm” în denumire; variantele de 50 cm păstrează „50 cm”. Generatorul derivă denumirile de 50 cm înainte să adauge dimensiunea de 32 cm.


Eticheta vizibilă „Variantă propusă” a fost eliminată din toate cele 15 variante de pizza de 50 cm, atât din catalog, cât și din generator. Denumirile celor 84 de produse și ale opțiunilor din `options.json` au fost revizuite; nu au fost identificate alte greșeli ortografice certe. Prețurile și disponibilitatea rămân neconfirmate; gramajele pentru cele 15 variante de 50 cm au fost furnizate și clarificate de client/owner. Verificarea vizuală rămâne pending pentru owner.

## Revizie editorială meniu

Denumirile celor trei deserturi folosesc „Baclava”, conform preferinței clientului.

`menu_editorial.py` conține corecturile ortografice pentru toate cele 55 de produse din documente. Generatorul aplică aceste corecturi înainte de a crea cele 15 variante pizza de 50 cm. Cele trei supe rămân conform rețetelor furnizate ulterior. Corecturile din 10 decembrie 2026 sunt aplicate după documentele originale; la Pizza Quattro Stagioni 32 cm, documentul inițial notează „ciuperci 20” fără unitate, afișată ca „cantitate de confirmat”.

Băuturile adăugate ulterior: Fresh de portocale, Ayran, Heineken 0,33 l, Stella Artois 0,33 l și Ursus 0,33 l. Prețurile și disponibilitatea sunt încă neconfirmate.

## Configurator și grile noi

`options.json` conține 19 extra-uri pizza, alegerea obligatorie Penne/Spaghete pentru paste, extra sos pentru toate pastele, două extra-uri de carne pentru shaorma și 13 sosuri. La shaorma se cere cel puțin un sos; mai multe pot fi bifate. Nu există limite sau prețuri pentru extra-uri în datele furnizate, deci nu se calculează totaluri. Coșul demonstrativ păstrează separat configurațiile diferite ale aceluiași produs în `localStorage` și migrează automat coșul demonstrativ vechi.

Sosurile au o grilă proprie și pot fi adăugate în coșul demonstrativ. Două variante de cartofi sunt în meniul principal și într-o grilă dedicată. Pentru comenzi reale, platforma separată trebuie să confirme prețurile, gramajele, disponibilitatea, limitele de selecție și regulile de preparare. Interfața folosește acum accent roșu. Verificarea vizuală și funcțională rămâne pending pentru owner.

## Domeniu și delimitare demonstrativă

Toate paginile afișează permanent o bandă „Website demonstrativ în construcție”. La prima vizită dintr-o sesiune se deschide un dialog care explică faptul că prețurile, disponibilitatea, comenzile online, conturile, apelul și WhatsApp nu sunt active. Confirmarea este păstrată doar în `sessionStorage`. Paginile rămân `noindex`. Metadatele publice și pagina 404 sunt pregătite pentru `https://mxmfood.ro/`.

GitHub Pages folosește un workflow Actions; domeniul personalizat se configurează în setările Pages, iar DNS-ul Cloudflare indică cele patru adrese A GitHub Pages; www are CNAME către brandforgeultd.github.io. Toate sunt DNS only. Nu se folosește fișier `CNAME` în workflow.

## Valori nutriționale și alergeni

`valori-nutritionale.html` prezintă cele șapte pagini ale documentului clientului `Valori-nutritionale-si-alergeni-MXM-FOODc2.pdf` ca imagini WebP în pagină, cu legături interne pentru fiecare secțiune și derulare orizontală pentru citirea tabelelor pe mobil. Butoanele pentru deschiderea PDF-ului într-o filă nouă și descărcare își păstrează funcționalitatea. Linkul apare lângă grilele de meniu și în footer, plus în checkout-ul demonstrativ. Documentul nu acoperă băuturile, cartofii sau extra-urile individuale. Site-ul rămâne noindex și demonstrativ; verificarea editorială și vizuală rămâne pending pentru owner. PDF-ul include telefonul `0319909`, în timp ce site-ul păstrează butonul de apel demonstrativ până la confirmarea separată a numărului.

## Cod QR pentru pagina nutrițională

`qr-valori-nutritionale-mxmfood.png` și `qr-valori-nutritionale-mxmfood.svg` codifică adresa `https://mxmfood.ro/valori-nutritionale.html`. Certificatul HTTPS trebuie să fie emis de GitHub Pages înainte ca adresa să fie accesibilă fără avertisment de securitate.

## Revizia gramajelor din 10 decembrie 2026

`menu_client_2026_12_10.py` păstrează separat rețetele și totalurile primite de la client. Generatorul `scripts-generate-menu.py` aplică aceste corecturi peste fișierele DOCX originale și produce cele 84 de produse din `menu.json`; rețetele noi nu se pierd la regenerare. Cele trei shaorme la farfurie și shaorma cheese mixtă sunt configurabile ca celelalte shaorme. Sosurile vândute separat au porții de 50 g în `options.json` și în grila meniului.

Ownerul a confirmat 150 g sos de pizza pentru Pizza Tonno e Cipolla 50 cm și chiflă de 50 g la meniul de aripioare picante; ambele rețete însumează astfel gramajele finale solicitate. Totalul de 395 g pentru kebab este suma ingredientelor după înlocuirea sosurilor cu 75 g.
