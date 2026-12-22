from lib import *

def F(side, label, lat, lon, hd=0, s=1): return (side, "fleet", label, lat, lon, hd, s)
def H(side, label, lat, lon, hd=0, s=1): return (side, "ship", label, lat, lon, hd, s)

# The combined line after wearing north: lat runs 36.14 (rear, south) to 36.37 (van, north), lon about -6.22..-6.25
CF = {"van": F("fr","Van — Dumanoir",36.36,-6.21,0), "neptuno": H("es","Neptuno",36.335,-6.215,0), "intr": H("fr","Intrépide",36.32,-6.218,0),
      "trin": H("es","Santísima Trinidad",36.305,-6.225,0), "buc": H("fr","Bucentaure — Villeneuve",36.29,-6.228,0), "red": H("fr","Redoutable",36.278,-6.231,0),
      "cen": F("fr","Centre",36.25,-6.235,0), "ana": H("es","Santa Ana — Álava",36.207,-6.24,0), "fou": H("fr","Fougueux",36.195,-6.242,0),
      "plu": H("fr","Pluton",36.18,-6.244,0), "alg": H("fr","Algésiras — Magon",36.168,-6.246,0), "rear": F("es","Rear — Gravina (Príncipe de Asturias)",36.152,-6.248,0), "ach": H("fr","Achille",36.14,-6.25,0)}
def combined(dlat=0, dlon=0, hd=0, skip=()):
    out = {}
    for k, v in CF.items():
        if k in skip: continue
        out[k] = (v[0], v[1], v[2], v[3] + dlat, v[4] + dlon, hd, 1)
    return out
def clear(*keys): return {k: None for k in keys}
ALLCF = tuple(CF.keys())
CT = ("Cape Trafalgar", 36.183, -6.034); CA = ("Cádiz", 36.529, -6.292)

sc = []
sc.append(Sc("1805","The English Channel","Napoleon has gathered the Grande Armée, about 150,000 men, at Boulogne to invade Britain. 'Let us be masters of the Channel for six hours,' he says, 'and we are masters of the world.' First his fleets must break the Royal Navy's blockades.",
  ["Thousands of flat-bottomed invasion barges were built along the French coast.","Britain organised volunteer militias and a chain of Martello towers.","The Royal Navy blockaded French ports from Brest to Toulon."],
  (46.0,-2.0,2600),{"ga":("fr","army","Grande Armée — Boulogne",50.72,1.6,300,1),"bre":("fr","fleet","French fleet blockaded at Brest",48.38,-4.5,270,1),"tou":("fr","fleet","Villeneuve's fleet — Toulon",43.1,5.9,180,1),"chf":("gb","fleet","Channel Fleet",48.6,-5.5,90,1)},
  cities=[("Boulogne",50.72,1.61),("London",51.51,-0.13),("Toulon",43.12,5.93),("Cádiz",36.53,-6.29),("Brest",48.39,-4.49)]))
sc.append(Sc("Mar–Aug 1805","The Atlantic","Napoleon's plan: Villeneuve slips out of Toulon, sails to the West Indies to draw the British away, then races back to unite the French fleets in the Channel. Nelson chases him across the Atlantic and back, always a few days behind.",
  ["Villeneuve escaped Toulon on 30 March 1805.","Nelson sailed about 11,000 km in the pursuit.","On 22 July Admiral Calder fought Villeneuve off Cape Finisterre and took two Spanish ships."],
  (30,-35,9000),{"ga":None,"bre":None,"chf":None,"tou":("fr","fleet","Villeneuve",14.6,-61.0,60,1),"nel":("gb","fleet","Nelson in pursuit",16.0,-58.0,250,1)},
  arrows=[("fr",(43.1,5.9),(14.6,-61.0),"Villeneuve to Martinique"),("fr",(16.0,-55.0),(43.4,-8.2),"Back to Ferrol"),("gb",(37.0,-9.5),(13.1,-59.6),"Nelson follows")],
  cities=[("Toulon",43.12,5.93),("Martinique",14.6,-61.0),("Barbados",13.1,-59.6),("Ferrol",43.48,-8.23),("Cádiz",36.53,-6.29)]))
