import json,time
def U(id,side,type,label,lat,lon,hd=0,s=1): return dict(id=id,side=side,type=type,label=label,lat=lat,lon=lon,heading=hd,strength=s)
CT=dict(name="Cape Trafalgar",lat=36.183,lon=-6.034); CA=dict(name="Cádiz",lat=36.529,lon=-6.292)
def combined(dlat=0,dlon=0,hd=0,mod={}):
    base=[("van","fleet","Van — Dumanoir",36.36,-6.21),("trin","ship","Santísima Trinidad",36.305,-6.225),("buc","ship","Bucentaure",36.29,-6.228),
          ("red","ship","Redoutable",36.278,-6.231),("cen","fleet","Centre",36.25,-6.235),("ana","ship","Santa Ana",36.207,-6.24),
          ("fou","ship","Fougueux",36.195,-6.242),("rear","fleet","Rear — Gravina",36.165,-6.245),("ach","ship","Achille",36.143,-6.25)]
    side={"van":"fr","trin":"es","buc":"fr","red":"fr","cen":"fr","ana":"es","fou":"fr","rear":"es","ach":"fr"}
    out=[]
    for id,t,l,la,lo in base:
        m=mod.get(id,{})
        if m is None: continue
        out.append(U(id,side[id],t,m.get("label",l),m.get("lat",la+dlat),m.get("lon",lo+dlon),m.get("hd",hd),m.get("s",1)))
    return out
