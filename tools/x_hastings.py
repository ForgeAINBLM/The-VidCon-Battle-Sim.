from lib import *
# Battle of Hastings, expanded: the whole of 1066 in 26 scenes. Checked against the Wikipedia article (dates, strengths, deployment, aftermath route).

FIELD=[("Battle Abbey (site)",50.9145,0.4875),("Caldbec Hill",50.919,0.484),("Telham Hill",50.900,0.497)]
SOUTH=[("London",51.507,-0.128),("Pevensey",50.82,0.336),("Hastings",50.855,0.575),("Battle",50.914,0.4875)]

U = {
 "hh":("eng","infantry","Harold and his housecarls",50.9146,0.4875,180,1,I("King Harold II","perhaps 2,000 professional housecarls and thegns","Fought around the royal standards until Harold was killed; died almost to a man.")),
 "gl":("eng","infantry","Gyrth and Leofwine's men",50.9144,0.4850,180,1,I("Earls Gyrth and Leofwine, Harold's brothers","about 1,500 thegns and fyrd","Both brothers were killed during the battle.")),
 "fw":("eng","infantry","Fyrd — western wing",50.9142,0.4825,180,1,I("Local thegns","about 2,000 part-time militia","Part of it chased the Bretons down the hill and was cut off.")),
 "fe":("eng","infantry","Fyrd — eastern wing",50.9142,0.4920,180,1,I("Local thegns","about 2,000 part-time militia","Held until Harold fell, then fled into the woods.")),
 "bre":("nor","cavalry","Bretons — Alan the Red",50.9095,0.4830,0,1,I("Alan the Red, cousin of William","Bretons, Angevins, Poitevins and men of Maine, perhaps 2,000","Broke and fled in the late morning; rallied and fought on.")),
 "nc":("nor","cavalry","William and the Norman knights",50.9095,0.4875,0,1,I("Duke William of Normandy, with his half-brothers Odo and Robert","the largest division, perhaps 4,000 with about 1,000 knights","Delivered the final assault that killed Harold.")),
 "fl":("nor","cavalry","French and Flemings",50.9095,0.4920,0,1,I("William fitzOsbern and Count Eustace of Boulogne","French, Picards, Flemings and men of Boulogne, perhaps 2,000","Pursued the English at dusk; Eustace was badly wounded at the Malfosse.")),
 "ar":("nor","artillery","Archers and crossbowmen",50.9113,0.4875,0,1,I("Norman commanders","perhaps 1,500 archers and crossbowmen","Shot uphill all day; in the late afternoon their high arrows helped break the shield wall.")),
}

sc=[]
sc.append(Sc("5 Jan 1066","Westminster","King Edward the Confessor dies childless. Within a day the English nobles crown Harold Godwinson, Earl of Wessex and the richest man in England, in Edward's new abbey at Westminster.",
  ["Edward had built Westminster Abbey; it was consecrated only a week before he died.","Harold was Edward's brother-in-law, not a member of the royal family.","Edward is said to have named Harold on his deathbed."],
  (51.6,-1.0,520),{"har":("eng","camp","King Harold II",51.4994,-0.1273,0,1,I("Harold Godwinson, aged about 44","the royal household and his earldom of Wessex","Reigned for just over nine months."))},
  cities=[("London",51.507,-0.128),("Winchester",51.06,-1.31),("York",53.96,-1.08)]))