sc.append(Sc("Aug 1805","Cádiz and Boulogne","Instead of heading for the Channel, Villeneuve takes refuge in Cádiz with the Spanish fleet. The British close in. Napoleon gives up the invasion and marches the Grande Armée east against Austria. The fleet is ordered into the Mediterranean.",
  ["Napoleon raged that Villeneuve was a coward.","The Grande Armée crushed the Austrians at Ulm in October.","Admiral Collingwood kept a close blockade of Cádiz."],
  (44.0,0.0,3200),{"nel":None,"tou":("fr","fleet","Combined fleet in Cádiz",36.53,-6.29,0,1),"col":("gb","fleet","Collingwood's blockade",36.4,-7.0,90,1),"ga":("fr","army","Grande Armée marches east",49.0,8.0,90,1)},
  arrows=[("fr",(50.72,1.6),(48.4,10.0),"To the Danube"),("fr",(43.4,-8.2),(36.6,-6.4),"Into Cádiz")],
  cities=[("Cádiz",36.53,-6.29),("Boulogne",50.72,1.61),("Ulm",48.4,9.99),("Ferrol",43.48,-8.23)]))
sc.append(Sc("28 Sept","Off Cádiz","Nelson arrives aboard HMS Victory to take command. At dinner with his captains he explains the 'Nelson Touch': instead of fighting line against line, his fleet will attack in two columns, cut the enemy line in two places and destroy it in a close-range brawl.",
  ["Some captains, Nelson wrote, were moved to tears by the plan.","He told them: 'No captain can do very wrong if he places his ship alongside that of an enemy.'","Nelson had lost his right arm and the sight of one eye in earlier battles."],
  (36.45,-6.6,110),{"ga":None,"col":None,"tou":("fr","fleet","Combined fleet in Cádiz",36.53,-6.29,0,1),"vic":("gb","ship","Victory — Nelson",36.4,-7.0,90,1),"brf":("gb","fleet","British fleet",36.35,-7.05,90,1)},
  cities=[CA,CT]))
sc.append(Sc("19–20 Oct","Leaving Cádiz","Learning he is about to be replaced, Villeneuve orders the combined fleet to sea. British frigates watching the harbour flash the news along a chain of signals to Nelson, who is 80 km offshore.",
  ["Villeneuve's replacement, Admiral Rosily, was already on his way from Madrid.","It took two days for all 33 ships to work out of the harbour.","The signal reached Nelson in about two hours."],
  (36.4,-6.6,110),{"tou":None,"cfo":("fr","fleet","Combined fleet sails",36.45,-6.45,220,1),"vic":(36.3,-7.1,120),"brf":(36.25,-7.15,120),"frg":("gb","ship","Frigate Euryalus — Blackwood",36.48,-6.5,180,1)},
  arrows=[("fr",(36.53,-6.31),(36.4,-6.5),"Out of Cádiz")],cities=[CA,CT]))
sc.append(Sc("21 Oct, 06:00","Off Cape Trafalgar","Dawn. Twenty-seven British ships of the line sight thirty-three French and Spanish ships strung out to the east, heading south for the Strait of Gibraltar. The wind is very light from the west.",
  ["The combined fleet had about 30,000 men and 2,600 guns.","The British had about 18,000 men and 2,100 guns.","Many French and Spanish crews were short of trained sailors."],
  (36.28,-6.4,55),dict(**clear("cfo","frg","brf"),**combined(0.03,0.01,180),**{"vic":("gb","ship","Victory — Nelson",36.33,-6.60,80,1),"wc":("gb","fleet","Weather column",36.335,-6.625,80,1),"rs":("gb","ship","Royal Sovereign — Collingwood",36.24,-6.60,90,1),"lc":("gb","fleet","Lee column",36.243,-6.625,90,1)}),
  cities=[CT,CA]))
sc.append(Sc("06:40","Victory's quarterdeck","Nelson signals his fleet to form two columns and bear down on the enemy. Collingwood leads the southern, or lee, column in Royal Sovereign. Nelson leads the northern, weather column himself in Victory.",
  ["The lee column had 15 ships, the weather column 12.","Leading a column put the admirals' own ships in the greatest danger.","Signal flags used Popham's new telegraphic code."],
  (36.28,-6.42,45),{"vic":(36.325,-6.56,90),"wc":(36.328,-6.585,90),"rs":(36.235,-6.56,95),"lc":(36.238,-6.585,95)},
  arrows=[("gb",(36.33,-6.6),(36.325,-6.55),"Weather column"),("gb",(36.24,-6.6),(36.235,-6.55),"Lee column")]))