traf=dict(found=True,kind="battle",name="Battle of Trafalgar",aliases=["Trafalgar","Trafalgar 1805","Battle of Cape Trafalgar"],
 subtitle="Nelson breaks the Franco-Spanish line off southern Spain",date="21 October 1805",
 sides=[dict(id="gb",name="Royal Navy",leader="Vice-Admiral Horatio Nelson",color="#c8463a"),
        dict(id="fr",name="French Navy",leader="Vice-Admiral Pierre-Charles Villeneuve",color="#4f86c6"),
        dict(id="es",name="Spanish Navy",leader="Admiral Federico Gravina",color="#d2a55a")],
 view=dict(lat=36.3,lon=-6.4,span_km=90),
 scenes=[
  dict(clock="06:00",place="Off Cape Trafalgar, Spain",caption="Dawn. Twenty-seven British ships of the line sight thirty-three French and Spanish ships strung out to the east, heading south for the Mediterranean.",
       view=dict(lat=36.28,lon=-6.4,span_km=55),
       units=combined(0.03,0.01,180)+[U("vic","gb","ship","Victory — Nelson",36.33,-6.60,80),U("wc","gb","fleet","Weather column",36.335,-6.625,80),
             U("rs","gb","ship","Royal Sovereign — Collingwood",36.24,-6.60,90),U("lc","gb","fleet","Lee column",36.243,-6.625,90)],
       cities=[CT,CA]),
  dict(clock="08:00",place="Off Cape Trafalgar",caption="Villeneuve orders his fleet to wear about and run back north for Cádiz. The turn is clumsy; his line sags into a ragged crescent.",
       view=dict(lat=36.27,lon=-6.37,span_km=45),
       units=combined(0,0.01,0)+[U("vic","gb","ship","Victory — Nelson",36.31,-6.52,95),U("wc","gb","fleet","Weather column",36.315,-6.545,95),
             U("rs","gb","ship","Royal Sovereign — Collingwood",36.22,-6.51,95),U("lc","gb","fleet","Lee column",36.224,-6.535,95)],
       arrows=[dict(side="fr",**{"from":[36.17,-6.24],"to":[36.33,-6.22]},label="Fleet wears north")],cities=[CT,CA]),
  dict(clock="11:45",place="Two British columns close in",caption="Nelson hoists his famous signal: England expects that every man will do his duty. Then two columns bear straight at the enemy line, as he planned.",
       view=dict(lat=36.25,lon=-6.28,span_km=30),
       units=combined(0,0,0)+[U("vic","gb","ship","Victory — Nelson",36.30,-6.30,95),U("wc","gb","fleet","Weather column",36.302,-6.325,95),
             U("rs","gb","ship","Royal Sovereign — Collingwood",36.205,-6.275,100),U("lc","gb","fleet","Lee column",36.21,-6.30,100)],
       arrows=[dict(side="gb",**{"from":[36.30,-6.295],"to":[36.287,-6.232]},label="Cut the centre"),dict(side="gb",**{"from":[36.205,-6.27],"to":[36.201,-6.243]},label="Cut the rear")],cities=[CT]),
  dict(clock="12:00",place="The rear of the allied line",caption="Fougueux fires the first shot. Collingwood's Royal Sovereign takes the fire alone, then breaks the line astern of Santa Ana and rakes her.",
       view=dict(lat=36.215,lon=-6.255,span_km=14),
       units=combined(0,0,0,{"ana":{"s":.75}})+[U("vic","gb","ship","Victory — Nelson",36.297,-6.27,100),U("wc","gb","fleet","Weather column",36.30,-6.295,100),
             U("rs","gb","ship","Royal Sovereign",36.2015,-6.2425,90,.8),U("lc","gb","fleet","Lee column",36.206,-6.265,100)],cities=[]),
  dict(clock="12:45",place="The allied centre",caption="Victory, under fire for forty minutes, passes astern of Villeneuve's flagship Bucentaure and fires a double-shotted broadside down her length.",
       view=dict(lat=36.287,lon=-6.235,span_km=7),
       units=combined(0,0,0,{"buc":{"s":.55},"ana":{"s":.6}})+[U("vic","gb","ship","Victory",36.2865,-6.2295,125,.85),U("wc","gb","fleet","Weather column",36.29,-6.25,100),
             U("rs","gb","ship","Royal Sovereign",36.2015,-6.2425,90,.7),U("lc","gb","fleet","Lee column",36.204,-6.25,100)],
       arrows=[dict(side="gb",**{"from":[36.2875,-6.2305],"to":[36.2895,-6.2275]},label="Raking broadside")]),
  dict(clock="13:15",place="Aboard HMS Victory",caption="Locked against Redoutable, Victory is swept by musket fire. A French marksman in the mizzen top hits Nelson in the shoulder. He is carried below.",
       view=dict(lat=36.283,lon=-6.226,span_km=4),
       units=combined(0,0,0,{"buc":{"s":.45},"red":{"lat":36.2827,"lon":-6.2218,"hd":110,"s":.7},"ana":{"s":.5}})+[U("vic","gb","ship","Victory — Nelson falls",36.2836,-6.2238,110,.7),
             U("wc","gb","fleet","Weather column",36.29,-6.24,100),U("rs","gb","ship","Royal Sovereign",36.2015,-6.2425,90,.6),U("lc","gb","fleet","Lee column",36.204,-6.25,100)]),
  dict(clock="14:30",place="The melee",caption="The battle has become a brawl of single ships. Redoutable is shattered, Bucentaure strikes her colours, and Villeneuve is taken prisoner.",
       view=dict(lat=36.25,lon=-6.24,span_km=20),
       units=combined(0,0,0,{"buc":{"label":"Bucentaure — struck","s":.3},"red":{"label":"Redoutable — struck","lat":36.2827,"lon":-6.2218,"hd":110,"s":.2},"trin":{"s":.4},"ana":{"label":"Santa Ana — struck","s":.3},"fou":{"s":.4},"cen":{"s":.55}})+
             [U("vic","gb","ship","Victory",36.2836,-6.2238,110,.6),U("wc","gb","fleet","Weather column",36.295,-6.235,90,.85),
              U("rs","gb","ship","Royal Sovereign",36.2015,-6.2425,90,.5),U("lc","gb","fleet","Lee column",36.19,-6.245,80,.8)],cities=[CT]),
  dict(clock="16:30",place="Below decks on Victory",caption="Nelson dies, told that fourteen or fifteen ships have been taken. Dumanoir's van, which barely fought, slips away south while Gravina leads survivors toward Cádiz.",
       view=dict(lat=36.27,lon=-6.25,span_km=30),
       units=combined(0,0,0,{"van":{"label":"Dumanoir's van escapes","lat":36.31,"lon":-6.31,"hd":230,"s":.7},"rear":{"label":"Gravina to Cádiz","lat":36.24,"lon":-6.16,"hd":30,"s":.5},
             "buc":{"label":"Bucentaure — taken","s":.25},"red":{"label":"Redoutable","lat":36.2827,"lon":-6.2218,"s":.15},"trin":{"label":"Santísima Trinidad — taken","s":.25},"ana":{"s":.25},"fou":{"s":.25},"cen":{"s":.35},"ach":{"label":"Achille ablaze","s":.2}})+
             [U("vic","gb","ship","Victory",36.2836,-6.2238,110,.55),U("wc","gb","fleet","Weather column",36.295,-6.235,90,.8),
              U("rs","gb","ship","Royal Sovereign",36.2015,-6.2425,90,.5),U("lc","gb","fleet","Lee column",36.19,-6.245,80,.75)],
       arrows=[dict(side="fr",**{"from":[36.35,-6.22],"to":[36.31,-6.31]},label="Van withdraws"),dict(side="es",**{"from":[36.17,-6.24],"to":[36.24,-6.16]},label="To Cádiz")],cities=[CT]),
  dict(clock="17:45",place="Off Cape Trafalgar",caption="Achille explodes and the guns fall silent. Twenty-two allied ships are captured or destroyed; not one British ship is lost. A great storm is coming.",
       view=dict(lat=36.31,lon=-6.27,span_km=50),
       units=[U("van","fr","fleet","Dumanoir's van",36.25,-6.45,220,.65),U("rear","es","fleet","Survivors — Gravina",36.42,-6.24,10,.45),
              U("prz","gb","fleet","Prizes under tow",36.25,-6.24,300,.5),U("vic","gb","ship","Victory",36.278,-6.235,300,.55),
              U("wc","gb","fleet","Weather column",36.29,-6.26,300,.8),U("rs","gb","ship","Royal Sovereign",36.21,-6.25,300,.5),U("lc","gb","fleet","Lee column",36.2,-6.27,300,.75)],
       cities=[CT,CA])],
 outcome="A decisive British victory: the Franco-Spanish fleet lost 22 ships captured or destroyed and some 14,000 men killed, wounded or taken, against 449 British dead, Nelson among them. It ended Napoleon's hopes of invading Britain and secured British command of the sea for a century.",
 sources=[dict(title="Battle of Trafalgar — Encyclopaedia Britannica",url="https://www.britannica.com/event/Battle-of-Trafalgar"),
          dict(title="The Battle of Trafalgar — Royal Museums Greenwich",url="https://www.rmg.co.uk/stories/topics/battle-trafalgar"),
          dict(title="Battle of Trafalgar — Wikipedia",url="https://en.wikipedia.org/wiki/Battle_of_Trafalgar")])