sc.append(Sc("Jan–Mar 1066","Three claimants","Two foreign rulers say the crown is theirs. Duke William of Normandy claims Edward promised it to him, and that Harold swore an oath to support him. King Harald Hardrada of Norway claims it through an old deal between Danish and Norwegian kings.",
  ["Harold had sworn an oath to William in 1064, possibly under pressure; the Bayeux Tapestry shows it.","The Pope gave William a papal banner to carry.","Hardrada, 'hard ruler', was one of the most feared warriors in Europe."],
  (55.0,1.5,2300),{"har":(51.4994,-0.1273,0,1),"wil":("nor","army","Duke William",49.44,1.10,0,1,I("William, Duke of Normandy, aged about 38","a coalition of Normans, Bretons, Flemings and Frenchmen","Won the crown at Hastings.")),
   "hrd":("nwy","army","King Harald Hardrada",60.39,5.32,220,1,I("Harald Sigurdsson, King of Norway, aged about 50","about 300 ships and perhaps 10,000 men","Killed at Stamford Bridge."))},
  cities=[("London",51.507,-0.128),("Rouen",49.44,1.10),("Bergen",60.39,5.32)]))
sc.append(Sc("Apr–May 1066","An omen in the sky","Halley's Comet blazes across the sky for a week in late April; many take it as a sign of disaster. In May, Harold's exiled brother Tostig raids the south and east coasts, then flees to Scotland to wait for Hardrada.",
  ["The Bayeux Tapestry shows men pointing at the comet: 'These men marvel at the star'.","Tostig had been thrown out of his earldom of Northumbria in 1065.","Tostig went on to join forces with Hardrada."],
  (53.0,-0.5,800),{"wil":None,"hrd":None,"tos":("nwy","fleet","Tostig's raiders",52.8,1.4,0,1,I("Tostig Godwinson, Harold's brother","about 60 ships at first","Joined Hardrada and was killed with him at Stamford Bridge."))},
  arrows=[("nwy",(50.7,-1.3),(51.3,1.4),"Raids the south coast"),("nwy",(52.8,1.4),(55.9,-3.2),"To Scotland")],
  cities=[("London",51.507,-0.128),("Sandwich",51.27,1.34),("Isle of Wight",50.69,-1.30),("Edinburgh",55.95,-3.19)]))
sc.append(Sc("Summer 1066","Waiting for the wind","Harold gathers the largest army and fleet England has seen and watches the south coast. Across the Channel, William's fleet of hundreds of ships waits at Dives-sur-Mer, held in port for weeks by contrary winds.",
  ["William's ships carried horses as well as men, something new for a Channel crossing.","Harold based his fleet at the Isle of Wight.","The English fyrd could only be kept in the field for about two months."],
  (50.3,0.0,520),{"tos":None,"har":("eng","army","Harold's army and fleet",50.75,-1.1,180,1,I("King Harold","the fyrd of southern England and the royal fleet","Stood down on 8 September when supplies ran out.")),"wil":("nor","fleet","William's invasion fleet",49.29,-0.10,0,1,I("Duke William","perhaps 700 ships, 7,000–12,000 men and 2,000 horses","Crossed on 27–28 September."))},
  cities=[("Dives-sur-Mer",49.29,-0.10),("Isle of Wight",50.69,-1.30),("London",51.507,-0.128),("Pevensey",50.82,0.336)]))
sc.append(Sc("8 Sep","The fyrd goes home","With food running out and the harvest waiting, Harold dismisses the militia and the fleet. William moves his ships east to St-Valery-sur-Somme, at the narrowest part of the Channel, losing some in a storm.",
  ["Harold returned to London.","William had the drowned men buried secretly to protect morale.","He was now about a day's sail from Sussex."],
  (50.4,0.6,480),{"har":("eng","camp","Harold in London",51.507,-0.128,0,1),"wil":(50.18,1.63,0,1)},
  arrows=[("nor",(49.29,-0.10),(50.18,1.63),"To St-Valery")],cities=[("St-Valery-sur-Somme",50.18,1.63),("Dives-sur-Mer",49.29,-0.10),("London",51.507,-0.128),("Pevensey",50.82,0.336)]))