sc.append(Sc("08:00","The combined fleet","Villeneuve orders his fleet to wear, turning all ships round to head back north towards Cádiz. In the light wind the manoeuvre takes over an hour, and the line bends into a ragged crescent with gaps and clusters.",
  ["Turning meant the Spanish ships under Gravina ended up at the rear.","Some ships were two or three deep in places.","Villeneuve wanted a port to run to if the battle went badly."],
  (36.27,-6.37,45),dict(**combined(0,0.01,0)),
  arrows=[("fr",(36.17,-6.24),(36.33,-6.22),"Fleet wears north")]))
sc.append(Sc("10:00","Light airs","The British close at less than walking pace. Bands play 'Heart of Oak' and 'Rule, Britannia'. Nelson writes a prayer in his diary. His captain friend Blackwood begs him to shift to a frigate; Nelson refuses.",
  ["Crews ate their last meal and prepared the guns.","Nelson wore his admiral's coat with its glittering stars, making him an easy target.","He also added a codicil to his will asking the nation to care for Emma Hamilton and his daughter Horatia."],
  (36.28,-6.38,40),{"vic":(36.31,-6.42,92),"wc":(36.313,-6.445,92),"rs":(36.222,-6.40,98),"lc":(36.226,-6.425,98),"frg":("gb","ship","Euryalus — Blackwood",36.32,-6.40,90,1)}))
sc.append(Sc("11:45","'England expects'","Nelson tells his signal officer: 'England confides that every man will do his duty', changed to 'expects' because it is quicker to signal. The famous message runs up Victory's masts, followed by 'Engage the enemy more closely'.",
  ["'Confides' had to be spelled out letter by letter; 'expects' had its own code flag.","Collingwood reportedly grumbled that everyone knew what to do.","'Engage the enemy more closely' stayed flying until it was shot away."],
  (36.25,-6.29,28),dict(**clear("frg"),**{"vic":(36.30,-6.30,95),"wc":(36.302,-6.325,95),"rs":(36.205,-6.275,100),"lc":(36.21,-6.30,100)}),
  arrows=[("gb",(36.30,-6.295),(36.287,-6.232),"Cut the centre"),("gb",(36.205,-6.27),(36.201,-6.243),"Cut the rear")]))
sc.append(Sc("12:00","The rear of the line","Fougueux fires the first shot of the battle at Royal Sovereign. Collingwood's ship, faster than the rest of its column, takes the fire alone for several minutes, then breaks the line astern of the Santa Ana and fires a double-shotted broadside into her stern.",
  ["Collingwood said: 'What would Nelson give to be here!'","Royal Sovereign's broadside is said to have killed or wounded 400 of Santa Ana's crew.","Santa Ana was a 112-gun three-decker."],
  (36.215,-6.255,12),{"rs":(36.2015,-6.2425,90,.85),"lc":(36.206,-6.265,100),"ana":(36.207,-6.24,0,.7),"vic":(36.297,-6.27,100),"wc":(36.30,-6.295,100)},
  arrows=[("gb",(36.205,-6.27),(36.201,-6.244),"Royal Sovereign breaks the line")]))
sc.append(Sc("12:15","The lee column","One by one, Collingwood's ships plunge into the allied rear. Belleisle is dismasted and battered from all sides, but keeps fighting with a Union Jack nailed to a stump. Mars and Tonnant tackle Pluton, Algésiras and Fougueux.",
  ["Belleisle lost all three masts but never surrendered.","Tonnant's captain Tyler was wounded fighting Algésiras, whose Admiral Magon was killed.","The rear became a mass of ships fighting at point-blank range."],
  (36.185,-6.25,10),{"lc":None,"bel":("gb","ship","Belleisle",36.196,-6.247,90,.5),"mars":("gb","ship","Mars",36.181,-6.249,90,.7),"ton":("gb","ship","Tonnant",36.168,-6.25,90,.8),"lc2":("gb","fleet","Rest of the lee column",36.19,-6.27,90,1),"fou":(36.195,-6.243,0,.6),"plu":(36.18,-6.244,0,.7),"alg":(36.168,-6.246,0,.6)},
  arrows=[("gb",(36.20,-6.275),(36.196,-6.25),"Belleisle"),("gb",(36.185,-6.275),(36.181,-6.25),"Mars")]))
