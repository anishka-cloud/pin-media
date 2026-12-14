import sys, render_tpl as R
R.COVER = {
 'roundup':  dict(picks=['01','03','06'], big='On sale', script='this week', sub='suede, leather and one good boot.', label='on sale'),
 'jackets':  dict(picks=['03','01','04'], big='Jackets', script='on sale', sub='four jackets, all marked down.', label='on sale'),
 'under200': dict(picks=['05','02','04'], big='Under $200', script='on sale', sub='every piece here is under $200.', label='on sale'),
}
R.SHORT = {i['n']: i['short'] for i in R.D['items']}
for s in sys.argv[1:]:
    print(s, [r for r in R.build(s) if r[1] != 'ok'] or 'all ok')