def T(side,full,part=[]): return dict(side=side,countries=full,partial=part)
RO=dict(name="Rome",lat=41.9,lon=12.5); CO=dict(name="Constantinople",lat=41.01,lon=28.98); CAR=dict(name="Carthage",lat=36.85,lon=10.32); AL=dict(name="Alexandria",lat=31.2,lon=29.92)
CTE=dict(name="Ctesiphon",lat=33.09,lon=44.58); RAV=dict(name="Ravenna",lat=44.42,lon=12.2)
peak=["IT","SM","VA","MT","FR","MC","ES","PT","AD","BE","LU","CH","AT","SI","HR","BA","RS","ME","XK","AL","MK","GR","BG","TR","CY","SY","LB","IL","PS","JO","EG","TN"]
rome=dict(found=True,kind="empire",name="Roman Empire",aliases=["Rome","Romans","Ancient Rome","The Romans","Roman Republic and Empire"],
 subtitle="From a hill town on the Tiber to the fall of Constantinople",date="753 BCE – 1453 CE",
 sides=[dict(id="rome",name="Rome",leader="",color="#c8463a"),dict(id="east",name="Eastern Roman Empire",leader="",color="#a275c9"),
        dict(id="carth",name="Carthage",leader="Hannibal",color="#4f86c6"),dict(id="pers",name="Parthian & Sasanian Persia",leader="",color="#d2a55a"),
        dict(id="germ",name="Germanic kingdoms",leader="",color="#6fae73"),dict(id="ott",name="Ottoman Empire",leader="Mehmed II",color="#d9824b")],
 view=dict(lat=42,lon=12.5,span_km=1200),
 scenes=[
  dict(clock="753 BCE",place="The Tiber valley",caption="By legend, Romulus founds Rome on the Palatine Hill. For two centuries it is a small kingdom among Latin, Etruscan and Sabine neighbours.",
       view=dict(lat=42,lon=12.6,span_km=1400),territory=[T("rome",[],["VA"])],cities=[RO]),
  dict(clock="264 BCE",place="Italy and Sicily",caption="The Republic now rules peninsular Italy. Its first war with Carthage, the great sea power of Africa, opens over Sicily.",
       view=dict(lat=39,lon=11,span_km=2600),territory=[T("rome",["SM","VA"],["IT"]),T("carth",["TN"],["DZ","LY","ES","MT"])],
       arrows=[dict(side="rome",**{"from":[40.8,14.3],"to":[37.6,14.0]},label="First Punic War")],units=[U("leg","rome","army","Legions",40.9,15.0)],cities=[RO,CAR]),
  dict(clock="218 BCE",place="Across the Alps",caption="Hannibal marches an army and war elephants from Spain over the Alps and smashes Roman armies at Trebia, Trasimene and Cannae.",
       view=dict(lat=41.5,lon=6,span_km=3000),territory=[T("rome",["IT","SM","VA"],[]),T("carth",["TN"],["DZ","LY","ES"])],
       arrows=[dict(side="carth",**{"from":[37.6,-0.98],"to":[45.1,7.3]},label="Over the Alps"),dict(side="carth",**{"from":[45.1,7.3],"to":[41.3,16.1]},label="To Cannae")],
       units=[U("han","carth","army","Hannibal",41.3,16.1),U("leg","rome","army","Legions",41.9,12.9)],cities=[RO,CAR,dict(name="New Carthage",lat=37.6,lon=-0.98)]),
  dict(clock="146 BCE",place="Carthage and Corinth",caption="Rome wins in the end. In one year it razes Carthage and sacks Corinth, becoming master of the western Mediterranean and Greece.",
       view=dict(lat=39,lon=12,span_km=3200),territory=[T("rome",["IT","SM","VA","TN","MT","GR","MK","AL"],["ES","PT"])],
       arrows=[dict(side="rome",**{"from":[38.1,13.4],"to":[36.85,10.32]},label="Third Punic War")],cities=[RO,CAR]),
  dict(clock="44 BCE",place="The Republic at its end",caption="Julius Caesar has conquered Gaul and made himself dictator for life. On the Ides of March senators stab him to death in Rome.",
       view=dict(lat=41,lon=14,span_km=4200),territory=[T("rome",["IT","SM","VA","FR","BE","LU","TN","MT","GR","MK","AL","CY"],["ES","PT","CH","NL","DE","TR","SY","LB","LY","HR","ME"]),T("pers",["IR","IQ"],["AM","TM"])],
       arrows=[dict(side="rome",**{"from":[43.8,4.4],"to":[49.5,2.5]},label="Caesar in Gaul")],cities=[RO,AL]),
  dict(clock="27 BCE",place="The Empire begins",caption="Caesar's heir Octavian, victor at Actium, takes the name Augustus. The Republic becomes an empire ruled by one man.",
       view=dict(lat=40,lon=16,span_km=4800),territory=[T("rome",["IT","SM","VA","FR","BE","LU","ES","PT","AD","TN","MT","GR","MK","AL","CY","EG","SI","HR","ME"],["CH","NL","DE","TR","SY","LB","IL","PS","LY","BA","RS","AT"]),T("pers",["IR","IQ"],["AM"])],
       cities=[RO,AL]),
  dict(clock="117",place="The empire at its greatest",caption="Under Trajan the empire reaches its widest extent, from Britain to the Persian Gulf, around sixty million people bound by roads, law and legions.",
       view=dict(lat=40,lon=18,span_km=5600),territory=[T("rome",peak,["GB","NL","DE","HU","RO","MD","UA","LY","DZ","MA","IQ","KW","AM","AZ","GE","SA"]),T("pers",["IR"],["AF","TM"])],
       arrows=[dict(side="rome",**{"from":[36.2,37.2],"to":[33.09,44.58]},label="Trajan takes Ctesiphon")],units=[U("traj","rome","army","Trajan",34.4,42.0)],cities=[RO,AL,CTE]),
  dict(clock="395",place="East and West",caption="After a century of crisis the empire is divided for good between the sons of Theodosius: a Latin West ruled from Milan and a Greek East from Constantinople.",
       view=dict(lat=40,lon=17,span_km=5400),territory=[T("rome",["IT","SM","VA","MT","FR","MC","ES","PT","AD","BE","LU","CH","AT","SI","HR","TN"],["GB","NL","DE","HU","BA","DZ","MA","LY"]),
                  T("east",["GR","MK","AL","BG","RS","ME","XK","TR","CY","SY","LB","IL","PS","JO","EG"],["LY","IQ","AM","RO"]),T("pers",["IR"],["IQ","AZ"])],
       cities=[RO,CO]),
  dict(clock="476",place="The fall of the West",caption="Goths, Vandals and Franks have carved up the western provinces. The general Odoacer deposes the last western emperor, the boy Romulus Augustulus.",
       view=dict(lat=41,lon=14,span_km=5200),territory=[T("germ",["IT","SM","VA","ES","PT","TN"],["FR","DZ","AT","CH","DE"]),T("east",["GR","MK","AL","BG","RS","ME","XK","TR","CY","SY","LB","IL","PS","JO","EG"],["LY","IQ","AM"]),T("pers",["IR"],["IQ"])],
       arrows=[dict(side="germ",**{"from":[47.5,11],"to":[44.42,12.2]},label="Odoacer"),dict(side="germ",**{"from":[37,-3],"to":[36.85,10.32]},label="Vandals")],cities=[RO,RAV,CO]),
  dict(clock="1453",place="Constantinople",caption="The eastern empire survives a thousand more years. On 29 May 1453 the Ottoman sultan Mehmed II breaches the walls of Constantinople and the last emperor dies fighting.",
       view=dict(lat=40.5,lon=26,span_km=2200),territory=[T("ott",["TR","BG","MK"],["GR","RS","AL","XK"]),T("east",[],["GR"])],
       arrows=[dict(side="ott",**{"from":[41.68,26.56],"to":[41.03,28.95]},label="Ottoman siege")],units=[U("meh","ott","army","Mehmed II",41.04,28.88)],cities=[CO])],
 outcome="Rome's law, Latin language, roads and Christian church shaped Europe and the Mediterranean long after its fall. The western empire ended in 476; its eastern half, the Byzantine Empire, lasted until 1453.",
 sources=[dict(title="Roman Empire — Encyclopaedia Britannica",url="https://www.britannica.com/place/Roman-Empire"),
          dict(title="Roman Empire — World History Encyclopedia",url="https://www.worldhistory.org/Roman_Empire/"),
          dict(title="Roman Empire — Wikipedia",url="https://en.wikipedia.org/wiki/Roman_Empire")])