sc.append(Sc("20 Sep","Fulford","Hardrada and Tostig sail up the Humber with about 300 ships and land at Riccall. Outside York they crush the northern earls Edwin and Morcar at Fulford. York surrenders.",
  ["Fulford was fought on marshy ground beside the River Ouse.","Hardrada agreed to take hostages from York instead of sacking it.","News of the invasion reached Harold in London within days."],
  (53.9,-1.0,90),{"hrd":("nwy","army","Hardrada and Tostig",53.93,-1.07,0,1),"tos":None,"ed":("eng","army","Earls Edwin and Morcar",53.935,-1.075,180,.5,I("Earls Edwin of Mercia and Morcar of Northumbria","the northern levies, perhaps 5,000","Beaten at Fulford; missed both Stamford Bridge and Hastings."))},
  arrows=[("nwy",(53.83,-1.06),(53.925,-1.07),"From the ships at Riccall")],cities=[("York",53.96,-1.08),("Riccall",53.83,-1.06),("Fulford",53.93,-1.07),("Stamford Bridge",53.99,-0.91)]))
sc.append(Sc("25 Sep","Stamford Bridge","Harold marches north at astonishing speed and takes the Norwegians completely by surprise, many without their armour. In a long, bloody fight Hardrada is killed by an arrow in the throat and Tostig dies too. Of about 300 ships, only 24 are needed to take the survivors home.",
  ["Harold covered roughly 300 km from London in about four days.","Legend says a lone Norwegian axeman held the bridge until speared from below.","It is often called the end of the Viking Age in England."],
  (53.98,-0.97,16),{"ed":None,"har":("eng","army","Harold's army",53.982,-0.945,60,.85),"hrd":(53.996,-0.898,240,.2,"Hardrada falls")},
  arrows=[("eng",(51.5,-0.13),(53.98,-0.93),"Forced march north")],cities=[("York",53.96,-1.08),("Stamford Bridge",53.99,-0.91),("Riccall",53.83,-1.06)]))
sc.append(Sc("28 Sep","Pevensey","Three days later the wind turns. William's fleet crosses overnight and lands unopposed at Pevensey on the Sussex coast. He moves to Hastings, puts up a prefabricated wooden castle, and burns and plunders the countryside to provoke Harold.",
  ["William is said to have stumbled as he stepped ashore and turned it into a good omen: 'I have taken England with both hands'.","The Normans built their first castle inside the old Roman fort at Pevensey.","Some ships landed further east at Romney."],
  (50.7,0.6,180),{"hrd":None,"har":("eng","army","Harold's army at York",53.96,-1.08,180,.8),"wil":("nor","army","William's army",50.855,0.575,0,1)},
  arrows=[("nor",(50.18,1.63),(50.82,0.336),"Overnight crossing"),("nor",(50.82,0.336),(50.855,0.575),"To Hastings")],cities=SOUTH+[("St-Valery-sur-Somme",50.18,1.63),("Romney",50.98,0.94)]))
sc.append(Sc("Early Oct","South again","Harold races back to London, gathering fresh troops. Many of his best men are dead or wounded after Stamford Bridge, and Edwin and Morcar do not come. He spends about a week in London, then marches for the coast instead of waiting for more men.",
  ["His brother Gyrth reportedly offered to lead the army so Harold would not risk his life.","Harold's men marched about 40 km a day.","Speed had won at Stamford Bridge, and Harold hoped to surprise William too."],
  (52.4,-0.2,520),{"har":("eng","army","Harold's army",51.507,-0.128,180,.85)},
  arrows=[("eng",(53.96,-1.08),(51.53,-0.13),"Back to London"),("eng",(51.48,-0.10),(50.92,0.48),"To Sussex")],cities=[("York",53.96,-1.08),("London",51.507,-0.128),("Hastings",50.855,0.575)]))
