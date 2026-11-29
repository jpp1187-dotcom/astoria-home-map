import json, math, os
HERE=os.path.dirname(os.path.abspath(__file__))
lat0,lon0=40.765,-73.9225
kx=math.cos(math.radians(lat0))*111320; ky=110574
def xy(lat,lon): return [round((lon-lon0)*kx/4,1), round((lat0-lat)*ky/4,1)]
G={}
for line in open(os.path.join(HERE,'geo.txt')):
    a,la,lo,_=line.strip().split('|'); G[a]=(float(la),float(lo)) if la else None
fix={"25-03 32nd Street":(40.7705,-73.9182),"31-16 21st Street":(40.7672,-73.9291),"30-50 21st Street":(40.7680,-73.9286),
"28-06 21st Street":(40.7712,-73.9272),"10 Halletts Point":(40.7765,-73.9352),"30 Halletts Point":(40.7775,-73.9365),
"26-46 4th Street":(40.7745,-73.9338),"30-77 Vernon Boulevard":(40.7706,-73.9362),"22-51 45th Street":(40.7705,-73.9030),
"34-16 38th Street":(40.7562,-73.9218),"29-59 Northern Boulevard":(40.7505,-73.9375),"26-38 21st Street":(40.7728,-73.9262),
"21-17 31st Avenue":(40.7675,-73.9296)}
G.update(fix)
def norm(addr):
    import re
    a=addr.split(' #')[0].split(' (')[0].replace(' 2BR','')
    for k,v in [('St','Street'),('Ave','Avenue'),('Blvd','Boulevard'),('Rd','Road'),('Dr','Drive')]: a=re.sub(r'\b'+k+r'$',v,a)
    if a.endswith(' 2BR'): a=a[:-4]
    return a