now=int(time.time()*1000)
ops=[]
for d,slug in [(traf,"battle-of-trafalgar"),(rome,"roman-empire")]:
    ops.append(dict(op="set",path="entries/"+slug,data=dict(name=d["name"],kind=d["kind"],aliases=d["aliases"],json=json.dumps(d,ensure_ascii=False,separators=(',',':')),created=now)))


# ---- enrich ----
traf.update(context="Britain and Napoleonic France had been at war since 1803. Napoleon planned to invade England, but needed control of the Channel. His combined French and Spanish fleet, bottled up in Cádiz, was ordered into the Mediterranean, and Nelson's fleet was waiting offshore to destroy it.",
 terrain="Open Atlantic about 20 km west of Cape Trafalgar, with a heavy swell running toward the shore",
 weather="Very light westerly wind, so the fleets closed at walking pace; a great storm broke that night",
 key_facts=["Nelson attacked in two columns at right angles to the enemy line instead of fighting line against line.","The fleets closed so slowly in the light wind that the leading British ships took fire for up to 40 minutes without replying.","Not a single British ship was lost, but many prizes sank or were wrecked in the storm that followed.","Nelson's body was brought home preserved in a cask of brandy and given a state funeral in St Paul's Cathedral.","HMS Victory survives and is preserved in dry dock at Portsmouth."],
 legacy="Trafalgar ended any serious French threat of invading Britain and left the Royal Navy dominant at sea for the rest of the century. Nelson became a national hero, remembered by Nelson's Column in Trafalgar Square.")
