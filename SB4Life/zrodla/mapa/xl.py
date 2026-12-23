import json,openpyxl
from openpyxl.styles import PatternFill,Font,Alignment
R=json.load(open('ewid.json'));wb=openpyxl.Workbook();ws=wb.active;ws.title='Budynki';n=len(R);h=6;a,b=h+1,h+n
ws['A1']='Budynki razem';ws['B1']=f'=COUNTA(A{a}:A{b})';ws['A2']='Gotowe';ws['B2']=f'=COUNTIF(B{a}:B{b},"Gotowy")';ws['A3']='W trakcie';ws['B3']=f'=COUNTIF(B{a}:B{b},"W trakcie")';ws['A4']='Postęp';ws['B4']='=B2/B1';ws['B4'].number_format='0%'
for r in range(1,5): ws.cell(r,1).font=Font(bold=True); ws.cell(r,2).alignment=Alignment(horizontal='left')
H=['Adres','Status modelu','Typ (wstępny)','Rola w grze','Street View','Nr','Pow. m²','Wys. m (orient.)','Obiekt w Unrealu','X cm','Y cm','Notatki']
for i,t in enumerate(H,1): c=ws.cell(h,i,t);c.fill=PatternFill('solid',fgColor='F3F3F3')
for k,r in enumerate(R,a):
    for i,v in enumerate([r['adres'],'Do zrobienia',r['typ'],'Kluczowa lokacja' if r['typ']=='Remiza' else None,'Zobacz',r['nr'],r['pow'],r['wys'],r['ue'],r['x'],r['y'],None],1): ws.cell(k,i,v)
    c=ws.cell(k,5);c.hyperlink=f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={r['lat']},{r['lon']}";c.font=Font(color='0563C1',underline='single');ws.cell(k,8).number_format='0.0'
for c,w in zip('ABCDEFGHIJKL',[34,16,20,22,12,7,10,16,22,10,10,40]): ws.column_dimensions[c].width=w
ws.freeze_panes=f'A{a}';wb.save('ewidencja.xlsx');print(a,b)
