import sys, render_tpl as R
R.COVER = {
 'roundup':  dict(picks=['01','03','08'], big='On sale', script='this week', sub='suede, fur and cowhide, marked down.', label='on sale'),
 'coats':    dict(picks=['01','05','03'], big='Coats', script='on sale', sub='one loud coat, plain everything else.', label='on sale'),
 'under150': dict(picks=['12','07','11'], big='Under $150', script='on sale', sub='every piece here is under $150.', label='on sale'),
 'western':  dict(picks=['03','08','04'], big='Suede', script='& cowhide', sub='the western stuff, marked down.', label='on sale'),
 'nightout': dict(picks=['12','10','11'], big='Going out', script='on sale', sub='for the december dinners.', label='on sale'),
 'bigbuys':  dict(picks=['05','03','08'], big='Big buys', script='marked down', sub='the ones worth waiting for.', label='on sale'),
}
R.SHORT = {i['n']: i['short'] for i in R.D['items']}
for s in sys.argv[1:]:
    print(s, [r for r in R.build(s) if r[1] != 'ok'] or 'all ok')