S={s['id']:s for s in traf['sides']}
S['gb'].update(strength="27 ships of the line, about 18,000 men",aim="Destroy the combined fleet decisively rather than merely drive it off",losses="449 killed and about 1,240 wounded; no ships lost")
S['fr'].update(strength="18 ships of the line",aim="Break out of Cádiz and reach the Mediterranean",losses="About 3,370 killed and over 4,000 captured; 13 ships taken or destroyed")
S['es'].update(strength="15 ships of the line, including the four-decker Santísima Trinidad",aim="Support the French fleet and return to port",losses="About 1,020 killed, 1,380 wounded and 3,000 captured; 9 ships taken or destroyed")
TF=[["Villeneuve had 33 ships of the line; Nelson had 27.","The combined fleet carried about 30,000 men and 2,600 guns."],
    ["Wearing a fleet of 33 ships in a light wind took over an hour.","Gravina's Spanish squadron ended up as the rear of the line."],
    ["The signal was sent in Popham's telegraphic code, letter by letter.","Nelson's final signal was 'Engage the enemy more closely'."],
    ["Royal Sovereign had fresh copper on her hull and pulled well ahead of her column.","Collingwood reportedly said: 'What would Nelson give to be here!'"],
    ["Victory's 50 guns on the port side fired straight through Bucentaure's stern windows.","That one broadside is said to have killed or wounded around 400 men."],
    ["Nelson was hit at about 13:15 and died about three hours later.","Redoutable's crew tried to board Victory but were driven back by Temeraire."],
    ["Villeneuve surrendered his sword aboard HMS Mars' boat.","Santísima Trinidad, the largest warship afloat, was dismasted and taken."],
    ["Nelson's last words included 'Thank God I have done my duty'.","Dumanoir's four ships were captured two weeks later at Cape Ortegal."],
    ["Achille blew up at about 17:45 with heavy loss of life.","Collingwood took command and ordered the fleet to ride out the storm."]]