PICKS={"22-50 33rd St #3R","32-57 38th St #1B","28-15 35th St #4A","25-38 35th St #4B","38-02 Broadway #2Z","25-03 32nd St #4C","32-18 34th St #3A"}
# rentals: fit, addr, beds, baths, gym, landlord, rent, free, lease, stop, miles, parking, sqft, note, url, movein, parkcost
R=[
("Meets all","29-19 Newtown Ave #A",2,2,"Yes","Mid-size owner (44 units)",4800,0,0,"30 Av (N/W)",0.14,"Garage (price not listed)",980,"Every must-have plus parking and gym","https://streeteasy.com/building/29_19-newtown-avenue-astoria/a","",None),
("Meets all","25-38 35th St #4B",2,2,"No","Small landlord (2-family house)",4700,0,0,"Astoria Blvd (N/W)",0.14,"Street",None,"Balcony and roof deck; pets OK","https://streeteasy.com/building/25_38-35-street-astoria/4b","Now",0),
("Meets all","23-25 28th St #2B",2,1,"No","Small landlord (6 units)",5250,0,0,"Astoria–Ditmars (N/W)",0.14,"Street",800,"Search once showed $4,750","https://streeteasy.com/building/23_25-28-street-astoria/2b","Now",0),
("Meets all","30-85 31st St #6E",2,2,"Yes","Small landlord (17 units)",5600,0,0,"30 Av (N/W)",0.16,"Not listed",1288,"","https://streeteasy.com/building/30_85-31-street-astoria/6e","",None),
("Meets all","35-17 30th St #1",2,2,"No","Small landlord (2-family house)",7700,0,0,"36 Av (N/W)",0.08,"Not listed",2200,"Flex 3-bed; cut from $7,950","https://streeteasy.com/building/35_17-30-street-astoria/1","Dec 1",None),
("Meets all","35-45 32nd St #3",3,1,"No","Small landlord (6 units)",5000,0,0,"36 Av (N/W)",0.08,"Not listed",1200,"Central HVAC, new W/D","https://streeteasy.com/building/35_45-32-street-astoria/3","",None),
("Meets all","35-04 28th St #2",3,2,"No","Small landlord (3-family house)",5250,0,0,"36 Av (N/W)",0.19,"Available (price not listed)",1005,"Mitsubishi mini-splits in every room","https://streeteasy.com/building/35_04-28-street-astoria/2","",None),
("Meets all","30-40 35th St #1",3,2,"No","Small landlord (3-family house)",6500,0,0,"30 Av (N/W)",0.19,"Garage (price not listed)",1800,"Pending gas inspection","https://streeteasy.com/building/30_40-35-street-astoria/1","Dec 15",None),
("Meets all","22-50 33rd St #3R",1,1,"No","Small landlord (10 units)",3450,0,0,"Astoria–Ditmars (N/W)",0.07,"Street",None,"W/D installed after current tenant leaves","https://streeteasy.com/building/the-view-at-the-penelope/3r","Dec 1",0),
("Meets all","34-35 44th St #524 (Hearthstone)",1,1,"Yes","Corporate (354 units; Greystar)",4630,0,0,"Steinway St (M/R)",0.22,"Yes (price not listed)",None,"","https://streeteasy.com/building/hearthstone-34_35-44th-street-long_island_city/524","Now",None),
("Meets all","28-15 35th St #4A",1,1,"No","Small landlord (20 units)",3850,0,0,"30 Av (N/W)",0.23,"Garage (price not listed)",650,"Best bet for a Jan 1 start","https://streeteasy.com/building/28_15-35-street-astoria/4a","Dec 15",None),
("Confirm detail","25-11 34th St #2R (Stori 34)",3,2,"No","Small landlord (7 units)",5250,0,0,"Astoria Blvd (N/W)",0.12,"Not listed",None,"In-unit W/D not explicit","https://streeteasy.com/building/stori-34/2r","",None),
("Confirm detail","34-32 43rd St #1W",3,2,"No","Small landlord (6 units)",4950,0,0,"Steinway St (M/R)",0.14,"Garage (price not listed)",1400,"Mini-splits; in-unit W/D unconfirmed","https://streeteasy.com/building/34_32-43-street-long_island_city/1w","",None),
("Confirm detail","25-03 32nd St #4C",2,1,"No","Not listed (new building)",4999,0,0,"Astoria Blvd (N/W)",0.17,"Outdoor, $300/mo",None,"Confirm the cooling type","https://www.redfin.com/NY/Astoria/2503-32nd-St-11102/unit-4C/home/173214533","Now",300),
("Off market","32-38 32nd St #Top3",2,1,"Not listed","Not listed",4499,0,0,"Broadway (N/W)",0.08,"Not listed",None,"Cooling not stated","https://www.zillow.com/homedetails/32-38-32nd-St-TOP3-Astoria-NY-11106/466754133_zpid/","",None),
("Borderline walk","30-25 21st St #PHA (Milan)",1,1,"Yes","Small landlord (condo owner)",3995,0,0,"30 Av (N/W)",0.39,"Not listed",None,"","https://streeteasy.com/building/milan-condominium-astoria/pha","",None),
("Borderline walk","31-16 21st St #2G (Oasis)",1,1,"Yes","Small landlord (owner-listed condo)",3500,0,0,"Broadway (N/W)",0.44,"Not listed",None,"","https://streeteasy.com/building/oasis-condominium/2g","",None),
("Borderline walk","30-50 21st St #2M (Montenegro)",1,1,"Yes","Mid-size owner (65 units)",3200,0,0,"30 Av (N/W)",0.43,"Not listed",None,"","https://streeteasy.com/building/the-montenegro-of-astoria/2m","Now",None),
("Too far","4-34 26th Ave #508 (One Astoria Cove)",2,2,"Yes","Corporate (KS Group)",5656,3,15,"30 Av (N/W)",0.80,"Not listed",None,"3 months free on a 15-month lease; Price up from $5,350","https://streeteasy.com/building/one-astoria-cove/508","",None),
("Too far","4-34 26th Ave #403 (One Astoria Cove)",1,1,"Yes","Corporate (KS Group)",4360,3,15,"30 Av (N/W)",0.80,"Not listed",None,"3 months free on a 15-month lease","https://streeteasy.com/building/one-astoria-cove/403","",None),
("Too far","11-14 35th Ave #912 (Nova Astoria)",2,2,"Not listed","Corporate (165 units)",5700,1.5,18,"36 Av (N/W)",0.61,"Not listed",None,"1.5 months free on an 18-month lease; Price up from $5,650","https://streeteasy.com/building/nova-astoria/912","",None),
("Too far","10 Halletts Point #PH1",2,2,"Not listed","Corporate (Durst)",6407,1.5,12,"30 Av (N/W)",1.0,"Not listed",None,"","https://streeteasy.com/building/10-halletts-point/ph1","",None),
("Too far","30 Halletts Point #3-2802",2,2,"Not listed","Corporate (Durst)",6442,2,12,"30 Av (N/W)",1.0,"Not listed",None,"","https://streeteasy.com/building/30-halletts-point-astoria/32802","",None),
("Too far","26-46 4th St #PH7F (The Pianist)",2,2,"Yes","Mid-size owner (69 units)",3827,1,18,"30 Av (N/W)",0.85,"Not listed",None,"","https://streeteasy.com/building/the-pianist/ph7f","",None),
("Too far","30-77 Vernon Blvd #418W (Astoria West)",1,1,"Not listed","Corporate (534 units)",4375,2,22,"30 Av (N/W)",0.68,"Garage/valet",None,"22-month lease","https://streeteasy.com/building/astoria-west/418w","",None),
("Too far","30-17 12th St #303 (The Waterlyn)",1,1,"Yes","Corporate (124 units)",3525,2,18,"Astoria Blvd (N/W)",0.68,"Not listed",None,"","https://streeteasy.com/building/the-waterlyn/303","",None),
("Too far","22-51 45th St #4B (Fabric)",1,1,"Yes","Mid-size owner (64 units)",3795,1.5,18,"Astoria–Ditmars (N/W)",0.55,"Not listed",None,"","https://streeteasy.com/building/fabric-astoria/4b","",None),
("Off market","37-05 30th St #508 (Dutch House)",1,1,"Yes","Corporate (186 units; Slate)",3600,0,0,"36 Av (N/W)",0.15,"Garage/valet (price not listed)",None,"Dutch Kills (LIC); building showed no available units Nov 29","https://streeteasy.com/building/dutch-house","",None),
("Off market","37-05 30th St 2BR (Dutch House)",2,None,"Yes","Corporate (186 units; Slate)",6440,0,0,"36 Av (N/W)",0.15,"Garage/valet (price not listed)",None,"Total price incl. fees","https://streeteasy.com/building/dutch-house","",None),
("Meets all","34-16 38th St #761 (The Doria)",2,1,"Yes","Mid-size owner (89 units)",4500,0,0,"Steinway St (M/R)",0.09,"Not listed",None,"","https://streeteasy.com/building/the-doria","Now",None),
("Off market","29-59 Northern Blvd #65D (Sven)",1,1,"Yes","Corporate (958 units; Durst)",4489,0.5,15,"Queens Plaza (E/M/R)",0.09,"Not listed",None,"Dishwasher disputed between sources","https://streeteasy.com/building/sven-29_59-northern-boulevard-long_island_city/65d","",None),
("Confirm detail","32-15 35th St #F5",1,1,"Not listed","Not listed",3600,0,0,"Broadway (N/W)",0.2,"Not listed",None,"Amenities not listed","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Confirm detail","31-56 44th St",2,None,"Not listed","Not listed",4300,0,0,"Steinway St (M/R)",0.25,"Not listed",None,"Amenities not listed","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Borderline walk","26-38 21st St (The Exo)",1,None,"Not listed","Not listed",3500,0,0,"30 Av (N/W)",0.4,"Not listed",None,"","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Borderline walk","24-31 43rd St #2",3,None,"Not listed","Not listed",4495,0,0,"Astoria Blvd (N/W)",0.4,"Not listed",None,"","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Meets all","23-67 31st St #2B",1,1,"Yes","Not listed",4300,0,0,"Astoria–Ditmars (N/W)",0.2,"Not listed",None,"","https://www.zillow.com/homedetails/23-67-31st-St-2B-Astoria-NY-11105/2078712557_zpid/","Now",None),
("Off market","32-24 Steinway St #6",0,1,"No","Not listed (new building)",3250,0,0,"Steinway St (M/R)",0.12,"Not listed",470,"Studio","https://www.zillow.com/homedetails/32-24-Steinway-St-6-Astoria-NY-11103/457755348_zpid/","",None),
("Confirm detail","30-79 31st St #2",0,1,"Yes","Not listed",3100,0,0,"30 Av (N/W)",0.13,"Not listed",645,"Studio; cooling not listed","https://www.zillow.com/homedetails/3079-31st-St-2-Astoria-NY-11102/466647502_zpid/","Now",None),
("Confirm detail","46-01 Newtown Rd #1",1,1,"No","Not listed",3600,0,0,"46 St (M/R)",0.1,"Not listed",None,"Dishwasher and cooling not listed","https://www.zillow.com/homedetails/46-01-Newtown-Rd-1-Astoria-NY-11103/466358640_zpid/","Now",None),
("Meets all","34-16 38th St #112 (The Doria)",1,1.5,"Yes","Mid-size owner (89 units)",4600,0,0,"Steinway St (M/R)",0.09,"Not listed",1042,"Duplex","https://streeteasy.com/building/the-doria","Now",None),
("Meets all","38-02 Broadway #2Z",2,2,"No","Not listed (new building)",4850,0,0,"Steinway St (M/R)",0.05,"Ask (not priced)",None,"","https://www.zillow.com/homedetails/38-02-Broadway-2Z-Astoria-NY-11103/465133437_zpid/","Now",None),
("Off market","32-57 38th St #1B",1,1,"No","Not listed (new building)",3600,0,0,"Steinway St (M/R)",0.07,"Ask (not priced)",620,"Confirm unit (1A vs 1B)","https://www.zillow.com/homedetails/32-57-38th-St-1B-Astoria-NY-11103/448844736_zpid/","Now",None),
("Confirm detail","29-26 Newtown Ave #2R",2,1,"No","Not listed",3750,0,0,"30 Av (N/W)",0.12,"Ask (not priced)",None,"Mini-splits; dishwasher not stated","https://www.zillow.com/homedetails/29-26-Newtown-Ave-2R-Astoria-NY-11102/465817667_zpid/","Now",None),
("Confirm detail","32-18 34th St #3A",2,1,"No","Not listed",3500,0,0,"Broadway (N/W)",0.15,"Space (price not listed)",None,"Cooling not stated","https://www.zillow.com/homedetails/3218-34th-St-3A-Astoria-NY-11106/465346898_zpid/","Now",None),
]
items=[]
for r in R:
    fit,addr,b,ba,gym,ll,rent,free,lease,stop,mi,park,sf,note,url,mv,pc=r
    ne=rent*(lease-free)/lease if free and lease else rent
    mo=ne+(pc or 0)
    g=G.get(norm(addr))
    if not g: print("NOGEO",addr); continue
    items.append(dict(k="rent",fit=fit,a=addr,b=b,ba=ba,gym=gym,ll=ll,price=rent,ne=round(ne),mo=round(mo),parkTBD=pc is None and park not in("Street","Not listed"),hasPark=park not in ("Street","Not listed"),
        free=free,lease=lease,stop=stop,mi=mi,park=park,sf=sf,note=note,url=url,mv=mv,pick=addr in PICKS,p=xy(*g)))
