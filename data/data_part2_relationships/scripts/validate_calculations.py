"""Recompute every derived figure in Part 2 (Relationships) and compare it with the value in the text.
Usage: python3 scripts/validate_calculations.py data/google_trends_5_terms.csv data/google_trends_3_terms.csv outputs/calculation_checks.csv
Registry, survey and Eurostat inputs are typed in below with their sources; search-interest figures are
recomputed from the two Google Trends exports. A check passes when the text's value equals the recomputed
value at the precision the text uses.
"""
import csv, sys
import pandas as pd
t1 = pd.read_csv(sys.argv[1]); t1.columns=['m','dating','online_marriage','online_divorce','ghosting','situationship']
t2 = pd.read_csv(sys.argv[2]); t2.columns=['m','marriage','divorce','relationships']
for t in (t1,t2):
    t['y']=t.m.str[:4]
t1=t1[t1.m<'2026-12-01']; t2=t2[t2.m<'2026-12-01']
def ym(t,c,y): return t[t.y==y][c].mean()

M={2013:304232,2019:237858,2020:167974,2021:214013,2022:222890,2023:186051,2024:150210,2025:165587}
D={2021:121400,2022:91000,2023:128000,2024:141800,2025:124785}
REG={2024:34290,2025:26282}; COURT25=98503
B={2020:299058,2021:273772,2025:168778}
P={2019:2709,2020:2796,2021:4099,2022:1593,2023:2586,2024:2762,2025:2773}
POP=(31.1e6,31.5e6)
rows=[]
def add(sec,claim,doc,inputs,formula,val,dec,note='',src=''):
    r=round(val,dec) if dec is not None else val
    try: ok = abs(float(doc)-val) <= 0.5*10**-dec+1e-9
    except: ok=None
    rows.append(dict(section=sec,claim=claim,value_in_doc=doc,inputs=inputs,formula=formula,
        recomputed=round(val,4),recomputed_rounded=r,match=('yes' if ok else 'no') if ok is not None else 'n/a',note=note,source=src))

S1='Marriages, divorces and births'
for y,doc in [(2021,57),(2022,41),(2023,69),(2024,94),(2025,75)]:
    add('Divorce ratio (table + chart)',f'Divorces per 100 marriages, {y}',doc,f'divorces={D[y]}; marriages={M[y]}','divorces/marriages*100',D[y]/M[y]*100,0,
        'Divorce totals 2021-2023 are approximate (secondary sources)' if y<2024 else '', 'Opendatabot; BBC Ukraine; Slovo i Dilo')
for y,doc in [(2019,11.4),(2020,16.6),(2021,19.2),(2022,7.1),(2023,13.9),(2024,18.4),(2025,16.7)]:
    add(S1,f'Prenups per 1,000 marriages, {y}',doc,f'prenups={P[y]}; marriages={M[y]}','prenups/marriages*1000',P[y]/M[y]*1000,1,'','Opendatabot (notary data)')
