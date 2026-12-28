# Roping saddle maker directory. Checked 2026-12-28. Add a record only with a source.
# lo/hi = published new-saddle price (None = no published price). old=True: contact from a 2007 article.
S = {
 'cactus':('https://www.cactussaddlery.com/','Cactus Saddlery'),
 'martin':('https://www.martinsaddlery.com/collections/roping-saddles','Martin Saddlery'),
 'burns':('https://burnssaddlery.com/collections/team-roping-saddles','Burns Saddlery'),
 'dj':('https://doublejsaddlery.com/collections/new-in-stock-saddles','Double J Saddlery'),
 'js':('https://jeffsmithscustomsaddles.com/product-category/ropers/','Jeff Smith’s'),
 'cor':('https://www.corrientesaddleco.com/collections/roping-saddles','Corriente'),
 'bob':('https://www.bobscustomsaddles.com/roping-saddle-134','Bob’s Custom Saddles'),
 'tes':('https://teskeys.com/collections/saddles','Teskey’s'),
 'rp':('https://www.robbiephillipssaddlery.com/roping-saddles','Robbie Phillips'),
 'rs':('https://rockingssaddleshop.com/pages/handmade-saddles','Rocking S'),
 'sc':('https://stingsaddlery.com/custom-saddles-1','Sterling Campbell'),
 'fr':('https://freckerssaddlery.com/custom-tooling/','Frecker’s'),
 'srs':('https://paultaylorsaddlecompany.com/ropingsaddles.aspx','Paul Taylor Saddle Co.'),
 'ro':('https://ropro1.com/UpfrontSaddles.html','ROPRO'),
 'nrs':('https://nrsworld.com/collections/western-saddles','NRS'),
 'hsd':('https://horsesaddledeals.com/roping-saddles/','Horse Saddle Deals'),
 'tw':('https://nrsworld.com/products/trent-ward-1-4-breed-floral-with-full-border-arizona-team-roper','NRS'),
 'trj':('https://teamropingjournal.com/horse-care/saddles-what-the-pros-are-riding/','Team Roping Journal'),
 'trj07':('https://teamropingjournal.com/roping-tips/saddle-brand-information/','Team Roping Journal, 2007'),
 'cool':('https://www.coolhorse.com/products/ststr10015','Coolhorse'),
 'al':('https://aldunning.com/product-category/western-saddles-and-pads/saddles/','aldunning.com'),
 'bc':('https://certifiedusedsaddles.com/saddle-makers-guide.html','maker guide'),
 'wsa':('https://westernsaddles.ai/makers/western-saddle-makers-guide.html','WesternSaddles.ai'),
 'azh':('https://arizonahighways.com/article/arizona-highways-tack-shop','Arizona Highways'),
}
def m(n, src, place='', z='', phone='', web='', lo=None, hi=None, note='', old=False):
    return dict(n=n, s=src, place=place, z=z, phone=phone, web=web, lo=lo, hi=hi, note=note, old=old)

