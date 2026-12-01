import sys, render_tpl as R
R.COVER = {
 'main':    dict(picks=['08','14','01'], big='On sale', script='Cyber Week', sub='cyber week, edited.', label='cyber week'),
 'cozy':    dict(picks=['09','03','01'], big='Cozy', script='on sale', sub='knits and soft things, marked down.', label='on sale'),
 'hosting': dict(picks=['12','10','13'], big='Hosting', script='on sale', sub='for when people come over.', label='on sale'),
 'under100':dict(picks=['07','12','13'], big='Under $100', script='on sale', sub='all of it under $100.', label='on sale'),
 'bigbuys': dict(picks=['08','14','06'], big='Big buys', script='marked down', sub='the bigger buys.', label='on sale'),
 'coatbag': dict(picks=['05','07','08'], big='Coat + bag', script='on sale', sub='the two things everyone sees first.', label='on sale'),
}
_end=R.end
def end():
    return _end().replace('on sale this week &middot;','the cyber week edit &middot;').replace('>on sale this week<','>cyber week edit<')
R.end=end
R.SHORT = {i['n']: i['short'] for i in R.D['items']}
for s in sys.argv[1:]:
    print(s, [r for r in R.build(s) if r[1] != 'ok'] or 'all ok')
