import sys, render_tpl as R
R.COVER = {
 'main':     dict(picks=['04','06','07'], big='On sale', script='this week', sub='suede, fringe and real leather, marked down.', label='on sale'),
 'jackets':  dict(picks=['04','05','03'], big='Jackets', script='on sale', sub='one good jacket does the outfit.', label='on sale'),
 'under125': dict(picks=['07','04','08'], big='Under $125', script='on sale', sub='every piece here is under $125.', label='on sale'),
 'suede':    dict(picks=['08','02','06'], big='Suede', script='season', sub='the texture of winter, marked down.', label='on sale'),
 'bigbuys':  dict(picks=['01','02','05'], big='Big buys', script='marked down', sub='the bigger buys, finally on sale.', label='on sale'),
 'shoesbag': dict(picks=['07','06','09'], big='Shoes + bag', script='on sale', sub='the finishing pieces.', label='on sale'),
}
R.SHORT = {i['n']: i['short'] for i in R.D['items']}
for s in sys.argv[1:]:
    print(s, [r for r in R.build(s) if r[1] != 'ok'] or 'all ok')