M = [
 m('Cactus Saddlery','cactus','Greenville, TX','75401','903-441-0700','https://www.cactussaddlery.com/',4115,4535,'Team Roper and Relentless models.'),
 m('Martin Saddlery','martin','Greenville, TX','75401','817-768-3553','https://www.martinsaddlery.com/',4875,8120,'Custom Team Roper. The models in this range showed sold out.'),
 m('Burns Saddlery','burns','','','','https://burnssaddlery.com/',5695,7220,'Listed team roping saddles.'),
 m('Double J Saddlery','dj','Yoakum, TX','77995','800-669-2535','https://doublejsaddlery.com/',3600,None,'STR297 Team Roper, starting price.'),
 m('Jeff Smith’s Custom Saddles','js','Wills Point, TX','75169','972-563-3300','https://jeffsmithscustomsaddles.com/',3000,None,'Custom ropers. Posted wait: 10 to 12 weeks.'),
 m('Corriente Saddle Co.','cor','','','915-525-9009','https://www.corrientesaddleco.com/',950,1200,'Team roping models, starting prices. The listing may be old.'),
 m('Bob’s Custom Saddles','bob','Scottsdale, AZ','85260','480-948-2481','https://www.bobscustomsaddles.com/',6229,7159,'Roping models. Silver is extra.'),
 m('Teskey’s Saddlery','tes','','','888-955-2955','https://teskeys.com/',1995,3350,'Own-label team roping saddles.'),
 m('Robbie Phillips Custom Saddlery','rp','','','903-422-3441','https://www.robbiephillipssaddlery.com/',3750,None,'Team ropers from this price; breakaway and calf from $3,450.'),
 m('Rocking S Saddle Shop','rs','','','','https://rockingssaddleshop.com/',7000,None,'Ranch and roping saddles, base price. Posted wait: about 12 months.'),
 m('Sterling Campbell Custom Saddles','sc','','','','https://stingsaddlery.com/',5000,8150,'Custom from $5,000; the Adi Lou Roper is $8,150.'),
 m('Frecker’s Saddlery','fr','','','','https://freckerssaddlery.com/',5800,None,'Custom, Wade specialty. Posted wait: 3 years.'),
 m('SRS','srs','','','','https://paultaylorsaddlecompany.com/ropingsaddles.aspx',1695,None,'SRS Team Roping Saddle as sold by Paul Taylor Saddle Co.'),
 m('ROPRO Upfront Saddles','ro','Hico, TX','76457','','https://ropro1.com/UpfrontSaddles.html',2795,None,'Custom roping models, starting price. The page may be old.'),
 m('NRS Competitors (NRS house line)','nrs','Wickenburg, AZ store','85390','928-684-7987','https://nrsworld.com/',2349,2449,'Adult team ropers.'),
 m('Circle Y','hsd','Yoakum, TX','77995','800-882-5375','https://www.circley.com/',3905,None,'Lipan Roping Saddle, one retailer’s list price.'),
 m('Trent Ward Saddlery','tw','Texas','','','',3625,None,'Arizona Team Roper at NRS. Showed sold out.'),
 m('Coats Saddlery','trj','San Angelo, TX','76903','325-651-5080','https://coatssaddlery.com/',4300,None,'Price as published in an undated pro-gear article.'),
 m('Al Dunning','al','Scottsdale, AZ','85262','480-471-4600','https://aldunning.com/',note='Call about roping saddles. Online store prices are for cutting, reining and cow horse models.'),
 m('Genuine Billy Cook','bc','2632 Koller Road, Sulphur, OK','73086','','',note='Makes roping saddles.'),
 m('Dakota Saddlery','hsd',note='Roping saddles sold through retailers.'),
 m('HR (Hud Roberts)','hsd',note='New ropers sold through retailers.'),
 m('Scott Thomas','hsd',note='New ropers sold through retailers.'),
 m('Slone Saddles','trj',phone='361-275-6768',web='https://slonesaddles.com/',note='Call for pricing.'),
 m('Premier Rope Saddles (J.R. Wenger Leather Works)','trj',phone='717-752-5902',web='https://wengerleatherworks.com/'),
 m('Troy West','wsa','Azle, TX','76020',note='Saddle maker with a calf and team roping background.'),
 m('Geno’s Custom Saddles','azh','401 E. Allen Street, Tombstone, AZ','85638','','https://deambrose.com/',note='Custom saddle maker. Ask about a roping build.'),
 m('Ben’s Saddlery','azh','174 N. Tegner Street, Wickenburg, AZ','85390','928-684-2683','https://benssaddlery.com/',note='Saddle shop. Ask about roping saddle stock.'),
 m('Ammerman Saddlery','trj07',phone='361-293-2691',web='http://www.carlammermansaddles.com/',old=True),
 m('Cowboy Classic Saddlery','trj07','Tolar, TX','76476','888-483-9921',old=True),
 m('Crates','trj07',phone='423-622-7503',web='http://www.cratesleather.com/',old=True),
 m('Dale Chavez Saddlery','trj07',phone='800-560-8225',web='http://www.dalechavezsaddles.com/',old=True),
 m('DHS Saddles','trj07',phone='888-844-8225',old=True),
 m('Master Saddles','trj07',phone='940-626-8408',old=True),
 m('Reinsman','trj07',phone='423-559-8799',web='http://www.reinsman.com/',old=True),
 m('Running P Saddlery','trj07',phone='866-383-0594',old=True),
 m('Simco / Longhorn','trj07',phone='800-251-6294',old=True),
]

from descriptions import D
assert set(D) == {x['n'] for x in M}, set(D) ^ {x['n'] for x in M}
for x in M:
    text, more, override = D[x['n']]
    x.update(override); x['d'] = text; x['more'] = more