add(S1,'Marriages 2022 vs 2021 (%)',4,f'{M[2022]}; {M[2021]}','(2022/2021-1)*100',(M[2022]/M[2021]-1)*100,0)
add(S1,'Marriages 2025 vs 2024 (%)',10,f'{M[2025]}; {M[2024]}','(2025/2024-1)*100',(M[2025]/M[2024]-1)*100,0)
add(S1,'Total divorces 2025 vs 2024 (%)',-12,f'{D[2025]}; {D[2024]}','(2025/2024-1)*100',(D[2025]/D[2024]-1)*100,0)
add(S1,'Births 2025 vs 2021 (%)',-38,f'{B[2025]}; {B[2021]}','(2025/2021-1)*100',(B[2025]/B[2021]-1)*100,0)
add(S1,'Marriages 2025 vs 2021 (%)',-23,f'{M[2025]}; {M[2021]}','(2025/2021-1)*100',(M[2025]/M[2021]-1)*100,0)
add(S1,'Marriages 2019 vs 2013 (%)',-22,f'{M[2019]}; {M[2013]}','(2019/2013-1)*100',(M[2019]/M[2013]-1)*100,0)
add(S1,'Marriages 2024 vs 2022, "about 30%" swing',-30,f'{M[2024]}; {M[2022]}','(2024/2022-1)*100',(M[2024]/M[2022]-1)*100,-1,'Doc says "about 30%"; exact is -32.6%, rounds to -30 at nearest 10')
add('Data caveats','Court share of divorces 2025 (%)',79,f'court={COURT25}; total={D[2025]}','court/total*100',COURT25/D[2025]*100,0)
add('Data caveats','Registry divorces understate total (x-fold), 2025','4.75',f'total={D[2025]}; registry={REG[2025]}','total/registry',D[2025]/REG[2025],2,'Doc says "four- to five-fold"')
add('Divorce ratio','Registry divorces 2025 vs 2024 (%)',-23,f'{REG[2025]}; {REG[2024]}','(2025/2024-1)*100',(REG[2025]/REG[2024]-1)*100,0)
c24=D[2024]-REG[2024]
add('Divorce ratio','Court divorces 2025 vs 2024 (%)',-8,f'court2025={COURT25}; court2024={c24} (=141800-34290)','(2025/2024-1)*100',(COURT25/c24-1)*100,0,
    'Corrected from -9% (source text); 2024 court total is derived (141,800 - 34,290) and approximate')
add('Data caveats',"Kyiv marriages 2025 vs 2024 (x-fold)",1.8,'Kyiv 2025=37898; Kyiv 2024=20800','2025/2024',37898/20800,1,'','Opendatabot; Kyiv Post')

S2='Ukraine compared with Europe'
for lab,num,doc,yr in [('Marriages per 1,000',M[2025],5.3,2025),('Divorces per 1,000',D[2025],4.0,2025),('Divorces per 1,000',D[2024],4.6,2024)]:
    lo,hi=num/POP[1]*1000,num/POP[0]*1000
    add(S2,f'{lab}, Ukraine {yr}',doc,f'count={num}; population 31.1-31.5 million','count/population*1000',hi,1,
        f'Range {lo:.2f}-{hi:.2f} across population estimates' + ('; doc value uses 31.1M end, at 31.5M it is 4.5' if yr==2024 else ''),'Population: Interfax, UNN')
add(S2,'EU divorces per 100 marriages (2023)',50,'divorce rate 2.0; marriage rate 4.0','2.0/4.0*100',2.0/4.0*100,0,'','Eurostat')
add(S2,'Ukraine divorce rate vs EU (x)',2,'4.0; 2.0','UA/EU',4.0/2.0,0)
add(S2,'Ukraine fertility below EU, "about a third" (%)',-35,'UA ~0.9; EU 1.38','(0.9/1.38-1)*100',(0.9/1.38-1)*100,0,'Ukraine TFR 0.9 is an estimate','Forbes Ukraine; Eurostat')
add(S2,'COVID marriage dip 2019-2020, Ukraine (%)',-29,f'{M[2020]}; {M[2019]}','(2020/2019-1)*100',(M[2020]/M[2019]-1)*100,0)
add(S2,'COVID marriage dip 2019-2020, EU (%)',-26,'rate 3.2; rate 4.3','(3.2/4.3-1)*100',(3.2/4.3-1)*100,0,'Corrected from -25%','Eurostat')