for sc,f in zip(traf['scenes'],TF): sc['facts']=f
rome.update(context="Rome grew from a small city-state in central Italy into a power that ruled the whole Mediterranean. Its story runs through kings, a republic and an empire. The empire later split in two: the West fell in 476, and the East lasted almost a thousand years longer.",
 key_facts=["At its height under Trajan in 117 CE the empire covered about 5 million square kilometres.","Romans built over 80,000 km of paved roads.","Latin is the root of Italian, French, Spanish, Portuguese and Romanian.","The Eastern Roman Empire called itself Roman until its last day in 1453."],
 legacy="Roman law, government, engineering and the Latin language shaped Europe and the wider world. Many modern legal systems, calendars and capital cities trace their roots to Rome.")
R={s['id']:s for s in rome['sides']}
R['rome'].update(strength="About 60 million people and 30 legions at its peak",aim="Expand and hold the Mediterranean world")
R['carth'].update(aim="Keep control of western Mediterranean trade")
R['east'].update(aim="Preserve the Roman state from Constantinople")
RF=[["Legend dates the founding to 21 April 753 BCE.","Rome was ruled by seven kings before the Republic began in 509 BCE."],
    ["The First Punic War lasted 23 years (264–241 BCE).","Rome built its first major war fleet, copying a wrecked Carthaginian ship."],
    ["Hannibal crossed the Alps with about 37 elephants.","At Cannae in 216 BCE perhaps 50,000 Romans died in a single day."],
    ["Carthage was besieged for three years before it fell.","The same year Rome destroyed Corinth in Greece."],
    ["Caesar's Gallic Wars lasted from 58 to 50 BCE.","He was stabbed 23 times on 15 March 44 BCE."],
    ["Octavian defeated Antony and Cleopatra at Actium in 31 BCE.","He ruled for 41 years as Augustus."],
    ["Trajan was the first emperor born outside Italy, in Hispania.","Trajan's Column in Rome records his Dacian wars."],
    ["Theodosius I was the last emperor to rule both halves.","Christianity had become the state religion in 380."],
    ["Rome itself had been sacked by the Visigoths in 410 and the Vandals in 455.","Romulus Augustulus was about 16 when deposed."],
    ["The siege of Constantinople lasted 53 days.","Mehmed's cannon fired stone balls weighing over 500 kg."]]
for sc,f in zip(rome['scenes'],RF): sc['facts']=f
out=[]
for d,sl in [(traf,"battle-of-trafalgar"),(rome,"roman-empire")]:
    out.append(dict(id=sl,name=d["name"],kind=d["kind"],aliases=d["aliases"],json=json.dumps(d,ensure_ascii=False,separators=(',',':'))))