sc.append(Sc("13 Oct","The hoary apple tree","Harold's army gathers in the evening at Caldbec Hill, at a landmark the chroniclers call 'the hoary apple tree', about 10 km from Hastings. Warned by his scouts, William keeps his army under arms all night.",
  ["The English hoped to pin William on the coast.","Norman sources claim the English spent the night drinking and singing; the Normans praying. This is probably propaganda.","Harold took up position on the ridge in front, now called Senlac Hill."],
  (50.895,0.52,14),{"har":("eng","army","Harold's army",50.919,0.484,180,.9),"wil":("nor","army","William's army",50.858,0.57,0,1)},cities=SOUTH+FIELD))
sc.append(Sc("14 Oct, 09:00","Senlac Hill","Harold's army forms a dense shield wall along the ridge, housecarls around the royal standards in the centre. Below, William draws up three divisions: Bretons on the left, Normans in the middle, French and Flemings on the right.",
  ["Most historians estimate about 7,000–8,000 men on each side.","Harold flew the Dragon of Wessex and his personal banner, the Fighting Man.","The ridge was about 700 m long."],
  (50.912,0.4875,2.6),{"har":None,"wil":None,**{k:v for k,v in U.items()}},cities=FIELD))
sc.append(Sc("09:30","Arrows up the hill","The battle opens with Norman archers and crossbowmen. Shooting uphill at a wall of shields, they do little harm, and the English have few archers of their own to shoot back, so the Normans soon run short of arrows.",
  ["Fighting began at about 9 a.m. and went on until dusk, unusually long for a medieval battle.","The English were short of archers.","Arrows that missed flew over the ridge and were lost."],
  (50.9125,0.4875,1.8),{"ar":(50.9122,0.4875,0,1)},arrows=[("nor",(50.9122,0.4875),(50.9142,0.4875),"Volleys uphill")]))
sc.append(Sc("10:00","The infantry attack","Norman foot soldiers climb the slope and crash into the shield wall. The English hurl spears, throwing axes and stones down on them. The wall holds.",
  ["Housecarls swung great two-handed Danish axes that could cut through a horse.","The slope was steeper in 1066; it was later levelled to build the abbey.","Wounded men were trampled where they fell."],
  (50.913,0.4875,1.8),{"inf":("nor","infantry","Norman infantry",50.9133,0.4875,0,1,I("Norman captains","perhaps 3,000 foot soldiers","Failed to break the shield wall in the morning attacks.")),"ar":(50.911,0.4875,0,.9)},
  arrows=[("nor",(50.9105,0.4875),(50.9138,0.4875),"Infantry assault")]))
sc.append(Sc("10:30","The knights charge","Next the mounted knights ride uphill. Their horses balk at the bristling wall of shields and axes. Knights hack and stab but cannot break through.",
  ["Norman knights fought with lances held overarm, swords and maces.","Bishop Odo, William's half-brother, carried a club, perhaps so as not to shed blood as a churchman.","William had three horses killed under him during the day."],
  (50.913,0.4875,2),{"inf":(50.912,0.4875,0,.75),"nc":(50.9136,0.4875,0,.9),"bre":(50.9136,0.4830,0,.9),"fl":(50.9136,0.4920,0,.9)},
  arrows=[("nor",(50.9100,0.4875),(50.9138,0.4875),"Knights"),("nor",(50.9100,0.4830),(50.9138,0.4830),"Bretons"),("nor",(50.9100,0.4920),(50.9138,0.4920),"French and Flemings")]))
sc.append(Sc("11:00","'William is dead!'","On the left the Bretons break and flee back down the hill. A rumour races through the Norman ranks that William has been killed. Part of the English right charges down after the fleeing Bretons.",
  ["Panic spread to the Norman centre.","Some historians think Gyrth and Leofwine may have led the charge downhill.","The Bayeux Tapestry shows this moment."],
  (50.912,0.485,2),{"bre":(50.9085,0.4825,200,.6),"fw":(50.9105,0.4830,200,.8,"Fyrd pursue"),"gl":(50.912,0.4845,200,.85),"nc":(50.912,0.4875,180,.8)},
  arrows=[("eng",(50.914,0.4830),(50.909,0.4828),"Downhill pursuit")]))