S3='Google Trends export 1 (5 terms)'
g22,g26=ym(t1,'ghosting','2022'),ym(t1,'ghosting','2026')
add(S3,'Ghosting yearly average 2022',9,'monthly values 2022','mean',g22,0)
add(S3,'Ghosting yearly average 2026 (Jan-Nov)',27,'monthly values Jan-Nov 2026','mean',g26,0)
add(S3,'Ghosting growth (x), "tripled"',3,'2026 avg / 2022 avg','ratio',g26/g22,0)
d22,d26=ym(t1,'dating','2022'),ym(t1,'dating','2026')
add(S3,'Dating yearly average 2022',36,'monthly values','mean',d22,0)
add(S3,'Dating yearly average 2026 (Jan-Nov)',50,'monthly values','mean',d26,0)
add(S3,'Dating growth 2022-2026 (%)',40,'2026 avg / 2022 avg','(ratio-1)*100',(d26/d22-1)*100,0)
add(S3,'Online divorce yearly average 2023',56,'monthly values','mean',ym(t1,'online_divorce','2023'),0)
add(S3,'Online divorce yearly average 2026 (Jan-Nov)',43,'monthly values','mean',ym(t1,'online_divorce','2026'),0)
add(S3,'Online divorce peak (Oct 2022)',87,'monthly max','max',t1.online_divorce.max(),0)
add(S3,'Online marriage peak (Sep 2024)',100,'monthly max','max',t1.online_marriage.max(),0)
add(S3,'Online marriage 2022 avg vs Dec 2021 (x), "tripled"',3,'2022 avg / Dec 2021 value (14)','ratio',ym(t1,'online_marriage','2022')/14,0,'2.8x; "tripled" is approximate')
add(S3,'Situationship maximum',19,'monthly max','max',t1.situationship.max(),0)
z=(t1.situationship==0).mean()*100
add(S3,'Situationship zero in "more than half" of months (%)',57,'share of months =0','count/total*100',z,0,'34 of 60 months; wording corrected from "about half"')
c=t1.drop(columns=['m','y']).corr().abs()
mx=max(c.iloc[i,j] for i in range(5) for j in range(5) if i<j)
add(S3,'Highest monthly correlation between any two terms, "no pair above 0.3"',0.3,'monthly series Dec 2021-Nov 2026','max pairwise Pearson r',mx,2,'Highest is dating vs online marriage; at 0.30 it equals the threshold')

S4='Google Trends export 2 (3 terms)'
for c_,lab in [('marriage','шлюб'),('divorce','розлучення'),('relationships','стосунки')]:
    for y,doc in zip(['2022','2023','2024','2025','2026'],{'marriage':[34,52,53,58,63],'divorce':[30,46,46,51,52],'relationships':[30,41,37,34,37]}[c_]):
        add(S4,f'Yearly average "{lab}" {y}'+(' (Jan-Nov)' if y=='2026' else ''),doc,'monthly values','mean',ym(t2,c_,y),0,'Exactly 50.5 for divorce 2025; doc rounds half up to 51' if (c_=='divorce' and y=='2025') else '')
ms=[ym(t2,'marriage',str(y)) for y in range(2022,2026)]; ds=[ym(t2,'divorce',str(y)) for y in range(2022,2026)]
add(S4,'Marriage searches 2022-2025 (%) / chart index 173',73,'yearly averages','(2025/2022-1)*100',(ms[3]/ms[0]-1)*100,0)
add(S4,'Divorce searches 2022-2025 (%) / chart index 167',67,'yearly averages','(2025/2022-1)*100',(ds[3]/ds[0]-1)*100,0)
add(S4,'Registered marriages 2022-2025 (%) / chart index 74',-26,f'{M[2025]}; {M[2022]}','(2025/2022-1)*100',(M[2025]/M[2022]-1)*100,0)
add(S4,'Registered divorces 2022-2025 (%) / chart index 137',37,f'{D[2025]}; {D[2022]}','(2025/2022-1)*100',(D[2025]/D[2022]-1)*100,0)
import numpy as np
add(S4,'Yearly marriage searches vs registered marriages, r (n=4)',-0.88,'2022-2025','Pearson r',np.corrcoef(ms,[M[y] for y in range(2022,2026)])[0,1],2,'Only 4 points: not statistically reliable')
add(S4,'Yearly marriage searches vs registered divorces, r (n=4)',0.87,'2022-2025','Pearson r',np.corrcoef(ms,[D[y] for y in range(2022,2026)])[0,1],2,'Only 4 points: not statistically reliable')
add(S4,'Monthly correlation, marriage vs divorce searches',0.56,'Dec 2021-Nov 2026','Pearson r',t2.marriage.corr(t2.divorce),2)
mo=t2.assign(mo=t2.m.str[5:7]).groupby('mo').relationships.mean()
add(S4,'"Стосунки" June-August average, "about 23-24"',23.7,'monthly values by calendar month','mean of Jun, Jul, Aug means',mo[['06','07','08']].mean(),1,f"Jun {mo['06']:.1f}, Jul {mo['07']:.1f}, Aug {mo['08']:.1f}")
add(S4,'"Стосунки" February average',49,'all Februaries','mean',mo['02'],0)