# sales: fit, addr, beds, baths, price, est(None), pi, own, laundry, cooling, cc, tax, stop, mi, sf, park, gym, note, url
S=[
("Meets all","30-78 29th St #2B (The Parisian)",2,2,995000,6830,5430,"Condo","In unit","Central air","30 Av (N/W)",0.18,780,"Garage","Yes","Sponsor unit","https://streeteasy.com/building/the-parisian/2b"),
("Meets all","30-78 29th St #6D (The Parisian)",2,2,1150000,None,6276,"Condo","In unit","Central air","30 Av (N/W)",0.18,811,"Garage","Yes","","https://streeteasy.com/building/the-parisian/6d"),
("Meets all","30-70 29th St #Garden (The Calista)",2,1.5,949000,6146,5179,"Condo","In unit","Central air","30 Av (N/W)",0.17,1083,"Not listed","Not listed","Layout may be a 1-bed","https://streeteasy.com/building/the-calista/garden"),
("Meets all","21-11 31st St #4K (Rowan II)",2,1,1095000,7250,5976,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.25,790,"Not listed","Yes","New dev","https://streeteasy.com/building/rowan-ii/4k"),
("Meets all","21-11 31st St #5LL (Rowan II)",2,2,1250000,8264,6822,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.25,903,"Not listed","Yes","","https://streeteasy.com/building/rowan-ii/5ll"),
("Meets all","21-11 31st St #2P (Rowan II)",2,2,1350000,8900,7368,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.25,917,"Not listed","Yes","Pool","https://streeteasy.com/building/rowan-ii/2p"),
("Meets all","25-23 Newtown Ave #2D (Roma)",2,2,1175000,9108,6412,"Condo","In unit","Central air","30 Av (N/W)",0.23,1043,"Garage","Yes","High taxes","https://streeteasy.com/building/roma-condominium/2d"),
("Meets all","21-21 31st St #2C (Rowan I)",3,2,2250000,None,12279,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.21,1362,"Not listed","Not listed","Price up from $2,149,000","https://streeteasy.com/building/the-rowan-i/2c"),
("Meets all","21-11 31st St #2AA (Rowan II)",1,1,695000,None,3793,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.25,530,"Not listed","Yes","","https://streeteasy.com/building/rowan-ii/2aa"),
("Meets all","30-70 29th St #3F (The Calista)",1,1,750000,None,4093,"Condo","In unit","Central air","30 Av (N/W)",0.17,676,"Not listed","Not listed","","https://streeteasy.com/building/the-calista/3f"),
("Meets all","30-78 29th St #4D (The Parisian)",1,1,770000,5265,4202,"Condo","In unit","Central air","30 Av (N/W)",0.18,578,"Garage","Yes","","https://streeteasy.com/building/the-parisian/4d"),
("Meets all","25-23 Newtown Ave #5D (Roma)",1,1,775000,5510,4229,"Condo","In unit","Central air","30 Av (N/W)",0.23,617,"Garage","Yes","","https://streeteasy.com/building/roma-condominium/5d"),
("Meets all","21-17 31st Ave #3J (Verona)",1,1,870000,None,4748,"Condo","In unit","Central air","30 Av (N/W)",0.2,795,"Not listed","Not listed","","https://streeteasy.com/building/verona-condominium/sale/1842965"),
("Borderline walk","23-23 30th Rd #4C",1,1,625000,None,3410,"Condo","In unit","Central air","30 Av (N/W)",0.27,656,"Not listed","Not listed","Price up from $610,000","https://streeteasy.com/building/23_23-30-road-astoria/4c"),
("Borderline walk","25-88 38th St #2A (Orion)",1,1,710000,None,3875,"Condo","In unit","Central air","Astoria Blvd (N/W)",0.33,None,"Not listed","Not listed","","https://streeteasy.com/building/orion-astoria/2a"),
("Borderline walk","21-22 33rd Ave #2B (Terrace 33)",2,2,940000,None,5130,"Condo","In unit","Central air","Broadway (N/W)",0.36,730,"Not listed","Not listed","","https://streeteasy.com/building/terrace-33/2b"),
("Borderline walk","28-08 21st St #3A (Twenty8)",2,2,815000,5442,4448,"Condo","In unit","Central air","30 Av (N/W)",0.41,687,"Garage","Yes","","https://streeteasy.com/building/twenty8/3a"),
("Borderline walk","28-06 21st St #2FA",1,1,718000,None,3918,"Condo","In unit","Mini-splits","30 Av (N/W)",0.42,664,"Not listed","Yes","HOA figure looks wrong","https://www.redfin.com/NY/Astoria/2806-21st-St-11102/unit-2FA/home/184240791"),
("Borderline walk","24-51 38th St #B2 (Astoria Lights)",2,1,599000,4181,3269,"Co-op","In unit","Not listed","Astoria Blvd (N/W)",0.31,None,"Not listed","Yes","Maintenance includes taxes","https://streeteasy.com/building/24_51-38-street-astoria/b2"),
("Borderline walk","24-65 38th St #C6 (Astoria Lights)",2,1,649000,4452,3542,"Co-op","In unit","Not listed","Astoria Blvd (N/W)",0.31,None,"Not listed","Yes","Sponsor unit, no board approval","https://streeteasy.com/building/24_65-38-street-astoria/c6"),
("Confirm detail","21-05 33rd St #5G",2,1,249000,2982,1359,"Co-op","In unit","Not listed","Astoria–Ditmars (N/W)",0.21,None,"Not listed","No","Ask about resale or income restrictions","https://streeteasy.com/building/21_05-33-street-astoria/5g"),
("Confirm detail","21-48 35th St #4C",2,1,288250,1623,0,"Co-op","In unit","Not listed","Astoria–Ditmars (N/W)",0.21,None,"Not listed","No","Cash only","https://streeteasy.com/building/21_48-35-street-astoria/4c"),
]
for s in S:
    fit,addr,b,ba,price,est,pi,own,laun,cool,stop,mi,sf,park,gym,note,url=s
    g=G.get(norm(addr))
    if not g: print("NOGEO",addr); continue
    items.append(dict(k="buy",fit=fit,a=addr,b=b,ba=ba,price=price,mo=est if est is not None else pi+100,chargesTBD=est is None,pi=pi,own=own,laun=laun,cool=cool,stop=stop,mi=mi,sf=sf,park=park,gym=gym,
        ll=("Seller: "+own),hasPark=park!="Not listed",note=note,url=url,pick=False,p=xy(*g)))