sc.append(Sc("12:20","Victory under fire","Victory takes the fire of half a dozen ships for 40 minutes without replying. Her wheel is shot away and she is steered from below. Nelson's secretary, John Scott, is cut in two beside him. 'This is too warm work, Hardy, to last long,' Nelson says.",
  ["About 50 of Victory's crew were killed or wounded before she fired a shot.","Her mizzen topmast and studding sails were shot away.","Nelson and Captain Hardy kept pacing the quarterdeck together."],
  (36.29,-6.25,6),{"vic":(36.292,-6.245,110,.85),"wc":(36.296,-6.27,100)},
  arrows=[("fr",(36.305,-6.225),(36.293,-6.244),"Raking fire"),("fr",(36.29,-6.228),(36.292,-6.243),"Raking fire")]))
sc.append(Sc("12:45","Behind the Bucentaure","Victory passes astern of Villeneuve's flagship Bucentaure, so close their rigging almost touches, and fires a 68-pounder carronade loaded with a round shot and 500 musket balls through her stern windows, then a full broadside.",
  ["The broadside dismounted 20 of Bucentaure's guns.","Victory's crew could have touched Bucentaure's ensign as they passed.","Bucentaure never recovered from this blow."],
  (36.288,-6.232,4),{"vic":(36.2865,-6.2295,125,.8),"buc":(36.29,-6.228,0,.5)},
  arrows=[("gb",(36.2875,-6.2305),(36.2895,-6.2275),"Raking broadside")]))
sc.append(Sc("13:00","Four ships locked together","Victory crashes into Redoutable. Then Temeraire comes up on Redoutable's other side, and Fougueux drifts into Temeraire. Four great ships grind together in a single mass, their crews firing at each other at a few metres' range.",
  ["Captain Lucas of Redoutable had trained his crew in boarding and musketry.","Victory's gunners reduced their charges so shot would not pass through Redoutable and hit Temeraire.","Fire buckets were thrown into the gunports to stop the ships burning."],
  (36.282,-6.224,3),{"vic":(36.2836,-6.2238,110,.75),"red":(36.2827,-6.2218,110,.7),"tem":("gb","ship","Temeraire",36.2817,-6.2198,110,.85),"fouz":("fr","ship","Fougueux (drifting)",36.2808,-6.2178,110,.6)},
  arrows=[("gb",(36.287,-6.235),(36.2836,-6.2238),"Victory closes")]))
sc.append(Sc("13:15","Victory's quarterdeck","A French marksman in Redoutable's mizzen top shoots Nelson. The musket ball enters his left shoulder, passes through his lung and lodges in his spine. 'They have done for me at last, Hardy,' he says. He is carried below.",
  ["The marksman was about 15 metres away.","Nelson covered his face and stars with a handkerchief so his men would not see who had fallen.","Midshipman John Pollard is said to have shot the marksman."],
  (36.283,-6.222,2),{"vic":(36.2836,-6.2238,110,.7,"Victory — Nelson falls")}))
sc.append(Sc("13:30","Redoutable","Redoutable's crew try to board Victory across her deck, but Temeraire sweeps them with grapeshot. With over 500 of her 643 men dead or wounded, Redoutable surrenders.",
  ["Redoutable lost more men than any other ship in the battle.","She sank in the storm the next day.","Captain Lucas was later received by Napoleon and given the Legion of Honour."],
  (36.282,-6.222,2.5),{"red":(36.2827,-6.2218,110,.15,"Redoutable surrenders"),"fouz":(36.2808,-6.2178,110,.3,"Fougueux taken")}))
sc.append(Sc("14:00","Santísima Trinidad","The British ships following Victory, Neptune, Leviathan and Conqueror, pour fire into the gigantic Santísima Trinidad, the largest warship in the world. Her masts fall one by one, leaving her a rolling, helpless hulk.",
  ["Santísima Trinidad had four gun decks and about 136 guns.","She was nicknamed 'El Escorial de los mares'.","She sank under tow in the storm."],
  (36.30,-6.228,4),{"nep":("gb","ship","Neptune",36.307,-6.232,60,1),"lev":("gb","ship","Leviathan",36.302,-6.233,60,1),"conq":("gb","ship","Conqueror",36.296,-6.232,60,1),"trin":(36.305,-6.225,0,.35,"Santísima Trinidad — dismasted"),"wc":(36.30,-6.255,90,.9)},
  arrows=[("gb",(36.30,-6.255),(36.306,-6.228),"Weather column ships")]))