S5='Difference in change vs EU-27 (2021->2023)'
P21,P23=38.0e6,31.5e6
mu21,mu23=M[2021]/P21*1000,M[2023]/P23*1000
dv21,dv23=D[2021]/P21*1000,D[2023]/P23*1000
add(S5,'Ukraine marriages per 1,000, 2021',5.6,'214,013 / 38.0 million','count/pop*1000',mu21,1,'population on government-controlled territory, approximate','Texty (2024)')
add(S5,'Ukraine marriages per 1,000, 2023',5.9,'186,051 / 31.5 million','count/pop*1000',mu23,1,'','Texty (2024)')
add(S5,'Difference in change, marriages per 1,000',0.2,'UA 5.6->5.9; EU 3.9->4.0','(UA23-UA21)-(EU23-EU21)',(round(mu23,1)-round(mu21,1))-(4.0-3.9),1,'','Eurostat')
add(S5,'Ukraine divorces per 1,000, 2021',3.2,'121,400 / 38.0 million','count/pop*1000',dv21,1,'2021 total approximate')
add(S5,'Ukraine divorces per 1,000, 2023',4.1,'128,000 / 31.5 million','count/pop*1000',dv23,1,'2023 total approximate')
add(S5,'Difference in change, divorces per 1,000',0.6,'UA 3.2->4.1; EU 1.7->2.0','(UA23-UA21)-(EU23-EU21)',(round(dv23,1)-round(dv21,1))-(2.0-1.7),1,'EU 2023 rate partly estimated by Eurostat','Eurostat')
add(S5,'EU divorces per 100 marriages, 2021',44,'1.7; 3.9','1.7/3.9*100',1.7/3.9*100,0,'','Eurostat')
add(S5,'EU divorces per 100 marriages, 2022',38,'1.6; 4.2','1.6/4.2*100',1.6/4.2*100,0,'','Eurostat')
add(S5,'Difference in change, divorces per 100 marriages 2021->2023',6,'UA 57->69; EU 44->50','(69-57)-(50-44)',(69-57)-(round(2.0/4.0*100)-round(1.7/3.9*100)),0)
add(S5,'Difference in change, divorces per 100 marriages 2021->2022',-10,'UA 57->41; EU 44->38','(41-57)-(38-44)',(41-57)-(round(1.6/4.2*100)-round(1.7/3.9*100)),0)
add(S5,'Difference in change, total fertility rate (World Bank)',-0.02,'UA 1.148->0.977; EU 1.53->1.38','(UA23-UA21)-(EU23-EU21)',(0.977-1.148)-(1.38-1.53),2,'Ukrainian national estimates for 2023 are lower (0.7-0.9), giving -0.10 to -0.30','World Bank via FRED; Eurostat')
add(S5,'COVID dip difference, 2019->2020 (pp)',-4,'UA -29.4%; EU -25.6%','UA-EU',-29.4-(-25.6),0)

with open(sys.argv[3],'w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
bad=[r for r in rows if r['match']=='no']
print(len(rows),'checks;',len(bad),'mismatches')
for r in bad: print(r['claim'],r['value_in_doc'],r['recomputed'],r['note'])
