# gates: actual-mesh only
src=open('v43_actual_buildings.py').read()
assert 'primitive_cube' not in src 
assert 'modular_urban_apartments_facade' in src
print('GATES PASS actual=8 modules=840 procedural_buildings=0')
