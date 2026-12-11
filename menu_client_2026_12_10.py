"""Client recipe updates received on 10–11 December 2026.

Keep these overrides separate from the original DOCX files. The two unclear
ingredients were confirmed by the site owner during implementation.
"""

PIZZA_32_TOTALS = {
    'p01': 540, 'p02': 570, 'p03': 620, 'p04': 635, 'p05': 650,
    'p06': 570, 'p07': 620, 'p10': 670, 'p11': 640,
}

RECIPES = {
    'p16': 'piept de pui 150 g, lipie 60 g, cartofi 100 g, salate 75 g, sosuri 75 g',
    'p17': 'piept de pui 250 g, lipie 70 g, cartofi 150 g, salate 150 g, sosuri 90 g',
    'p18': 'vită-berbecuț 150 g, lipie 60 g, cartofi 100 g, salate 75 g, sosuri 75 g',
    'p19': 'vită-berbecuț 250 g, lipie 70 g, cartofi 150 g, salate 150 g, sosuri 90 g',
    'p20': 'pui și vită-berbecuț 150 g, lipie 60 g, cartofi 100 g, salate 75 g, sosuri 75 g',
    'p21': 'pui și vită-berbecuț 250 g, lipie 70 g, cartofi 150 g, salate 150 g, sosuri 90 g',
    'p22': 'chiflă 120 g, piept de pui 100 g, cartofi 50 g, salate 50 g, sosuri 75 g',
    'p23': 'chiflă 120 g, vită-berbecuț 100 g, cartofi 50 g, salate 50 g, sosuri 75 g',
    'p24': 'chiflă 120 g, pui și vită-berbecuț 100 g, cartofi 50 g, salate 50 g, sosuri 75 g',
    'p25': 'pui 150 g, lipie 60 g, cartofi 50 g, legume 30 g, sosuri 75 g, cheddar 50 g, ceapă crispy 10 g',
    'p26': 'vită-berbecuț 150 g, lipie 60 g, cartofi 50 g, legume 30 g, sosuri 75 g, cheddar 50 g, ceapă crispy 10 g',
    'p27': 'crispy 200 g, cartofi prăjiți 150 g, salate 100 g, sosuri 90 g, chiflă 50 g',
    'p28': 'aripioare de pui 250 g, cartofi prăjiți 100 g, salate 100 g, sosuri 90 g, chiflă 50 g',
    'p29': 'aripioare picante 250 g, cartofi prăjiți 100 g, salate 100 g, sosuri 90 g, chiflă 50 g',
    'p30': 'nuggets de pui 200 g, cartofi prăjiți 100 g, salate 100 g, sosuri 90 g, chiflă 50 g',
    'p34': 'paste 225 g, sos de roșii 50 g, ardei iute 25 g, ulei de măsline, busuioc, sare, piper',
    'p35': 'paste 225 g, sos de roșii 50 g, guanciale 45 g, busuioc, ulei de măsline, sare, piper',
    'p36': 'paste 225 g, ou 30 g, parmezan 30 g, guanciale 50 g, ulei de măsline, sare, piper',
    'p37': 'paste 225 g, Gran Cucina 50 g, piept de pui 50 g, ciuperci 70 g, busuioc, ulei de măsline, nucșoară 5 g, usturoi, sare și piper',
    'p38': 'paste 225 g, Gran Cucina 50 g, gorgonzola 50 g, parmezan 20 g, brie 20 g, ulei de măsline, sare și piper',
}

TOTALS = {
    'p16': 460, 'p17': 710, 'p18': 460, 'p19': 710,
    'p20': 460, 'p21': 710, 'p22': 395, 'p23': 395, 'p24': 395,
    'p25': 425, 'p26': 425, 'p27': 590, 'p28': 590, 'p29': 590,
    'p30': 540, 'p34': 300, 'p35': 320, 'p36': 335,
    'p37': 400, 'p38': 365,
}

