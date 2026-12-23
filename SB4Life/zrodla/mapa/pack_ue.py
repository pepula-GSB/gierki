# ustawia w skrypcie importu punkt kontrolny z aktualnych brył
import re,json,struct,numpy as np
b=open('out/SB4Life_budynki.glb','rb').read();L=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+L]);n='Bud_020_dom';m=[x for x in J['meshes'] if x['name']==n][0];A=[J['accessors'][p['attributes']['POSITION']] for p in m['primitives']]
c=(np.min([a['min'] for a in A],0)+np.max([a['max'] for a in A],0))*50
t=open('out/sb4life_import.py').read();t=re.sub(r'CHECK = .*','CHECK = "%s"          # znany punkt do kontroli osi i skali'%n,t);t=re.sub(r'CHECK_XY = .*','CHECK_XY = (%d, %d)                # cm, X = wschód, Y = południe'%(c[0],c[2]),t);open('out/sb4life_import.py','w').write(t);print(n,c)
