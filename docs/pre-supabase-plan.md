# MXM PIZZA — pregătire pentru comenzi reale

## Starea actuală

Homepage-ul și `meniu.html` folosesc același `app.js`, `menu.json`, `options.json` și coș local demonstrativ. `checkout.html`, `restaurant.html` și `status.html` sunt previzualizări cu date fictive. Nu există autentificare, comenzi persistente, număr de telefon real sau trimitere de date la un serviciu. Prețurile și disponibilitatea rămân `null`; plasarea comenzii este dezactivată. Nu se folosește alertă de rezervă.

## Contractul viitoarei integrări

- Catalog: `categories`, `products`, `option_groups`, `options`, `product_option_groups`. ID-urile existente din JSON rămân stabile. Prețurile se stochează în bani, ca întregi. Disponibilitatea este explicită înainte de lansare.
- Client: Supabase Auth pentru Google, Facebook și e-mail; checkout ca invitat numai dacă se decide și se implementează un link privat de status. Nu se copiază date personale în coșul local.
- Personal: conturi individuale create prin invitație, TOTP, roluri `operator` și `administrator`. Acțiunile sunt autorizate pe server și în politicile RLS.
- Comandă: `orders`, `order_items`, `order_item_options`, `order_events`. Fiecare linie păstrează numele și prețul de la plasare. Un identificator de idempotentă previne dublarea la apăsări repetate.
- Plasare: o Edge Function verifică produsele, opțiunile, disponibilitatea, taxele și totalul din baza de date; o tranzacție creează comanda și evenimentul inițial. Browserul nu stabilește prețul final.
- Status: `primită` → `acceptată` → `în preparare` → `gata de ridicare`/`în livrare` → `finalizată`; din `primită` se poate ajunge în `refuzată` cu motiv. Acțiunea „Sună” nu schimbă automat statusul.
- Panou: operatorul vede comenzile noi prin Realtime, acceptă cu timp estimat, refuză cu motiv, sună manual și actualizează statusul. Nu există alertă de rezervă. Panoul va trebui ținut deschis pe dispozitivul restaurantului în timpul operării.
- Client: pagina de status citește starea curentă și primește actualizări Realtime, cu reîncărcare la reconectare. Doar clientul autorizat sau deținătorul unui link privat valid poate vedea comanda.

## Pregătiri privind datele personale

Înainte de activare: identitatea juridică și contactul restaurantului, informarea de confidențialitate, inventarul datelor colectate, temeiurile prelucrării, termenele de păstrare, procedura pentru cererile clienților, acordul de prelucrare cu Supabase, regiunea proiectului și analiza furnizorilor de autentificare. Datele despre alergii din observații pot fi date sensibile; se stabilesc separat câmpul, accesul și retenția. Datele fictive din previzualizare nu se înlocuiesc cu date ale clienților.

## Condiții de activare

Prețuri pentru produse și extra-uri, reguli de selecție, disponibilitate, livrare/ridicare, taxă și zonă de livrare, metode de plată, telefon real, personal și dispozitiv de recepție. Ownerul verifică fluxurile înainte de activare. Preview-ul rămâne `noindex` și cu checkout dezactivat până atunci.
