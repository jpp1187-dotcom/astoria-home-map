"""Rebuild the map page. Run: python3 build/build.py  (from the repo root)
1. data.py turns the listing rows (and geo.txt coordinates) into data.json
2. this script drops data.json + map layers into template.html and writes index.html"""
import json, os, runpy, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
runpy.run_path(os.path.join(HERE, 'data.py'))
import layers
t = open(os.path.join(HERE, 'template.html')).read()
d = open(os.path.join(HERE, 'data.json')).read().replace('</', '<\\/')
l = json.dumps({'roads': layers.ROADS, 'coast': layers.COAST, 'parks': layers.PARKS})
open(os.path.join(HERE, '..', 'index.html'), 'w').write(t.replace('__DATA__', d).replace('__LAYERS__', l).replace('__UPDATED__', datetime.date.today().strftime('%b %-d, %Y')))
print('index.html rebuilt')