sc.append(Sc("11:15","William shows his face","William pushes back his helmet and rides along the line, shouting that he is alive. He leads his knights against the English who have left the ridge. Cut off on a small hillock, they are surrounded and killed. Gyrth and Leofwine die around this time.",
  ["The Tapestry shows Bishop Odo rallying the young men.","The hillock where the English made their stand can still be seen on the battlefield.","Losing his brothers left Harold with no senior commanders."],
  (50.911,0.4855,1.6),{"nc":(50.9105,0.4850,250,.85),"fw":(50.9102,0.4835,0,.25,"Cut off on the hillock"),"gl":(50.9115,0.4845,0,.3,"Gyrth and Leofwine killed"),"bre":(50.9098,0.4830,0,.65)},
  arrows=[("nor",(50.911,0.4870),(50.9104,0.4840),"William's counter-attack")]))
sc.append(Sc("Midday","The shield wall closes up","The surviving English close the gaps in their line along the crest. Both armies, exhausted, appear to pause and regroup. The ridge is still English, but their line is now shorter and thinner.",
  ["Medieval armies often paused to rest and drink during long battles.","Gaps were filled by less experienced fyrd men.","The Normans still could not get round the flanks, which were protected by woods and steep ground."],
  (50.9125,0.4875,2),{"fw":None,"gl":None,"hh":(50.9146,0.4870,180,.75),"fe":(50.9143,0.4905,180,.8),"bre":(50.910,0.4840,0,.65),"nc":(50.910,0.4875,0,.8),"fl":(50.910,0.4915,0,.85),"inf":(50.910,0.4880,0,.65),"ar":(50.9112,0.4875,0,.8)}))
sc.append(Sc("Early afternoon","The first feigned flight","Seeing how the English chased the Bretons, the Normans try it on purpose. A group of knights turns and 'flees'. English soldiers break ranks to follow, and the knights wheel round and cut them down.",
  ["The chronicler William of Poitiers says the trick was used twice.","Most historians accept it was a real tactic at Hastings.","Norman knights had used feigned retreats in earlier battles in France and Italy."],
  (50.912,0.4905,1.8),{"fl":(50.9095,0.4925,200,.85),"fe":(50.9115,0.4915,200,.65,"English follow")},
  arrows=[("nor",(50.9125,0.4915),(50.9093,0.4928),"Feigned flight"),("eng",(50.9143,0.4910),(50.9112,0.4915),"English give chase")]))
sc.append(Sc("Mid-afternoon","Wearing them down","The Normans attack again and again, and pretend to flee a second time. Each time a few more Englishmen are drawn out and killed. The shield wall shrinks until the housecarls stand almost alone around the standards.",
  ["The English could not replace their losses; the Normans had fresher reserves.","Many fyrd men had no armour but a shield and a spear.","By now the line was a fraction of its original length."],
  (50.9125,0.4875,1.8),{"fl":(50.9115,0.4910,330,.8),"fe":(50.9143,0.4895,180,.45),"hh":(50.9146,0.4875,180,.6),"nc":(50.9125,0.4870,0,.75),"bre":(50.9125,0.4845,30,.6),"inf":(50.9128,0.4880,0,.55)},
  arrows=[("nor",(50.911,0.4920),(50.9095,0.4935),"Second feigned flight")]))
sc.append(Sc("Late afternoon","Arrows from the sky","William orders his archers to shoot high, so their arrows drop behind the shields onto the men's heads and shoulders, while his infantry and knights attack together. The English can no longer cover themselves from both directions.",
  ["The archers had been resupplied with arrows from the camp.","Sunset was at about 4:54 p.m.","The English were too few to retreat safely in daylight."],
  (50.9135,0.4875,1.4),{"ar":(50.9118,0.4875,0,1,"Archers shoot high"),"nc":(50.9138,0.4870,0,.75),"inf":(50.9137,0.4885,0,.5)},
  arrows=[("nor",(50.9118,0.4875),(50.9148,0.4875),"High arrows"),("nor",(50.9125,0.4865),(50.9142,0.4870),"Final assault")]))
