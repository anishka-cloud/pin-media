import sys, render_tpl as R
R.COVER = {
 'main':      dict(picks=['01','10','06'], big='On sale', script='this week', sub='fur, leather and good boots.', label='on sale'),
 'jackets':   dict(picks=['01','10','03'], big='Jackets', script='on sale', sub='five coats and jackets, marked down.', label='on sale'),
 'shoes':     dict(picks=['06','08','11'], big='Boots', script='and heels', sub='four pairs, all on sale.', label='on sale'),
 'under200':  dict(picks=['03','07','09'], big='Under $200', script='on sale', sub='every piece here is under $200.', label='on sale'),
 'bigbuys':   dict(picks=['02','10','08'], big='Big buys', script='marked down', sub='the bigger buys, finally on sale.', label='on sale'),
 'chocolate': dict(picks=['01','05','06'], big='Chocolate', script='on sale', sub='all brown, all marked down.', label='on sale'),
}
R.SHORT = {i['n']: i['short'] for i in R.D['items']}
for s in sys.argv[1:]:
    print(s, [r for r in R.build(s) if r[1] != 'ok'] or 'all ok')