ST=[("Astoria–Ditmars Blvd","NW",40.775036,-73.912034),("Astoria Blvd","NW",40.770258,-73.917843),("30 Av","NW",40.766779,-73.921479),("Broadway","NW",40.76182,-73.925508),("36 Av","NW",40.756804,-73.929575),("39 Av–Dutch Kills","NW",40.752882,-73.932755),("Queensboro Plaza","NW7",40.750582,-73.940202),
("Steinway St","MR",40.756879,-73.92074),("46 St","MR",40.756312,-73.913333),("Northern Blvd","MR",40.752885,-73.906006),("36 St","MR",40.752039,-73.928781),("Queens Plaza","EMR",40.748973,-73.937243)]
LBL={"NW":"N W","NW7":"N W 7","MR":"M R","EMR":"E M R"}
st=[dict(n=n,l=l,lbl=LBL[l],ar="astoria",p=xy(a,b)) for n,l,a,b in ST]
for it in items: it["ar"]="astoria"
# extra areas
import areas
G2={}
for line in open(os.path.join(HERE,'geo2.txt')):
    k,la,lo=line.strip().split('|'); G2[k]=(float(la),float(lo))
for r in areas.A:
    ar,gk,fit,addr,b,ba,gym,ll,rent,free,lease,stop,mi,park,sf,note,url,mv,pc=r
    ne=rent*(lease-free)/lease if free and lease else rent
    items.append(dict(k="rent",ar=ar,fit=fit,a=addr,b=b,ba=ba,gym=gym,ll=ll,price=rent,ne=round(ne),mo=round(ne+(pc or 0)),parkTBD=pc is None and park not in("Street","Not listed"),hasPark=park not in ("Street","Not listed"),
        free=free,lease=lease,stop=stop,mi=mi,park=park,sf=sf,note=note,url=url,mv=mv,pick=False,p=xy(*G2[gk])))