sc.append(Sc("Before dusk","The king falls","Near the standards, Harold is struck down. Later accounts say he was hit by an arrow in the eye; others say a group of knights hacked him to death. Either way, with the king dead the English army begins to collapse.",
  ["The 'arrow in the eye' story first appears about 20 years after the battle; the Bayeux Tapestry scene is unclear.","One account says four knights, perhaps including William, killed Harold.","The Dragon of Wessex standard was captured."],
  (50.9145,0.4875,1),{"hh":(50.9146,0.4875,180,.2,"Harold falls"),"nc":(50.9144,0.4870,0,.75),"ar":(50.9125,0.4875,0,.9)}))
sc.append(Sc("Dusk","The Malfosse","The fyrd flees north into the woods; the housecarls fight to the last around Harold's body. In the gathering dark, pursuing knights crash into a hidden ditch, the 'Malfosse' (evil ditch), where an English rearguard turns and badly wounds Eustace of Boulogne.",
  ["The exact site of the Malfosse is still debated.","Most of the English nobility of the south died at Hastings.","Perhaps 2,000 Normans and twice as many English were killed."],
  (50.9165,0.4890,2.4),{"hh":None,"fe":(50.9200,0.4950,30,.2,"English flee"),"nc":(50.9150,0.4875,0,.7),"fl":(50.9185,0.4945,30,.55,"Pursuit — Eustace wounded"),"bre":None,"inf":None,"ar":None},
  arrows=[("nor",(50.9150,0.4900),(50.9195,0.4950),"Pursuit into the Malfosse")]))
sc.append(Sc("15 Oct","The morning after","Harold's body is so badly mutilated it can only be identified by Edith the Fair, his long-time partner, from marks only she knew. William refuses to hand it to Harold's mother, even for its weight in gold. Later he founds Battle Abbey, with its high altar where Harold fell.",
  ["Edith is also known as Edith Swan-neck.","Harold's burial place is uncertain; Waltham Abbey claims his grave.","A stone in the abbey ruins marks the spot where the altar stood."],
  (50.9145,0.4875,1.2),{"fe":None,"fl":None,"nc":(50.9140,0.4870,0,.65,"William's camp")},cities=FIELD))
sc.append(Sc("Oct–Nov","Around Kent","William waits for the English to submit. When they don't, he marches through Kent, taking Romney, Dover and Canterbury. Dysentery breaks out in his army, and William himself falls ill.",
  ["Romney was punished for killing Normans who landed there by mistake.","Dover surrendered and its castle was strengthened.","In London, the Witan proclaimed the teenage Edgar Ætheling king."],
  (51.15,0.6,150),{"nc":("nor","army","William's army",51.127,1.31,0,.75)},
  arrows=[("nor",(50.855,0.575),(50.98,0.94),"Romney"),("nor",(50.98,0.94),(51.127,1.31),"Dover"),("nor",(51.127,1.31),(51.28,1.08),"Canterbury")],
  cities=[("Hastings",50.855,0.575),("Romney",50.98,0.94),("Dover",51.127,1.31),("Canterbury",51.28,1.08),("London",51.507,-0.128)]))