sc.append(Sc("14:15","Bucentaure","Shattered and dismasted, Bucentaure strikes her colours. Villeneuve is taken prisoner by a boat from Conqueror. Soon after, Santísima Trinidad and Santa Ana also surrender.",
  ["Villeneuve had tried to transfer to another ship, but all his boats were smashed.","Admiral Álava of Santa Ana was badly wounded.","Villeneuve was taken to England, then released, and died in mysterious circumstances in France in 1806."],
  (36.27,-6.235,10),{"buc":(36.29,-6.228,0,.2,"Bucentaure — struck"),"trin":(36.305,-6.225,0,.25,"Santísima Trinidad — struck"),"ana":(36.207,-6.24,0,.25,"Santa Ana — struck"),"rs":(36.2015,-6.2425,90,.5)}))
sc.append(Sc("15:00","The allied van","Dumanoir's ten ships of the van, which had sailed on away from the fighting, finally turn back. Their attack is half-hearted. Four ships flee south with Dumanoir; Intrépide fights on gallantly and is captured.",
  ["Dumanoir was later court-martialled and acquitted.","Intrépide's captain, Infernet, fought until his ship was a wreck.","Neptuno was also captured after a fierce fight."],
  (36.31,-6.26,20),{"van":(36.33,-6.265,200,.7,"Dumanoir turns back"),"intr":(36.315,-6.24,200,.3,"Intrépide — fights on"),"neptuno":(36.32,-6.235,200,.35,"Neptuno")},
  arrows=[("fr",(36.36,-6.21),(36.33,-6.26),"Van turns back"),("fr",(36.33,-6.265),(36.28,-6.33),"Dumanoir escapes")]))
sc.append(Sc("16:30","Victory's cockpit","Below decks, Nelson is told that fourteen or fifteen enemy ships have been taken. 'That is well, but I had bargained for twenty.' He says 'Kiss me, Hardy', and Hardy kisses his cheek. Nelson dies about 16:30. His last words: 'Thank God I have done my duty.'",
  ["Nelson was 47 years old.","The surgeon William Beatty recorded his last hours in detail.","He asked Hardy to 'take care of my dear Lady Hamilton'."],
  (36.28,-6.25,22),{"van":(36.27,-6.34,220,.6,"Dumanoir's squadron escapes"),"rear":(36.24,-6.16,30,.5,"Gravina to Cádiz"),"vic":(36.2836,-6.2238,110,.6,"Victory")},
  arrows=[("es",(36.17,-6.24),(36.24,-6.16),"Gravina withdraws")]))
sc.append(Sc("17:30","The end of the battle","The burning French Achille explodes in a huge fireball. Gravina, mortally wounded, leads eleven ships back into Cádiz. Eighteen allied ships have been captured and one destroyed. Not one British ship is lost.",
  ["Achille's explosion killed most of those still aboard; a woman, Jeannette, was rescued naked from the sea.","Gravina died of his wounds in March 1806.","About 4,400 allied sailors were killed and over 2,500 wounded."],
  (36.27,-6.25,30),dict(**clear("ach","red","fouz","buc","trin","ana","intr","neptuno","alg","plu","fou","nep","lev","conq","tem","bel","mars","ton","lc2","cen","van"),**{"prz":("gb","fleet","Prizes",36.25,-6.24,300,.5),"rear":(36.35,-6.24,10,.45,"Gravina's survivors"),"wc":(36.29,-6.26,300,.8),"rs":(36.21,-6.25,300,.5),"lc":("gb","fleet","Lee column",36.2,-6.27,300,.75)})))
sc.append(Sc("22–28 Oct","The great storm","A violent storm blows up. Collingwood, now in command, orders the fleet to anchor, but many ships have lost their anchors. Most of the prizes sink, are wrecked on the coast or are scuttled. Only four reach Gibraltar.",
  ["Thousands of prisoners and prize crews drowned.","A sortie from Cádiz recaptured two prizes, but lost three more ships in the storm.","Collingwood ordered damaged prizes burned or sunk to prevent recapture."],
  (36.4,-6.4,80),dict(**clear("prz","rear","wc","rs","lc","vic"),**{"storm":("gb","fleet","Fleet in the storm",36.3,-6.5,270,.6),"wrk":("fr","fleet","Prizes wrecked on the coast",36.4,-6.25,90,.2)}),
  cities=[CT,CA,("Gibraltar",36.14,-5.35)]))