st+=[dict(n=n,l=l,lbl=lb,ar=ar,p=xy(a,b)) for n,l,lb,a,b,ar in areas.ST2]
S_=dict((n,(a,b)) for n,l,a,b in ST); S_.update((n,(a,b)) for n,l,lb,a,b,ar in areas.ST2)
CSQ_EM=(40.747846,-73.946)
LINES=[("#FCCC0A",["Astoria–Ditmars Blvd","Astoria Blvd","30 Av","Broadway","36 Av","39 Av–Dutch Kills","Queensboro Plaza"]),
("#FF6319",["Northern Blvd","46 St","Steinway St","36 St","Queens Plaza"]),
("#B933AD",["5 Av","Grand Central","Vernon Blvd–Jackson Av","Hunters Point Av","Court Sq","Queensboro Plaza"]),
("#0039A6",["5 Av/53 St","Lexington Av/53 St",CSQ_EM,"Queens Plaza"]),
("#FCCC0A",["5 Av/59 St","Lexington Av/59 St","Queensboro Plaza"]),
("#6CBE45",["Nassau Av","Greenpoint Av","21 St","Court Sq"]),
("#B933AD",["Queensboro Plaza","33 St–Rawson","40 St–Lowery","46 St–Bliss","52 St","61 St–Woodside","69 St","Jackson Hts–Roosevelt Av","82 St","90 St–Elmhurst Av","Junction Blvd"]),
("#00933C",["96 St","86 St","77 St","68 St–Hunter College","Lexington Av/59 St"]),
("#FCCC0A",["96 St (Q)","86 St (Q)","72 St","Lexington Av/63 St"]),
("#FF6319",["Jackson Hts–Roosevelt Av","65 St","Northern Blvd"])]
lines=[dict(c=c,p=[xy(*(S_[x] if isinstance(x,str) else x)) for x in seq]) for c,seq in LINES]
json.dump(dict(items=items,st=st,lines=lines),open(os.path.join(HERE,'data.json'),'w'),separators=(',',':'))
print(len(items), len(json.dumps(items)))