sc.append(Sc("Nov–Dec","Round London","William beats an English force at Southwark but cannot storm London Bridge. Instead he circles west, burning as he goes, crosses the Thames at Wallingford, where Archbishop Stigand submits, and then swings round north of London. At Berkhamsted, Edgar Ætheling and the English leaders surrender.",
  ["William's men burned Southwark.","Crossing upstream at Wallingford cut London off from help from the west and north.","Earls Edwin and Morcar also submitted."],
  (51.55,-0.6,140),{"nc":(51.76,-0.56,90,.75),"edg":("eng","camp","Edgar Ætheling and the English leaders",51.507,-0.128,0,.5,I("Edgar Ætheling, about 14; Archbishop Ealdred; Earls Edwin and Morcar","the London garrison","Submitted at Berkhamsted; Edgar later rebelled but was eventually pardoned."))},
  arrows=[("nor",(51.28,1.08),(51.503,-0.09),"Southwark"),("nor",(51.48,-0.20),(51.60,-1.125),"West to Wallingford"),("nor",(51.60,-1.125),(51.76,-0.56),"To Berkhamsted")],
  cities=[("London",51.507,-0.128),("Southwark",51.503,-0.09),("Wallingford",51.60,-1.125),("Berkhamsted",51.76,-0.56),("Canterbury",51.28,1.08)]))
sc.append(Sc("25 Dec 1066","Westminster Abbey","William is crowned King of England on Christmas Day, in the same abbey as Harold a year earlier. When the congregation shouts its approval, Norman guards outside think it is a riot and set fire to nearby houses.",
  ["He was crowned by Ealdred, Archbishop of York.","The Domesday Book of 1086 recorded who owned every piece of land in his new kingdom.","Within 20 years almost all English landowners had been replaced by Normans."],
  (51.6,-0.6,260),{"edg":None,"nc":("nor","camp","King William I",51.4994,-0.1273,0,1)},cities=[("London",51.507,-0.128),("Westminster Abbey",51.4994,-0.1273),("Battle",50.914,0.4875),("Berkhamsted",51.76,-0.56)]))

add(battle(
 name="Battle of Hastings", aliases=["Hastings","1066","Norman Conquest","Battle of Senlac Hill","Stamford Bridge"], subtitle="William of Normandy wins the English crown", date="14 October 1066",
 context="When King Edward the Confessor died childless in January 1066, the English nobles crowned Harold Godwinson. Duke William of Normandy claimed Edward had promised him the throne, and the Norwegian king Harald Hardrada also invaded. Harold crushed the Norwegians at Stamford Bridge, then raced south when William landed in Sussex.",
 terrain="A ridge (Senlac Hill) with marshy, sloping ground in front and woods behind", weather="Clear autumn day; battle from about 9 a.m. to dusk",
 sides=[S("eng","Anglo-Saxon English","King Harold II","#c8463a","Probably about 7,000–8,000 housecarls, thegns and fyrd militia","Hold the ridge and destroy the invaders","Perhaps 4,000 killed, including Harold and his brothers Gyrth and Leofwine"),
        S("nor","Normans and allies","Duke William of Normandy","#4f86c6","Probably about 7,000–8,000 knights, archers and infantry, including 1,000–3,000 cavalry","Kill or defeat Harold and take the crown","Perhaps 2,000 killed (estimates vary)"),
        S("nwy","Norwegians","King Harald Hardrada; Tostig Godwinson","#9aa3ad","About 300 ships and perhaps 10,000 men","Conquer England for Norway","Most of the army, including Hardrada and Tostig, at Stamford Bridge")],
 units={}, scenes=sc,
 key_facts=["England was invaded twice in one month, and Harold fought two major battles 19 days apart.","The battle lasted most of the day, very long for the era.","The Bayeux Tapestry, about 70 m long, tells the story in pictures.","Norman French transformed the English language: words like 'beef', 'castle' and 'justice' came with the Normans.","Harold was the last Anglo-Saxon king of England."],
 outcome="A decisive Norman victory. Harold and much of the English nobility were killed, and William was crowned King of England on Christmas Day 1066.",
 legacy="The Norman Conquest replaced the Anglo-Saxon ruling class, brought castles and feudalism, and reshaped English language, law and culture.",
 sources=[W("Battle_of_Hastings"),W("Battle_of_Stamford_Bridge"),W("Battle_of_Fulford"),W("Norman_Conquest"),BR("event/Battle-of-Hastings","Battle of Hastings")]))
