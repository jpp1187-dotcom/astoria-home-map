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
('Off market', '29-19 Newtown Ave #A', 2, 2, 'Yes', 'Mid-size owner (44 units)', 4800, 0, 0, '30 Av (N/W)', 0.14, 'Garage (price not listed)', 980, 'Every must-have plus parking and gym; building shows no units available Dec 2', 'https://streeteasy.com/building/29_19-newtown-avenue-astoria/a', '', None),
("Meets all","25-38 35th St #4B",2,2,"No","Small landlord (2-family house)",4700,0,0,"Astoria Blvd (N/W)",0.14,"Street",None,"Balcony and roof deck; pets OK","https://streeteasy.com/building/25_38-35-street-astoria/4b","Now",0),
("Meets all","23-25 28th St #2B",2,1,"No","Small landlord (6 units)",4750,0,0,"Astoria–Ditmars (N/W)",0.14,"Street",800,"Price cut from $5,250 on Nov 30","https://streeteasy.com/building/23_25-28-street-astoria/2b","Now",0),
("Meets all","30-85 31st St #6E",2,2,"Yes","Small landlord (17 units)",5250,0,0,"30 Av (N/W)",0.16,"Not listed",1288,"Price cut from $5,600 on Nov 15","https://streeteasy.com/building/30_85-31-street-astoria/6e","",None),
('Meets all', '35-17 30th St #1', 2, 2, 'No', 'Small landlord (2-family house)', 7500, 0, 0, '36 Av (N/W)', 0.08, 'Not listed', 2200, 'Flex 3-bed; cut from $7,950; Price cut from $7,700 on Dec 3 (RentHop relisted it as #GARDEN: 2,200 sq ft, in-unit W/D, dishwasher, central air)', 'https://streeteasy.com/building/35_17-30-street-astoria/1', 'Now', None),
('Off market', '35-45 32nd St #3', 3, 1, 'No', 'Small landlord (6 units)', 4800, 0, 0, '36 Av (N/W)', 0.08, 'Not listed', 1200, 'Central HVAC, new W/D; Price cut from $5,000 on Nov 30; building shows no units available Dec 2', 'https://streeteasy.com/building/35_45-32-street-astoria/3', '', None),
('Off market', '35-04 28th St #2', 3, 2, 'No', 'Small landlord (3-family house)', 5250, 0, 0, '36 Av (N/W)', 0.19, 'Available (price not listed)', 1005, 'Mitsubishi mini-splits in every room; building shows no units available Dec 2', 'https://streeteasy.com/building/35_04-28-street-astoria/2', '', None),
("Meets all","30-40 35th St #1",3,2,"No","Small landlord (3-family house)",6500,0,0,"30 Av (N/W)",0.19,"Garage (price not listed)",1800,"Pending gas inspection","https://streeteasy.com/building/30_40-35-street-astoria/1","Dec 15",None),
("Off market","22-50 33rd St #3R",1,1,"No","Small landlord (10 units)",3450,0,0,"Astoria–Ditmars (N/W)",0.07,"Street",None,"W/D installed after current tenant leaves; in contract Nov 29","https://streeteasy.com/building/the-view-at-the-penelope/3r","Dec 1",0),
("Meets all","34-35 44th St #524 (Hearthstone)",1,1,"Yes","Corporate (354 units; Greystar)",4630,0,0,"Steinway St (M/R)",0.22,"Yes (price not listed)",None,"","https://streeteasy.com/building/hearthstone-34_35-44th-street-long_island_city/524","Now",None),
('Off market', '28-15 35th St #4A', 1, 1, 'No', 'Small landlord (20 units)', 3850, 0, 0, '30 Av (N/W)', 0.23, 'Garage (price not listed)', 650, 'Best bet for a Jan 1 start; in contract Dec 2', 'https://streeteasy.com/building/28_15-35-street-astoria/4a', 'Dec 15', None),
("Meets all","25-11 34th St #2R (Stori 34)",3,2,"No","Small landlord (7 units)",5250,0,0,"Astoria Blvd (N/W)",0.12,"Not listed",None,"Listing features show W/D, dishwasher and central air","https://streeteasy.com/building/stori-34/2r","",None),
('Off market', '34-32 43rd St #1W', 3, 2, 'No', 'Small landlord (6 units)', 4950, 0, 0, 'Steinway St (M/R)', 0.14, 'Garage (price not listed)', 1400, '6 Mitsubishi mini-splits confirmed; in-unit W/D unconfirmed; also listed as #1 with 1 month free on 18 months; off market Dec 3', 'https://streeteasy.com/building/34_32-43-street-long_island_city/1w', '', None),
("Confirm detail","25-03 32nd St #4C",2,1,"No","Not listed (new building)",4999,0,0,"Astoria Blvd (N/W)",0.17,"Outdoor, $300/mo",None,"Confirm the cooling type","https://www.redfin.com/NY/Astoria/2503-32nd-St-11102/unit-4C/home/173214533","Now",300),
("Off market","32-38 32nd St #Top3",2,1,"Not listed","Not listed",4499,0,0,"Broadway (N/W)",0.08,"Not listed",None,"Cooling not stated","https://www.zillow.com/homedetails/32-38-32nd-St-TOP3-Astoria-NY-11106/466754133_zpid/","",None),
("Borderline walk","30-25 21st St #PHA (Milan)",1,1,"Yes","Small landlord (condo owner)",3750,0,0,"30 Av (N/W)",0.39,"Not listed",None,"Price cut from $3,995 on Nov 30","https://streeteasy.com/building/milan-condominium-astoria/pha","",None),
('Off market', '31-16 21st St #2G (Oasis)', 1, 1, 'Yes', 'Small landlord (owner-listed condo)', 3500, 0, 0, 'Broadway (N/W)', 0.44, 'Not listed', None, 'no longer listed Dec 2', 'https://streeteasy.com/building/oasis-condominium/2g', '', None),
('Off market', '30-50 21st St #2M (Montenegro)', 1, 1, 'Yes', 'Mid-size owner (65 units)', 3200, 0, 0, '30 Av (N/W)', 0.43, 'Not listed', None, 'off market Dec 2', 'https://streeteasy.com/building/the-montenegro-of-astoria/2m', 'Now', None),
('Off market', '4-34 26th Ave #508 (One Astoria Cove)', 2, 2, 'Yes', 'Corporate (KS Group)', 5350, 3, 15, '30 Av (N/W)', 0.8, 'Not listed', None, '3 months free on a 15-month lease; Price cut from $5,656 on Nov 30; off market (seen Dec 2)', 'https://streeteasy.com/building/one-astoria-cove/508', '', None),
('Off market', '4-34 26th Ave #403 (One Astoria Cove)', 1, 1, 'Yes', 'Corporate (KS Group)', 4360, 3, 15, '30 Av (N/W)', 0.8, 'Not listed', None, '3 months free on a 15-month lease; no longer listed Dec 2', 'https://streeteasy.com/building/one-astoria-cove/403', '', None),
('Off market', '11-14 35th Ave #912 (Nova Astoria)', 2, 2, 'Not listed', 'Corporate (165 units)', 5650, 1.5, 18, '36 Av (N/W)', 0.61, 'Not listed', None, '1.5 months free on an 18-month lease; Price cut from $5,700 on Nov 30; off market (seen Dec 2)', 'https://streeteasy.com/building/nova-astoria/912', '', None),
("Too far","10 Halletts Point #PH1",2,2,"Not listed","Corporate (Durst)",6407,1.5,12,"30 Av (N/W)",1.0,"Not listed",None,"","https://streeteasy.com/building/10-halletts-point/ph1","",None),
('Off market', '30 Halletts Point #3-2802', 2, 2, 'Not listed', 'Corporate (Durst)', 6442, 2, 12, '30 Av (N/W)', 1.0, 'Not listed', None, 'no longer listed Dec 2', 'https://streeteasy.com/building/30-halletts-point-astoria/32802', '', None),
('Off market', '26-46 4th St #PH7F (The Pianist)', 2, 2, 'Yes', 'Mid-size owner (69 units)', 3827, 1, 18, '30 Av (N/W)', 0.85, 'Not listed', None, 'no longer listed Dec 2', 'https://streeteasy.com/building/the-pianist/ph7f', '', None),
('Off market', '30-77 Vernon Blvd #418W (Astoria West)', 1, 1, 'Not listed', 'Corporate (534 units)', 4375, 2, 22, '30 Av (N/W)', 0.68, 'Garage/valet', None, '22-month lease; rented Dec 1', 'https://streeteasy.com/building/astoria-west/418w', '', None),
("Too far","30-17 12th St #303 (The Waterlyn)",1,1,"Yes","Corporate (124 units)",3525,2,18,"Astoria Blvd (N/W)",0.68,"Not listed",None,"","https://streeteasy.com/building/the-waterlyn/303","",None),
("Too far","22-51 45th St #4B (Fabric)",1,1,"Yes","Mid-size owner (64 units)",3795,1.5,18,"Astoria–Ditmars (N/W)",0.55,"Not listed",None,"","https://streeteasy.com/building/fabric-astoria/4b","",None),
("Off market","37-05 30th St #508 (Dutch House)",1,1,"Yes","Corporate (186 units; Slate)",3600,0,0,"36 Av (N/W)",0.15,"Garage/valet (price not listed)",None,"Dutch Kills (LIC); building showed no available units Nov 29","https://streeteasy.com/building/dutch-house","",None),
("Off market","37-05 30th St 2BR (Dutch House)",2,None,"Yes","Corporate (186 units; Slate)",6440,0,0,"36 Av (N/W)",0.15,"Garage/valet (price not listed)",None,"Total price incl. fees","https://streeteasy.com/building/dutch-house","",None),
("Meets all","34-16 38th St #761 (The Doria)",2,1,"Yes","Mid-size owner (89 units)",4500,0,0,"Steinway St (M/R)",0.09,"Not listed",None,"","https://streeteasy.com/building/the-doria","Now",None),
("Off market","29-59 Northern Blvd #65D (Sven)",1,1,"Yes","Corporate (958 units; Durst)",4489,0.5,15,"Queens Plaza (E/M/R)",0.09,"Not listed",None,"Dishwasher disputed between sources","https://streeteasy.com/building/sven-29_59-northern-boulevard-long_island_city/65d","",None),
('Off market', '32-15 35th St #F5', 1, 1, 'Not listed', 'Not listed', 3400, 0, 0, 'Broadway (N/W)', 0.2, 'Not listed', None, 'Amenities not listed; Price cut from $3,600 on Nov 30; off market (seen Dec 2)', 'https://streeteasy.com/building/32_15-35-street-astoria/f5', 'Now', None),
("Off market","31-56 44th St",2,None,"Not listed","Not listed",4300,0,0,"Steinway St (M/R)",0.25,"Not listed",None,"No units available on StreetEasy as of Nov 30","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Borderline walk","26-38 21st St (The Exo)",1,None,"Not listed","Not listed",3500,0,0,"30 Av (N/W)",0.4,"Not listed",None,"","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Borderline walk","24-31 43rd St #2",3,1.5,"Not listed","Not listed",4295,0,0,"Astoria Blvd (N/W)",0.4,"Not listed",1500,"Price cut from $4,495 on Nov 30 (ApartmentFinder lists it as unit 3)","https://www.apartments.com/astoria-ny/washer-dryer/","",None),
("Meets all","23-67 31st St #2B",1,1,"Yes","Not listed",4300,0,0,"Astoria–Ditmars (N/W)",0.2,"Not listed",None,"","https://www.zillow.com/homedetails/23-67-31st-St-2B-Astoria-NY-11105/2078712557_zpid/","Now",None),
("Off market","32-24 Steinway St #6",0,1,"No","Not listed (new building)",3250,0,0,"Steinway St (M/R)",0.12,"Not listed",470,"Studio","https://www.zillow.com/homedetails/32-24-Steinway-St-6-Astoria-NY-11103/457755348_zpid/","",None),
("Confirm detail","30-79 31st St #2",0,1,"Yes","Not listed",3100,0,0,"30 Av (N/W)",0.13,"Not listed",645,"Studio; cooling not listed","https://www.zillow.com/homedetails/3079-31st-St-2-Astoria-NY-11102/466647502_zpid/","Now",None),
("Confirm detail","46-01 Newtown Rd #1",1,1,"No","Not listed",3600,0,0,"46 St (M/R)",0.1,"Not listed",None,"Dishwasher and cooling not listed","https://www.zillow.com/homedetails/46-01-Newtown-Rd-1-Astoria-NY-11103/466358640_zpid/","Now",None),
("Meets all","34-16 38th St #112 (The Doria)",1,1.5,"Yes","Mid-size owner (89 units)",4600,0,0,"Steinway St (M/R)",0.09,"Not listed",1042,"Duplex","https://streeteasy.com/building/the-doria","Now",None),
('Off market', '38-02 Broadway #2Z', 2, 2, 'No', 'Not listed (new building)', 4850, 0, 0, 'Steinway St (M/R)', 0.05, 'Ask (not priced)', None, 'off market (seen Dec 2)', 'https://www.zillow.com/homedetails/38-02-Broadway-2Z-Astoria-NY-11103/465133437_zpid/', 'Now', None),
("Off market","32-57 38th St #1B",1,1,"No","Not listed (new building)",3600,0,0,"Steinway St (M/R)",0.07,"Ask (not priced)",620,"Confirm unit (1A vs 1B)","https://www.zillow.com/homedetails/32-57-38th-St-1B-Astoria-NY-11103/448844736_zpid/","Now",None),
("Confirm detail","29-26 Newtown Ave #2R",2,1,"No","Not listed",3750,0,0,"30 Av (N/W)",0.12,"Ask (not priced)",None,"Ductless mini-splits confirmed; dishwasher not stated","https://www.zillow.com/homedetails/29-26-Newtown-Ave-2R-Astoria-NY-11102/465817667_zpid/","Now",None),
("Confirm detail","32-18 34th St #3A",2,1,"No","Not listed",3500,0,0,"Broadway (N/W)",0.15,"Space (price not listed)",None,"Cooling not stated","https://www.zillow.com/homedetails/3218-34th-St-3A-Astoria-NY-11106/465346898_zpid/","Now",None),
('Meets all', '31-53 Steinway St #PH1', 2, 1, 'Not listed', 'Small landlord (2 units)', 3795, 0, 0, 'Steinway St (M/R)', 0.1, 'Not listed', None, 'New Nov 30; vented W/D, dishwasher, split-unit HVAC; Price cut from $4,000 on Dec 2', 'https://streeteasy.com/building/31_53-steinway-street-astoria/ph1', 'Dec 1', None),
("Meets all","32-57 38th St #3C",2,1,"Not listed","Small landlord (about 10 units, by owner)",4750,0,0,"Steinway St (M/R)",0.15,"Available (price not listed)",760,"New Nov 30; central air, balcony; one month free option (terms not stated)","https://renthop.com/listings/32-57-38th-street/3c/73532765","Now",None),
("Meets all","32-57 38th St #3B",2,1,"Not listed","Small landlord (about 10 units, by owner)",4750,0,0,"Steinway St (M/R)",0.15,"Available (price not listed)",760,"New Nov 30; same specs as #3C; RentHop search shows $4,500","https://renthop.com/listings/32-57-38th-street/3b/73532778","Now",None),
("Meets all","25-38 35th St #1",2,2.5,"Not listed","Small landlord (2-family house)",5500,0,0,"Astoria Blvd (N/W)",0.14,"Not listed",None,"New Nov 30; duplex, balcony, storage","https://streeteasy.com/building/25_38-35-street-astoria/1","Now",None),
("Borderline walk","23-77 24th St #2",3,2,"Not listed","Small landlord (3-family house)",5300,0,0,"Astoria Blvd (N/W)",0.36,"Garage (extra, price not listed)",None,"New Nov 30; central air plus split units; Price up from $4,999 on Nov 11","https://streeteasy.com/building/23_77-24-street-astoria/2","Now",None),
("Confirm detail","34-35 44th St #240 (Hearthstone)",2,2,"Yes","Corporate (354 units; Greystar)",5500,0,0,"Steinway St (M/R)",0.22,"Garage (price not listed)",720,"New Nov 30; plus $70/mo amenity fee; cooling not listed; Price up $100 on Nov 17","https://streeteasy.com/building/hearthstone-34_35-44th-street-long_island_city/240","Now",None),
("Too far","47-12 28th Ave #1",3,2,"Not listed","Small landlord (single-family house)",5100,0,0,"46 St (M/R)",0.5,"Not listed",None,"New Nov 30; garden","https://streeteasy.com/building/47_12-28-avenue-astoria/1","Now",None),
('Meets all', '34-32 43rd St #1', 3, 2, 'No', 'Small landlord (6 units)', 4950, 1, 18, 'Steinway St (M/R)', 0.14, 'Garage (price not listed)', 1400, 'New Dec 3; same apartment as the delisted #1W; central air plus 6 Mitsubishi mini-splits, in-unit W/D, dishwasher; 1 month free on 18 months (net $4,675)', 'https://streeteasy.com/building/34_32-43-street-long_island_city/1', 'Now', None),
('Confirm detail', '30-38 31st St #2', 2, 2, 'Not listed', 'Not listed (9-unit elevator building, built 2024)', 5500, 0, 0, '30 Av (N/W)', 0.05, 'Not listed', None, 'New Dec 3; in-unit W/D, dishwasher, private outdoor space, elevator, live-in super; StreetEasy building features list central air, but the unit listing does not state cooling; RentHop says 3 beds, description says 2-bedroom; Bond New York', 'https://renthop.com/listings/30-38-31st-street/2/73856822', 'Now', None),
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
('Meets all', '21-21 31st St #2C (Rowan I)', 3, 2, 2149000, None, 11728, 'Condo', 'In unit', 'Central air', 'Astoria–Ditmars (N/W)', 0.21, 1362, 'Not listed', 'Not listed', 'Back to $2,149,000 per Dec 2 listing page', 'https://streeteasy.com/building/the-rowan-i/2c'),
("Meets all","21-11 31st St #2AA (Rowan II)",1,1,695000,None,3793,"Condo","In unit","Central air","Astoria–Ditmars (N/W)",0.25,530,"Not listed","Yes","","https://streeteasy.com/building/rowan-ii/2aa"),
("Meets all","30-70 29th St #3F (The Calista)",1,1,750000,None,4093,"Condo","In unit","Central air","30 Av (N/W)",0.17,676,"Not listed","Not listed","","https://streeteasy.com/building/the-calista/3f"),
("Meets all","30-78 29th St #4D (The Parisian)",1,1,770000,5265,4202,"Condo","In unit","Central air","30 Av (N/W)",0.18,578,"Garage","Yes","","https://streeteasy.com/building/the-parisian/4d"),
("Meets all","25-23 Newtown Ave #5D (Roma)",1,1,775000,5510,4229,"Condo","In unit","Central air","30 Av (N/W)",0.23,617,"Garage","Yes","","https://streeteasy.com/building/roma-condominium/5d"),
("Meets all","21-17 31st Ave #3J (Verona)",1,1,870000,None,4748,"Condo","In unit","Central air","30 Av (N/W)",0.2,795,"Not listed","Not listed","","https://streeteasy.com/building/verona-condominium/sale/1842965"),
("Borderline walk","23-23 30th Rd #4C",1,1,625000,None,3410,"Condo","In unit","Central air","30 Av (N/W)",0.27,656,"Not listed","Not listed","Price up from $610,000 (search card still shows $610,000; confirm)","https://streeteasy.com/building/23_23-30-road-astoria/4c"),
("Borderline walk","25-88 38th St #2A (Orion)",1,1,710000,None,3875,"Condo","In unit","Central air","Astoria Blvd (N/W)",0.33,None,"Not listed","Not listed","","https://streeteasy.com/building/orion-astoria/2a"),
("Borderline walk","21-22 33rd Ave #2B (Terrace 33)",2,2,940000,None,5130,"Condo","In unit","Central air","Broadway (N/W)",0.36,730,"Not listed","Not listed","","https://streeteasy.com/building/terrace-33/2b"),
('Off market', '28-08 21st St #3A (Twenty8)', 2, 2, 815000, 5442, 4448, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.41, 687, 'Garage', 'Yes', 'no longer listed Dec 2', 'https://streeteasy.com/building/twenty8/3a'),
("Borderline walk","28-06 21st St #2FA",1,1,718000,None,3918,"Condo","In unit","Mini-splits","30 Av (N/W)",0.42,664,"Not listed","Yes","HOA figure looks wrong; sale status not confirmed Nov 30","https://www.redfin.com/NY/Astoria/2806-21st-St-11102/unit-2FA/home/184240791"),
("Borderline walk","24-51 38th St #B2 (Astoria Lights)",2,1,599000,4181,3269,"Co-op","In unit","Not listed","Astoria Blvd (N/W)",0.31,None,"Not listed","Yes","Maintenance includes taxes","https://streeteasy.com/building/24_51-38-street-astoria/b2"),
('Off market', '24-65 38th St #C6 (Astoria Lights)', 2, 1, 649000, 4452, 3542, 'Co-op', 'In unit', 'Not listed', 'Astoria Blvd (N/W)', 0.31, None, 'Not listed', 'Yes', 'Sponsor unit, no board approval; search card shows $575,000, so ask about a cut; off market Dec 3', 'https://streeteasy.com/building/24_65-38-street-astoria/c6'),
("Confirm detail","21-05 33rd St #5G",2,1,249000,2982,1359,"Co-op","In unit","Not listed","Astoria–Ditmars (N/W)",0.21,None,"Not listed","No","Ask about resale or income restrictions","https://streeteasy.com/building/21_05-33-street-astoria/5g"),
("Confirm detail","21-48 35th St #4C",2,1,288250,1623,0,"Co-op","In unit","Not listed","Astoria–Ditmars (N/W)",0.21,None,"Not listed","No","Cash only","https://streeteasy.com/building/21_48-35-street-astoria/4c"),
("Meets all", "30-78 29th St #6C (The Parisian)", 2, 2, 1215000, 8027, 6631, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.18, 759, "Garage", "Yes", "New Nov 30; Sponsor; 12 months common charges covered", "https://streeteasy.com/building/the-parisian/6c"),
("Meets all", "30-78 29th St #7C (The Parisian)", 2, 2, 1495000, 9881, 8159, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.18, 955, "Garage", "Yes", "New Nov 30; Sponsor", "https://streeteasy.com/building/the-parisian/7c"),
("Meets all", "30-78 29th St #3A (The Parisian)", 1, 1, 855000, 5801, 4666, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.18, 621, "Garage", "Yes", "New Nov 30; Sponsor; incentives", "https://streeteasy.com/building/the-parisian/3a"),
("Meets all", "30-78 29th St #2D (The Parisian)", 1, 1, 790000, 5442, 4311, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.18, 619, "Garage", "Yes", "New Nov 30; Storage", "https://streeteasy.com/building/the-parisian/2d"),
("Meets all", "30-78 29th St #5D (The Parisian)", 1, 1, 775000, 5292, 4229, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.18, 578, "Garage", "Yes", "New Nov 30; Incentives", "https://streeteasy.com/building/the-parisian/5d"),
("Meets all", "21-11 31st St #3F (Rowan II)", 2, 2, 1295000, 8561, 7067, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 918, "Garage", "Yes", "New Nov 30; Pool", "https://streeteasy.com/building/rowan-ii/3f"),
("Meets all", "21-11 31st St #4O (Rowan II)", 2, 2, 1445000, 9381, 7886, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 918, "Not listed", "Yes", "New Nov 30", "https://streeteasy.com/building/rowan-ii/4o"),
('Off market', '21-11 31st St #PH2D (Rowan II)', 2, 2, 1645000, 10552, 8977, 'Condo', 'In unit', 'Central air', 'Astoria–Ditmars (N/W)', 0.25, 974, 'Not listed', 'Yes', 'New Nov 30; Penthouse; off market (seen Dec 2)', 'https://streeteasy.com/building/rowan-ii/ph2d'),
("Meets all", "21-11 31st St #PH2F (Rowan II)", 3, 2.5, 2750000, 17562, 15008, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 1545, "Garage", "Yes", "New Nov 30; Penthouse", "https://streeteasy.com/building/rowan-ii/ph2f"),
("Meets all", "21-11 31st St #3D (Rowan II)", 1, 1, 895000, 5915, 4884, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 612, "Not listed", "Yes", "New Nov 30", "https://streeteasy.com/building/rowan-ii/3d"),
("Meets all", "21-11 31st St #4M (Rowan II)", 1, 1, 800000, 5349, 4366, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 580, "Not listed", "Yes", "New Nov 30", "https://streeteasy.com/building/rowan-ii/4m"),
("Meets all", "21-11 31st St #2K (Rowan II)", 1, 1, 795000, 5335, 4339, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.25, 603, "Not listed", "Yes", "New Nov 30", "https://streeteasy.com/building/rowan-ii/2k"),
("Meets all", "21-21 31st St #PHA (Rowan I)", 3, 2.5, 2250000, 15233, 12279, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.21, 1505, "Indoor spot (extra)", "Yes", "New Nov 30; Cut $200k on Sep 9", "https://streeteasy.com/building/the-rowan-i/pha"),
("Meets all", "21-21 31st St #2L (Rowan I)", 1, 1, 828000, 5924, 4519, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.21, 700, "Building parking", "Yes", "New Nov 30; Search card price; unit page says $875,000", "https://streeteasy.com/building/the-rowan-i/2l"),
("Confirm detail", "21-21 31st St #4J (Rowan I)", 1, 1, 750000, 5248, 4093, "Condo", "In unit", "Not listed", "Astoria–Ditmars (N/W)", 0.21, 599, "Building parking", "Yes", "New Nov 30; Cooling not listed for this unit", "https://streeteasy.com/building/the-rowan-i/4j"),
('Off market', '25-23 Newtown Ave #4A (Roma)', 1, 1, 799000, 5754, 4360, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.23, 632, 'Garage', 'Yes', 'New Nov 30; Sponsor; off market Dec 3', 'https://streeteasy.com/building/roma-condominium/4a'),
("Meets all", "25-23 Newtown Ave #4E (Roma)", 1, 1, 775000, 5636, 4229, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.23, 626, "Garage", "Yes", "New Nov 30; Sponsor", "https://streeteasy.com/building/roma-condominium/4e"),
("Meets all", "25-23 Newtown Ave #3F (Roma)", 1, 1, 825000, 6308, 4502, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.23, 779, "Garage", "Yes", "New Nov 30; High taxes", "https://streeteasy.com/building/roma-condominium/3f"),
("Borderline walk", "28-08 21st St #3D (Twenty8)", 2, 2, 845000, 5632, 4612, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.41, 721, "Garage", "Yes", "New Nov 30; Sponsor", "https://streeteasy.com/building/twenty8/3d"),
("Borderline walk", "28-08 21st St #A2 (Twenty8)", 2, 2, 775000, 5216, 4229, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.41, None, "Garage", "Yes", "New Nov 30; Price cut from $799,000 on Nov 25", "https://streeteasy.com/building/twenty8/a2"),
('Borderline walk', '28-08 21st St #PHA (Twenty8)', 2, 2, 997500, None, 5444, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.41, 712, 'Garage', 'Yes', 'New Nov 30; Free storage unit; Price cut from $1,050,000 on Dec 1', 'https://streeteasy.com/building/twenty8/pha'),
("Borderline walk", "28-08 21st St #5B (Twenty8)", 1, 1, 650000, 4340, 3547, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.41, 524, "Garage", "Yes", "New Nov 30", "https://streeteasy.com/building/twenty8/5b"),
("Borderline walk", "28-08 21st St #2C (Twenty8)", 1, 1, 625000, 4215, 3411, "Condo", "In unit", "Central air", "30 Av (N/W)", 0.41, 557, "Garage", "Yes", "New Nov 30", "https://streeteasy.com/building/twenty8/2c"),
("Borderline walk", "21-22 33rd Ave #3F (Terrace 33)", 2, 2, 955000, 6162, 5212, "Condo", "In unit", "Central air", "Broadway (N/W)", 0.36, 729, "Garage", "Not listed", "New Nov 30; Terrace", "https://streeteasy.com/building/terrace-33/3f"),
("Borderline walk", "21-22 33rd Ave #PH (Terrace 33)", 2, 2, 1400000, 8977, 7640, "Condo", "In unit", "Central air", "Broadway (N/W)", 0.36, 968, "Garage", "Not listed", "New Nov 30; Sponsor pays 12 months HOA", "https://streeteasy.com/building/terrace-33/ph"),
("Confirm detail", "21-22 33rd Ave #F (Terrace 33)", 1, 1, 688000, 4432, 3755, "Condo", "In unit", "Not listed", "Broadway (N/W)", 0.36, 515, "Parking", "Not listed", "New Nov 30; Resale; cooling not listed", "https://streeteasy.com/building/terrace-33/f"),
('Borderline walk', '31-16 21st St #PH1D (Oasis)', 2, 2, 1095000, 7358, 5976, 'Condo', 'In unit', 'Central air', 'Broadway (N/W)', 0.44, None, 'Deeded parking included', 'Yes', 'New Nov 30; $1,095,000 confirmed on Oasis building page (Price Drop, down $45,000) Dec 3', 'https://streeteasy.com/building/oasis-condominium/ph1d'),
("Borderline walk", "25-69 38th St #1R", 1, 1, 620000, 4659, 3384, "Condo", "In unit", "Central air", "Astoria Blvd (N/W)", 0.32, 662, "Not listed", "Not listed", "New Nov 30; Roof deck; Price cut from $650,000", "https://streeteasy.com/building/25_69-38-street-astoria/1r"),
("Borderline walk", "20-08 Steinway St #406 (Sophie)", 1, 1, 629999, 4494, 3438, "Condo", "In unit", "Central air", "Astoria–Ditmars (N/W)", 0.42, 603, "Building parking", "Yes", "New Nov 30; Price cut from $645,000", "https://streeteasy.com/building/sophie-condominium/406"),
("Confirm detail", "23-43 31st Rd #3B (The Alexandra)", 1, 1, 699999, 5051, 3820, "Condo", "In unit", "Not listed", "Broadway (N/W)", 0.25, 602, "Building parking", "Yes", "New Nov 30; Resale; confirm W/D is in the unit and the cooling type", "https://streeteasy.com/building/the-alexandra/3b"),
("Confirm detail", "24-51 38th St #B3 (Astoria Lights)", 2, 1, 625000, 4324, 3411, "Co-op", "In unit", "Not listed", "Astoria Blvd (N/W)", 0.31, None, "Not listed", "Yes", "New Nov 30; Maintenance includes taxes; cooling not listed", "https://streeteasy.com/building/24_51-38-street-astoria/b3"),
('Borderline walk', '21-22 33rd Ave #3B (Terrace 33)', 2, 2, 955000, 5873, 5212, 'Condo', 'In unit', 'Central air', 'Broadway (N/W)', 0.35, 730, 'Garage', 'Not listed', 'New Dec 2; Sponsor; 207 sq ft terrace; $387/mo common + $467/mo taxes', 'https://streeteasy.com/building/terrace-33/3b'),
("Confirm detail", "21-68 35th St #3B", 2, 1, 389000, 3722, 2123, "Co-op", "In unit", "Not listed", "Astoria–Ditmars (N/W)", 0.17, 545, "Not listed", "Not listed", "New Nov 30; Maintenance includes taxes; cooling not listed; virtual doorman", "https://streeteasy.com/building/21_68-35-street-astoria/3b"),
('Meets all', '25-23 Newtown Ave #2C (Roma)', 1, 1, 775000, None, 4229, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.23, 620, 'Garage', 'Yes', 'New Dec 3; Sponsor', 'https://streeteasy.com/building/roma-condominium/2c'),
('Meets all', '25-23 Newtown Ave #5B (Roma)', 1, 1, 799000, None, 4360, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.23, 623, 'Garage', 'Yes', 'New Dec 3; Sponsor', 'https://streeteasy.com/building/roma-condominium/5b'),
('Meets all', '25-23 Newtown Ave #5F (Roma)', 1, 1, 865000, None, 4721, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.23, 779, 'Garage', 'Yes', 'New Dec 3; Sponsor', 'https://streeteasy.com/building/roma-condominium/5f'),
('Borderline walk', '23-22 30th Rd #5A', 2, 2, 888000, 5857, 4846, 'Condo', 'In unit', 'Central air', '30 Av (N/W)', 0.26, None, 'Not listed', 'Not listed', 'New Dec 3; Resale; roof deck; $597/mo common + $414/mo taxes; seen in early-Oct page snapshot, confirm still active', 'https://streeteasy.com/building/23_22-30-road-astoria/5a'),
('Confirm detail', '26-33 28th St #PH4A (Loft28)', 1, 1, 845000, None, 4611, 'Condo', 'In unit', 'Central air', 'Astoria Blvd (N/W)', 0.18, None, 'Not listed', 'Not listed', 'New Dec 3; Resale; Daikin central heat/cool; Bosch W/D in unit; 200 sq ft private terrace; dishwasher not confirmed; $303/mo common', 'https://streeteasy.com/building/loft28-condominium/4a'),
('Confirm detail', '24-65 38th St #A4 (Astoria Lights)', 2, 2, 925000, 6210, 5048, 'Co-op', 'In unit', 'Not listed', 'Astoria Blvd (N/W)', 0.31, None, 'Not listed', 'Yes', 'New Dec 3; Resale; Price cut from $999,900; maintenance $1,162/mo incl. taxes; cooling not listed; confirm W/D is in the unit', 'https://streeteasy.com/building/24_65-38-street-astoria/a4'),
('Confirm detail', '24-51 38th St #C2 (Astoria Lights)', 2, 1, 599000, 4079, 3269, 'Co-op', 'In unit', 'Not listed', 'Astoria Blvd (N/W)', 0.31, None, 'Not listed', 'Yes', 'New Dec 3; Relisted after Sep 12 delisting; maintenance $810/mo incl. taxes; cooling not listed; confirm W/D is in the unit', 'https://streeteasy.com/building/24_51-38-street-astoria/c2'),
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