sc.append(Sc("4 Nov","Cape Ortegal","Dumanoir's four escaped ships run into a British squadron under Sir Richard Strachan off northern Spain and are all captured. Of the 33 ships that sailed from Cádiz, only nine ever sail again.",
  ["This is sometimes counted as part of the Trafalgar campaign.","The captured ships were taken into the Royal Navy.","France and Spain never again challenged Britain to a fleet battle in the war."],
  (40.0,-7.0,800),{"storm":None,"wrk":None,"dum":("fr","fleet","Dumanoir's four ships",43.8,-8.0,30,.3),"str":("gb","fleet","Strachan's squadron",43.9,-8.2,90,1)},
  arrows=[("fr",(36.3,-6.6),(43.8,-8.0),"Dumanoir's flight north")],cities=[("Cape Ortegal",43.77,-7.87),("Cádiz",36.53,-6.29)]))
sc.append(Sc("9 Jan 1806","London","Nelson's body, preserved in a cask of brandy, is brought home aboard Victory. After lying in state at Greenwich, he is given a state funeral at St Paul's Cathedral, watched by huge crowds.",
  ["The funeral procession was so long that its head reached St Paul's before the end had left the Admiralty.","Sailors of Victory tore a flag into pieces as keepsakes.","Nelson's Column in Trafalgar Square was completed in 1843."],
  (50.5,-2.0,1300),{"dum":None,"str":None,"vic":("gb","ship","Victory brings Nelson home",50.8,-1.1,60,.7)},
  arrows=[("gb",(36.14,-5.35),(50.8,-1.1),"Victory to England")],cities=[("Gibraltar",36.14,-5.35),("Portsmouth",50.8,-1.09),("London",51.51,-0.13)]))
for s in sc[5:22]:
    if s['cities'] is None: s['cities'] = [CT]
sc[5]['cities'] = [CT, CA]

add(battle(
 name="Battle of Trafalgar", aliases=["Trafalgar","Trafalgar 1805","Battle of Cape Trafalgar","Nelson"], subtitle="Nelson breaks the Franco-Spanish line off southern Spain", date="21 October 1805",
 context="Britain and Napoleonic France had been at war since 1803. Napoleon planned to invade England, but first needed control of the Channel. After a chase across the Atlantic, his combined French and Spanish fleet ended up in Cádiz. Ordered into the Mediterranean, it sailed straight into Nelson's waiting fleet.",
 terrain="Open Atlantic about 20 km west of Cape Trafalgar, with a heavy swell running toward the shore", weather="Very light westerly wind, so the fleets closed at walking pace; a great storm broke that night",
 sides=[S("gb","Royal Navy","Vice-Admiral Horatio Nelson; Vice-Admiral Cuthbert Collingwood","#c8463a","27 ships of the line, about 18,000 men and 2,150 guns","Destroy the combined fleet decisively rather than merely drive it off","449 killed and about 1,240 wounded; no ships lost"),
        S("fr","French Navy","Vice-Admiral Pierre-Charles Villeneuve","#4f86c6","18 ships of the line","Break out of Cádiz and reach the Mediterranean","About 3,370 killed and over 4,000 captured; 13 ships taken or destroyed"),
        S("es","Spanish Navy","Admiral Federico Gravina","#d2a55a","15 ships of the line, including the four-decker Santísima Trinidad","Support the French fleet and return to port","About 1,020 killed, 1,380 wounded and 3,000 captured; 9 ships taken or destroyed")],
 units={}, scenes=sc,
 key_facts=["Nelson attacked in two columns at right angles to the enemy line instead of fighting line against line.","The fleets closed so slowly in the light wind that the leading British ships took fire for up to 40 minutes without replying.","Not a single British ship was lost, but most prizes sank or were wrecked in the storm that followed.","Nelson's body was brought home preserved in a cask of brandy.","HMS Victory survives and is preserved in dry dock at Portsmouth.","Trafalgar Day, 21 October, is still marked by the Royal Navy."],
 outcome="A decisive British victory: the Franco-Spanish fleet lost 22 ships captured or destroyed and some 14,000 men killed, wounded or taken, against 449 British dead, Nelson among them. It ended Napoleon's hopes of invading Britain.",
 legacy="Trafalgar secured British command of the sea for a century, allowing Britain to blockade Napoleon's Europe and build a global empire. Nelson became a national hero, remembered by Nelson's Column in Trafalgar Square.",
 sources=[BR("event/Battle-of-Trafalgar","Battle of Trafalgar"),dict(title="The Battle of Trafalgar — Royal Museums Greenwich",url="https://www.rmg.co.uk/stories/topics/battle-trafalgar"),W("Battle_of_Trafalgar"),W("Trafalgar_campaign")]))