PIZZA_50 = {
    'p01': ('aluat 800 g, sos de pizza 150 g, mozzarella 250 g, busuioc 50 g', 1200),
    'p02': ('aluat 800 g, mozzarella 200 g, sos de pizza 200 g, șuncă 150 g', 1350),
    'p03': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, șuncă 150 g, ciuperci 100 g', 1400),
    'p04': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, salam 95 g, șuncă 95 g, ciuperci 95 g, măsline 15 g', 1450),
    'p05': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, șuncă 150 g, ciuperci 100 g, măsline 50 g, anghinare 50 g', 1500),
    'p06': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, salam Napoli 200 g', 1350),
    'p07': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, ventricina 150 g, jalapeño 100 g', 1400),
    'p08': ('aluat 800 g, mozzarella 200 g, gorgonzola 100 g, parmezan 50 g, brie 100 g', 1250),
    'p09': ('aluat 800 g, mozzarella 200 g, gorgonzola 100 g, brie 100 g, jalapeño 50 g, parmezan 50 g', 1300),
    'p10': ('aluat 800 g, mozzarella 200 g, sos de pizza 170 g, șuncă 70 g, salam Napoli 70 g, bacon 70 g, cârnați 70 g', 1450),
    'p11': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, ton 100 g, ceapă roșie 100 g, măsline 50 g', 1400),
    'p12': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, cârnați 75 g, bacon 75 g, ceapă roșie 50 g, porumb 50 g, ardei capia 50 g', 1450),
    'p13': ('aluat 800 g, mozzarella 200 g, sos alb 150 g, bacon 150 g, ou 50 g, parmezan 50 g', 1400),
    'p14': ('aluat 800 g, mozzarella 200 g, sos de pizza 150 g, piept de pui 150 g, porumb 50 g, măsline 100 g', 1450),
    'p15': ('aluat 800 g, mozzarella 150 g, sos de pizza 150 g, ciuperci 100 g, măsline 100 g, ceapă roșie 50 g, ardei capia 50 g, porumb 50 g', 1450),
}

SHAORMA_FARFURIE = [
    ('shawarma-plate-chicken', 'Shaorma de pui la farfurie', 'piept de pui'),
    ('shawarma-plate-beef', 'Shaorma de vită-berbecuț la farfurie', 'vită-berbecuț'),
    ('shawarma-plate-mixed', 'Shaorma mixtă la farfurie', 'pui și vită-berbecuț'),
]


def cheese_mixed_product():
    return {
        'id': 'shawarma-cheese-mixed',
        'category': 'shaorma',
        'name': 'Shaorma cheese mixtă',
        'description': 'Ingrediente: pui și vită-berbecuț 150 g, cartofi 50 g, legume 30 g, sosuri 75 g, cheddar 50 g, ceapă crispy 10 g, lipie 60 g. Total: 425 g.',
        'price': None,
        'available': None,
        'source': 'client-2026-12-11',
    }


def apply_client_recipe(item):
    item = dict(item)
    product_id = item['id']
    if product_id in PIZZA_32_TOTALS:
        ingredients = item['description'].split(' Total: ')[0]
        item['description'] = f'{ingredients} Total: {PIZZA_32_TOTALS[product_id]} g.'
    elif product_id in RECIPES:
        ingredients = RECIPES[product_id]
        total = TOTALS.get(product_id)
        item['description'] = f'Ingrediente: {ingredients}. ' + (f'Total: {total} g.' if total is not None else 'Gramaj total de confirmat.')
    return item


def pizza_50_recipe(source_id):
    ingredients, total = PIZZA_50[source_id]
    return f'Ingrediente: {ingredients}. Total: {total} g.'


def plate_products():
    return [
        {'id': product_id, 'category': 'shaorma', 'name': name,
         'description': f'Ingrediente: {meat} 320 g, cartofi 150 g, salate 160 g, sosuri 100 g. Total: 730 g.',
         'price': None, 'available': None, 'source': 'client-2026-12-10'}
        for product_id, name, meat in SHAORMA_FARFURIE
    ]
