from lib import *
import terr_fix

def A(side, label, lat, lon, hd=0, s=1): return (side, "army", label, lat, lon, hd, s)
def N(side, label, lat, lon, hd=0, s=1): return (side, "fleet", label, lat, lon, hd, s)

terr_fix.R.update({
 "anatolia_beyliks": [[42.0,31.0],[41.5,42.0],[38.5,44.6],[36.8,36.5],[36.2,29.5],[37.5,27.0],[39.0,26.6],[40.2,29.0],[40.6,29.6],[41.2,30.0]],
 "ott_1302": [[40.8,29.3],[40.8,31.0],[39.6,31.2],[39.6,29.3]],
 "ott_1326": [[40.9,28.9],[41.2,31.0],[39.8,31.5],[39.6,28.5],[40.4,28.0]],
 "ott_1354": [[41.2,26.6],[41.3,31.5],[39.8,31.5],[39.0,28.0],[40.0,26.2]],
 "gallipoli": [[40.7,26.1],[40.7,27.0],[40.0,26.6],[40.0,26.1]],
 "thrace_east_ott": [[42.0,25.0],[42.3,27.9],[41.3,28.4],[40.6,26.5],[41.0,25.0]],
 "macedonia_ott": [[42.0,21.5],[42.0,25.0],[40.9,25.0],[40.5,22.5]],
 "thessalonica": [[40.8,22.7],[40.8,23.3],[40.4,23.3],[40.4,22.7]],
 "anatolia_ott_1396": [[42.0,26.5],[42.0,36.0],[40.5,38.0],[38.0,36.0],[37.0,30.0],[37.5,27.0],[39.0,26.3]],
 "ott_1402_anat": [[40.9,26.5],[41.2,30.0],[40.0,30.6],[39.3,27.5]],
 "podolia": [[49.6,26.0],[49.6,29.2],[48.0,29.6],[48.0,26.0]],
 "rhodes": [[36.5,27.6],[36.5,28.3],[35.9,28.3],[35.9,27.6]],
 "crete": [[35.7,23.4],[35.7,26.4],[34.9,26.4],[34.9,23.4]],
 "east_thrace": [[42.1,26.0],[42.1,28.1],[41.0,29.3],[40.4,26.4]],
 "sevres_rump": [[42.1,29.0],[42.1,41.0],[39.0,41.6],[37.5,39.0],[38.5,33.0],[40.5,30.0],[41.2,29.0]],
 "smyrna_zone": [[39.6,26.4],[39.6,28.6],[37.6,28.6],[37.6,26.6]],
 "armenia_sevres": [[41.6,40.5],[41.6,44.0],[39.0,44.6],[38.6,40.5]],
 "allied_south_anatolia": [[37.8,28.6],[38.6,33.0],[37.5,39.0],[36.6,36.5],[36.2,29.5]],
 "russia_euro": [[60.0,28.0],[64.0,45.0],[56.0,55.0],[50.0,48.0],[47.0,40.0],[50.5,35.0],[52.0,31.0],[56.0,28.0]],
})
B = "Battle of"
sc = []
def scene(*a, **k): sc.append(Sc(*a, **k))

scene("c. 1290","Anatolia","After the Mongols shattered the Seljuk Sultanate of Rum in 1243, Anatolia broke into a patchwork of small Turkish principalities, the beyliks. On the frontier with the weakening Byzantine Empire, warrior bands of ghazis raided Christian lands.",
 ["The Battle of Köse Dağ in 1243 made the Seljuks Mongol vassals.","There were about a dozen major beyliks, such as Karaman, Germiyan and Aydın.","The Byzantines had only recaptured Constantinople from the Crusaders in 1261."],
 (39.5,32.0,1800),{"mon":A("mon","Ilkhanate (Mongols)",38.5,44.0,270,.7)},
 terr=[("bey",[],["anatolia_beyliks"]),("byz",["GR"],["nw_anatolia_byz","thrace"])],cities=[("Konya",37.87,32.48),("Constantinople",41.01,28.98),("Söğüt",40.02,30.18)])
scene("1299","Söğüt","Osman, son of the chieftain Ertuğrul, leads one of the smallest beyliks, on the Byzantine border near Söğüt. Tradition dates the founding of his state to 1299, the year he stopped paying tribute to the Seljuks.",
 ["The dynasty and empire are named after him: Osmanlı in Turkish, Ottoman in English.","Legend says Osman dreamed of a tree growing from his body whose shade covered the world.","His followers included Turks, converts and even Christian Greeks."],
 (40.2,30.0,500),{"mon":None,"osm":A("ott","Osman I",40.02,30.18,300)},
 terr=[("bey",[],["anatolia_beyliks"]),("byz",["GR"],["nw_anatolia_byz","thrace"]),("ott",[],["sogut"])],cities=[("Söğüt",40.02,30.18),("Bursa",40.19,29.06),("Nicaea (İznik)",40.43,29.72)])
scene("1302",f"{B} Bapheus","Near Nicomedia, Osman defeats a Byzantine army for the first time. The victory brings him fame, and warriors flock to his banner from across Anatolia.",
 ["The Byzantine force was about 2,000 men, many of them Alan mercenaries.","After Bapheus, Byzantine villagers fled to the coast and to Constantinople.","Osman began a long blockade of Bursa."],
 (40.5,29.8,400),{"osm":A("ott","Osman I",40.75,29.9,300),"byzA":A("byz","Byzantine army",40.77,29.85,120,.4)},
 arrows=[("ott",(40.2,30.1),(40.75,29.9),"Raid on Nicomedia")],
 terr=[("bey",[],["anatolia_beyliks"]),("byz",["GR"],["nw_anatolia_byz","thrace"]),("ott",[],["ott_1302"])],cities=[("Nicomedia (İzmit)",40.77,29.92),("Bursa",40.19,29.06),("Söğüt",40.02,30.18)])
scene("1326–1337","Bursa, Nicaea, Nicomedia","Osman's son Orhan takes Bursa after a long siege and makes it his capital. He then captures Nicaea and Nicomedia, mints the first Ottoman coins, and builds mosques, schools and a standing army.",
 ["Orhan defeated Emperor Andronikos III at Pelekanos in 1329.","Bursa's royal tombs hold Osman and Orhan.","Orhan married a Byzantine princess, Theodora, daughter of Emperor John VI."],
 (40.4,29.6,450),{"byzA":None,"osm":A("ott","Orhan",40.19,29.06,0)},
 arrows=[("ott",(40.19,29.06),(40.43,29.72),"Nicaea 1331"),("ott",(40.43,29.72),(40.77,29.92),"Nicomedia 1337")],
 terr=[("bey",[],["anatolia_beyliks"]),("byz",["GR"],["thrace"]),("ott",[],["ott_1326"])],cities=[("Bursa",40.19,29.06),("Nicaea (İznik)",40.43,29.72),("Nicomedia (İzmit)",40.77,29.92)])
scene("1354","Gallipoli","Invited across the Dardanelles as allies in a Byzantine civil war, Ottoman troops stay. When an earthquake wrecks the walls of Gallipoli, Orhan's son Süleyman Pasha occupies it: the Ottomans now have a foothold in Europe.",
 ["Byzantine emperor John VI had hired Ottoman troops against his rivals.","Turkish settlers were brought in to hold Thrace.","Gallipoli gave the Ottomans control of the crossing to Europe."],
 (40.6,27.5,450),{"osm":A("ott","Süleyman Pasha",40.41,26.67,300)},
 arrows=[("ott",(40.35,27.0),(40.41,26.67),"Across the Dardanelles")],
 terr=[("bey",[],["anatolia_beyliks"]),("byz",["GR"],["thrace"]),("ott",[],["ott_1354","gallipoli"])],cities=[("Gallipoli",40.41,26.67),("Bursa",40.19,29.06),("Constantinople",41.01,28.98)])
scene("1361–1369","Edirne","Under Murad I the Ottomans take Adrianople (Edirne) and make it their capital in Europe. Murad creates the Janissaries, elite infantry recruited through the devşirme: Christian boys taken from Balkan families, converted and trained.",
 ["The devşirme 'child levy' continued for about 300 years.","Janissaries were forbidden to marry until the 1500s.","Murad took the title Sultan."],
 (41.3,27.0,700),{"osm":A("ott","Murad I",41.68,26.56,300),"jan":("ott","infantry","Janissaries",41.6,26.4,300,1)},
 arrows=[("ott",(40.41,26.67),(41.68,26.56),"Capture of Edirne")],
 terr=[("bey",[],["anatolia_beyliks"]),("byz",[],["constantinople_area","thessalonica"]),("ott",[],["ott_1354","thrace_east_ott"])],cities=[("Edirne",41.68,26.56),("Gallipoli",40.41,26.67),("Constantinople",41.01,28.98)])
scene("1371",f"{B} Maritsa","At night on the Maritsa river, an Ottoman force surprises and annihilates a much larger Serbian army. The Serbian king and despot are killed, and Macedonia's lords become Ottoman vassals.",
 ["Also called the Battle of Chernomen.","The Byzantine emperor became an Ottoman vassal soon after.","Bulgaria too was reduced to vassalage."],
 (41.8,25.0,700),{"jan":None,"osm":A("ott","Lala Şahin Pasha",41.87,26.15,270),"srb":A("srb","Serbian army",41.86,26.05,90,.2)},
 terr=[("bey",[],["anatolia_beyliks"]),("byz",[],["constantinople_area","thessalonica"]),("ott",[],["ott_1354","thrace_east_ott","macedonia_ott"])],cities=[("Edirne",41.68,26.56),("Chernomen",41.84,26.12)])
scene("15 June 1389",f"{B} Kosovo","On the Field of Blackbirds, Murad I meets a Serbian-led coalition under Prince Lazar. Murad is stabbed to death in his tent by the Serbian knight Miloš Obilić, but his son Bayezid wins the battle. Lazar is executed.",
 ["Kosovo became central to Serbian national memory.","Bayezid had his brother Yakub strangled on the battlefield to secure the throne.","Serbia became an Ottoman vassal."],
 (42.0,23.0,900),{"srb":A("srb","Prince Lazar",42.7,21.12,180,.3),"osm":A("ott","Murad I / Bayezid",42.66,21.1,0)},
 terr=[("bey",[],["anatolia_beyliks"]),("ott",["BG","MK"],["anatolia_ott_1389","thrace","serbia_south","albania_south","greece_ott_1389"]),("byz",[],["constantinople_area","morea"])],cities=[("Kosovo Polje",42.69,21.1),("Edirne",41.68,26.56)])
scene("1396",f"{B} Nicopolis","Bayezid, nicknamed Yıldırım, 'the Thunderbolt', absorbs most of the Anatolian beyliks. A great crusade of French, Hungarian and other knights comes to stop him. At Nicopolis on the Danube, the reckless French knights charge uphill and the crusade is destroyed.",
 ["King Sigismund of Hungary escaped by boat down the Danube.","Thousands of prisoners were executed after the battle.","Bayezid then besieged Constantinople for several years."],
 (42.0,28.0,1600),{"srb":None,"osm":A("ott","Bayezid I",43.7,24.9,0),"cru":A("hab","Crusaders — Sigismund",43.75,24.85,180,.2)},
 arrows=[("hab",(47.5,19.0),(43.75,24.85),"Crusade down the Danube")],
 terr=[("bey",[],[]),("ott",["BG","MK"],["anatolia_ott_1396","thrace","greece_north","serbia_south","albania_south"]),("byz",[],["constantinople_area","morea"])],cities=[("Nicopolis",43.7,24.9),("Edirne",41.68,26.56),("Constantinople",41.01,28.98)])
scene("1402",f"{B} Ankara","The Central Asian conqueror Timur invades Anatolia. At Ankara his army crushes Bayezid, whose Anatolian vassals desert to Timur. Bayezid is captured and dies in captivity. The Ottoman state nearly collapses.",
 ["Legend says Timur carried Bayezid around in an iron cage.","Timur restored the beyliks Bayezid had conquered.","A ten-year civil war, the Interregnum, followed between Bayezid's sons."],
 (39.8,33.0,1300),{"cru":None,"osm":A("ott","Bayezid I (captured)",39.95,32.85,90,.2),"tim":A("tim","Timur",39.97,32.95,270)},
 arrows=[("tim",(39.5,40.0),(39.97,32.95),"Timur's invasion")],
 terr=[("tim",["IR","AZ","AM"],["anatolia_east"]),("bey",[],["anatolia_beyliks"]),("ott",["BG","MK"],["thrace","greece_north","ott_1402_anat"]),("byz",[],["constantinople_area","morea"])],cities=[("Ankara",39.93,32.86),("Bursa",40.19,29.06),("Edirne",41.68,26.56)])
scene("1413–1444","Recovery and Varna","Mehmed I wins the civil war and reunites the state. His son Murad II rebuilds Ottoman power. In 1444 at Varna, a new crusade led by the young King Władysław of Poland and Hungary is destroyed; Władysław is killed charging the Janissaries.",
 ["Murad II had abdicated in favour of his 12-year-old son Mehmed, but returned to command at Varna.","The crusaders had broken a recently sworn peace treaty.","Varna was the last major crusade against the Ottomans in the Balkans."],
 (42.5,26.0,1300),{"tim":None,"osm":A("ott","Murad II",43.2,27.9,0),"cru":A("hab","Władysław — crusaders",43.22,27.85,180,.2)},
 terr=[("ott",["BG","MK"],["anatolia_ott_1396","thrace","greece_north","serbia_south","albania_south"]),("bey",[],["anatolia_east_seljuk"]),("byz",[],["constantinople_area","morea"])],cities=[("Varna",43.21,27.91),("Edirne",41.68,26.56),("Constantinople",41.01,28.98)])
scene("29 May 1453","Constantinople","Mehmed II, aged 21, besieges Constantinople with some 80,000 men and giant cannons. After 53 days his Janissaries storm the walls. The last emperor, Constantine XI, dies fighting. The thousand-year Byzantine Empire is gone.",
 ["Mehmed had warships dragged overland into the Golden Horn.","Hagia Sophia became a mosque.","Mehmed took the title Kayser-i Rum, Caesar of Rome."],
 (41.0,28.5,800),{"cru":None,"osm":A("ott","Mehmed II",41.02,28.92,90),"flt":N("ott","Ottoman fleet",41.04,28.97,250)},
 terr=[("ott",["TR","BG","MK","XK"],["greece_north","serbia_south","albania_south"])],cities=[("Constantinople",41.01,28.98),("Edirne",41.68,26.56)])
scene("1459–1481","Mehmed the Conqueror","Mehmed takes Serbia, the Morea, the Greek empire of Trebizond, Bosnia and the Genoese colonies of Crimea, whose khans become vassals. In 1480 Ottoman troops even land at Otranto in Italy. He rebuilds Constantinople as Istanbul, his imperial capital.",
 ["Mehmed built the Topkapı Palace.","He was a patron of Italian artists; Gentile Bellini painted his portrait.","Otranto was abandoned after Mehmed's death in 1481."],
 (41.0,28.0,2800),{"flt":None,"osm":A("ott","Mehmed II",41.01,28.98,0)},
 arrows=[("ott",(41.0,29.0),(41.0,39.7),"Trebizond 1461"),("ott",(41.0,28.0),(43.85,18.4),"Bosnia 1463"),("ott",(40.0,22.0),(40.15,18.49),"Otranto 1480")],
 terr=[("ott",["TR","BG","MK","XK","RS","BA","AL","GR","RO"],["crimea_coast"])],cities=[("Istanbul",41.01,28.98),("Trebizond",41.0,39.72),("Otranto",40.15,18.49)])
scene("23 Aug 1514",f"{B} Chaldiran","Selim I, 'the Grim', marches east against Shah Ismail of the new Safavid dynasty in Persia, whose Shia preachers are stirring up Anatolia. At Chaldiran, Ottoman cannon and muskets crush the Safavid cavalry.",
 ["Shah Ismail was wounded and fled.","Selim had thousands of suspected Safavid sympathisers in Anatolia killed.","The battle fixed a Sunni Ottoman–Shia Persian rivalry that lasted centuries."],
 (38.5,40.0,2000),{"osm":A("ott","Selim I",39.08,44.0,90),"saf":A("saf","Shah Ismail",39.08,44.15,270,.3)},
 arrows=[("ott",(41.0,29.0),(39.08,44.0),"Selim's march east")],
 terr=[("ott",["TR","BG","MK","XK","RS","BA","AL","GR","RO"],["crimea_coast"]),("saf",["IR","AZ","AM"],["iraq_south"]),("mam",["EG","SY","LB","IL","PS","JO"],["hejaz"])],cities=[("Chaldiran",39.08,44.0),("Tabriz",38.08,46.29),("Istanbul",41.01,28.98)])
scene("1516–1517","Marj Dabiq and Ridaniya","Selim turns on the Mamluk Sultanate. At Marj Dabiq near Aleppo and Ridaniya outside Cairo, Ottoman artillery destroys the Mamluk cavalry. Syria, Egypt and the holy cities of Mecca and Medina pass to the Ottomans.",
 ["The last Abbasid caliph was taken to Istanbul.","Ottoman sultans later used the title Caliph.","The empire's size roughly doubled in Selim's eight-year reign."],
 (32.0,35.0,2600),{"saf":None,"osm":A("ott","Selim I",30.05,31.25,180),"mam":A("mam","Mamluks",30.1,31.4,0,.3)},
 arrows=[("ott",(37.0,37.0),(36.4,37.0),"Marj Dabiq"),("ott",(36.2,37.15),(30.05,31.25),"Ridaniya and Cairo")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","SY","LB","IL","PS","EG","CY","JO","BA","RO"],["hejaz","crimea_coast"]),("saf",["IR","AZ","AM"],["iraq_south"])],cities=[("Aleppo",36.2,37.15),("Cairo",30.05,31.25),("Mecca",21.42,39.83),("Istanbul",41.01,28.98)])
scene("1521–1522","Belgrade and Rhodes","The young Suleiman begins his 46-year reign by taking Belgrade, the key to Hungary, and then besieging Rhodes. After six months the Knights of St John surrender and are allowed to sail away.",
 ["Rhodes was defended by about 7,000 men against perhaps 100,000.","The Knights later settled on Malta.","Suleiman was known in Europe as 'the Magnificent'."],
 (40.5,24.5,2000),{"mam":None,"osm":A("ott","Suleiman",44.8,20.46,320),"flt":N("ott","Fleet at Rhodes",36.4,28.2,90)},
 arrows=[("ott",(41.0,28.9),(36.43,28.22),"Siege of Rhodes")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","SY","LB","IL","PS","EG","CY","JO","BA","RO"],["hejaz","crimea_coast","rhodes"]),("saf",["IR","AZ","AM"],["iraq_south"])],cities=[("Belgrade",44.8,20.46),("Rhodes",36.43,28.22),("Istanbul",41.01,28.98)])
scene("29 Aug 1526",f"{B} Mohács","Suleiman's army destroys the Hungarian army at Mohács in under two hours. King Louis II drowns in a stream while fleeing. The medieval Kingdom of Hungary collapses, divided between the Ottomans and the Habsburgs.",
 ["Hungary lost its king, most of its bishops and much of its nobility in one afternoon.","The Habsburg Ferdinand claimed the Hungarian crown.","Central Hungary was later ruled directly from Buda for 145 years."],
 (46.5,19.0,700),{"flt":None,"osm":A("ott","Suleiman",45.95,18.68,0),"hun":A("hab","Louis II",45.98,18.66,180,.15)},
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","SY","LB","IL","PS","EG","CY","JO","BA","RO"],["hejaz","crimea_coast","rhodes","ottoman_hungary"]),("hab",["AT","CZ","SI"],["royal_hungary","croatia_hab"])],cities=[("Mohács",45.99,18.68),("Buda",47.5,19.04),("Vienna",48.21,16.37)])
scene("1529","Siege of Vienna","Suleiman marches on Vienna, the Habsburg capital. Heavy rains force him to leave his big guns behind, and the city holds out. With winter coming, he withdraws. Vienna marks the high-water mark of the Ottoman advance into Europe for now.",
 ["The defenders numbered about 21,000; the Ottomans perhaps 100,000 or more.","Ottoman miners tried to blow up the walls.","Suleiman tried again in 1532 but never reached Vienna."],
 (47.5,18.0,700),{"hun":None,"osm":A("ott","Suleiman",48.18,16.42,320,.8),"hab":A("hab","Vienna's defenders",48.21,16.37,140)},
 arrows=[("ott",(47.5,19.04),(48.2,16.4),"March on Vienna")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","SY","LB","IL","PS","EG","CY","JO","BA","RO"],["hejaz","crimea_coast","rhodes","ottoman_hungary"]),("hab",["AT","CZ","SI"],["royal_hungary","croatia_hab"])],cities=[("Vienna",48.21,16.37),("Buda",47.5,19.04)])
scene("1534–1538","Baghdad and Preveza","Suleiman takes Baghdad and Iraq from the Safavids. At sea, the admiral Hayreddin Barbarossa, a former corsair, defeats a Holy League fleet at Preveza, making the Ottomans masters of the Mediterranean.",
 ["Barbarossa's red beard gave him his European nickname.","Algiers, Tunis and Tripoli became bases of Ottoman sea power.","Ottoman fleets reached as far as the Indian Ocean."],
 (36.0,30.0,4200),{"hab":None,"osm":A("ott","Suleiman",33.31,44.37,90),"bar":N("ott","Barbarossa",39.0,20.7,270),"hlf":N("hab","Holy League — Doria",38.9,20.4,90,.5)},
 arrows=[("ott",(37.9,40.2),(33.31,44.37),"Baghdad 1534")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","SY","LB","IL","PS","EG","CY","JO","BA","RO","IQ","DZ","TN"],["hejaz","crimea_coast","rhodes","ottoman_hungary"]),("saf",["IR","AZ"],[]),("hab",["AT","CZ","SI"],["royal_hungary","croatia_hab"])],cities=[("Baghdad",33.31,44.37),("Preveza",38.96,20.75),("Algiers",36.75,3.06),("Istanbul",41.01,28.98)])
scene("c. 1550","The golden age","Under Suleiman 'the Lawgiver', the empire is at its height: some 15–30 million people from Algeria to Iraq. The architect Mimar Sinan builds the Süleymaniye Mosque, Suleiman's wife Hürrem Sultan wields great influence, and Ottoman law, poetry and art flourish.",
 ["Sinan designed over 300 buildings.","Suleiman wrote poetry under the pen name Muhibbi.","Hürrem, known in Europe as Roxelana, was a former slave from Ruthenia who became Suleiman's legal wife."],
 (38.0,28.0,4600),{"bar":None,"hlf":None,"osm":A("ott","Suleiman",41.016,28.964,0)},
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","JO","RO","MD"],["ottoman_hungary","hejaz","slavonia","yemen_coast","crimea_coast","rhodes"]),("hab",["AT","CZ","SI"],["royal_hungary","croatia_hab"]),("saf",["IR","AZ"],[])],cities=[("Istanbul",41.01,28.98),("Cairo",30.05,31.25),("Baghdad",33.31,44.37),("Algiers",36.75,3.06),("Mecca",21.42,39.83)])
scene("1565–1566","Malta and Szigetvár","A huge expedition fails to take Malta from the Knights of St John. The next year Suleiman, now 71, dies in his tent during the siege of Szigetvár in Hungary. His death is kept secret until the fortress falls.",
 ["The Great Siege of Malta lasted almost four months.","Szigetvár's defender Nikola Zrinski died in a final sortie.","Suleiman's body was carried back to Istanbul and buried beside the Süleymaniye."],
 (42.0,17.0,2400),{"osm":A("ott","Suleiman dies",46.05,17.8,0,.5),"mal":N("ott","Malta expedition",35.9,14.5,270,.4)},
 arrows=[("ott",(41.0,28.0),(35.9,14.5),"Malta 1565")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","JO","RO","MD"],["ottoman_hungary","hejaz","slavonia","yemen_coast","crimea_coast","rhodes"]),("hab",["AT","CZ","SI"],["royal_hungary","croatia_hab"])],cities=[("Malta",35.9,14.5),("Szigetvár",46.05,17.8),("Istanbul",41.01,28.98)])
scene("1571","Cyprus and Lepanto","Selim II conquers Cyprus from Venice. In revenge a Holy League fleet destroys the Ottoman fleet at Lepanto. Yet within a year the Ottomans build a new fleet of 150 galleys, and Venice gives up Cyprus in 1573.",
 ["The grand vizier Sokollu Mehmed Pasha told the Venetians: 'You shaved our beard; it will grow back. We cut off your arm.'","Famagusta fell after a year-long siege.","Lepanto was the last great battle of oared galleys."],
 (37.0,27.0,2200),{"mal":None,"osm":None,"lep":N("hab","Holy League",38.3,21.1,90),"ofl":N("ott","Ottoman fleet",38.3,21.2,270,.3),"cyp":A("ott","Conquest of Cyprus",35.12,33.94,0)},
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","JO","RO","MD"],["ottoman_hungary","hejaz","slavonia","yemen_coast","crimea_coast","rhodes"])],cities=[("Famagusta",35.12,33.94),("Lepanto",38.39,21.83),("Venice",45.44,12.33)])
scene("1600s","The Sultanate of Women and the Köprülüs","For decades, powerful mothers and wives of sultans, such as Kösem Sultan, run the state from the harem. Then a family of grand viziers, the Köprülüs, restores order. In 1669 they finally take Crete after a 21-year siege of Candia.",
 ["Kösem Sultan was the mother of two sultans and was murdered in 1651.","The siege of Candia was one of the longest in history.","The empire reached its greatest extent around 1680."],
 (40.0,26.0,3500),{"lep":None,"ofl":None,"cyp":None,"kop":A("ott","Köprülü armies",35.34,25.14,0)},
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","RO","MD","JO"],["ottoman_hungary_1683","hejaz","slavonia","crimea_coast","crete","podolia"]),("hab",["AT","CZ","SI"],["royal_hungary_1683","croatia_hab"])],cities=[("Candia",35.34,25.14),("Istanbul",41.01,28.98)])
scene("12 Sept 1683","Vienna","Grand Vizier Kara Mustafa besieges Vienna with about 150,000 men. Just as the walls are about to give way, a relief army under King Jan III Sobieski of Poland charges down from the Kahlenberg hill. The Ottoman army is routed.",
 ["Sobieski's winged hussars led perhaps the largest cavalry charge in history.","Kara Mustafa was executed by silk cord in Belgrade.","Legend links the croissant and Viennese coffee houses to the siege."],
 (48.0,17.0,700),{"kop":None,"ott":A("ott","Kara Mustafa",48.18,16.30,90,.5),"sob":A("hab","Relief army — Sobieski",48.27,16.33,140)},
 arrows=[("hab",(48.27,16.33),(48.2,16.36),"Charge from the Kahlenberg")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","RO","MD","JO"],["ottoman_hungary_1683","hejaz","slavonia","crimea_coast","crete","podolia"]),("hab",["AT","CZ","SI"],["royal_hungary_1683","croatia_hab"])],cities=[("Vienna",48.21,16.37),("Kahlenberg",48.27,16.33)])
scene("1699","Treaty of Karlowitz","Sixteen years of war against the Holy League of Austria, Poland, Venice and Russia end in defeat. At Karlowitz the empire gives up almost all of Hungary and Transylvania. It is the first major treaty in which the Ottomans lose territory.",
 ["Prince Eugene of Savoy crushed the Ottomans at Zenta in 1697.","Venice gained the Morea for a time.","The treaty marked the start of the long Ottoman retreat."],
 (44.0,22.0,2200),{"ott":None,"sob":None,"eug":A("hab","Prince Eugene",45.92,20.08,180)},
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","RO","MD","JO"],["hejaz","crimea_coast","crete"]),("hab",["AT","CZ","SI","SK","HU","HR"],[])],cities=[("Karlowitz",45.2,19.94),("Zenta",45.93,20.08),("Belgrade",44.8,20.46)])
scene("1718–1774","Tulip Era and Kaynarca","In the peaceful 'Tulip Era', Istanbul's elite build gardens and pavilions and the first Ottoman printing press opens. But wars with Russia go badly: in 1774 the Treaty of Küçük Kaynarca frees the Crimean Khanate, which Russia annexes in 1783.",
 ["Tulip bulbs became a mania among the Ottoman elite.","İbrahim Müteferrika printed the first Ottoman Turkish books in 1729.","The treaty let Russia claim to protect Orthodox Christians in the empire."],
 (44.0,32.0,2800),{"eug":None,"rus":A("rus","Russian army",46.5,32.0,200)},
 arrows=[("rus",(47.0,37.0),(44.95,34.1),"Crimea lost")],
 terr=[("ott",["TR","BG","MK","GR","AL","RS","XK","ME","BA","SY","LB","IL","PS","EG","CY","IQ","LY","DZ","TN","RO","MD","JO"],["hejaz","crete"]),("rus",[],["russia_euro","left_bank_ukraine","north_caucasus_steppe","crimea_coast"])],cities=[("Istanbul",41.01,28.98),("Küçük Kaynarca",44.03,27.4),("Sevastopol",44.62,33.52)])
scene("1798–1826","Napoleon, Egypt and the Janissaries","Napoleon invades Egypt in 1798. After the French leave, the Albanian officer Muhammad Ali makes Egypt virtually independent. In 1826, Sultan Mahmud II abolishes the rebellious Janissaries, shelling their barracks: the 'Auspicious Incident'.",
 ["Thousands of Janissaries were killed in a few days.","Muhammad Ali's descendants ruled Egypt until 1952.","Mahmud II introduced European-style uniforms and the fez."],
 (35.0,30.0,2800),{"rus":None,"nap":A("egy","Muhammad Ali's Egypt",30.05,31.25,0),"mah":A("ott","Mahmud II",41.01,28.98,0)},
 terr=[("ott",["TR","BG","MK","GR","AL","XK","ME","BA","SY","LB","IL","PS","CY","IQ","LY","TN","RO","JO"],["hejaz","crete"]),("egy",["EG"],[])],cities=[("Istanbul",41.01,28.98),("Cairo",30.05,31.25),("Alexandria",31.2,29.92)])
scene("1830–1839","Greece and the Tanzimat","After an eight-year war, and the destruction of the Ottoman-Egyptian fleet at Navarino by Britain, France and Russia, Greece wins independence. France seizes Algiers. In 1839 the empire launches the Tanzimat reforms, promising equality to all subjects.",
 ["The poet Lord Byron died fighting for Greek independence in 1824.","Serbia had already won autonomy in 1817.","The Tanzimat created new courts, schools and a modern army."],
 (38.0,24.0,2800),{"nap":None,"mah":A("ott","Ottoman government",41.01,28.98,0),"gre":A("gre","Independent Greece",37.98,23.73,0)},
 terr=[("ott",["TR","BG","MK","AL","XK","BA","SY","LB","IL","PS","CY","IQ","LY","TN","JO"],["hejaz","crete","thessaly_epirus"]),("gre",[],["greece_south"]),("egy",["EG"],[])],cities=[("Athens",37.98,23.73),("Navarino",36.91,21.7),("Algiers",36.75,3.06),("Istanbul",41.01,28.98)])
scene("1853–1856","The Crimean War","Russia attacks, claiming to protect Orthodox Christians. Britain and France join the Ottomans to stop Russian expansion. After a long siege, Sevastopol falls and Russia is defeated, but the war leaves the empire deeply in debt.",
 ["Florence Nightingale nursed British soldiers at Scutari, in Istanbul.","The Charge of the Light Brigade happened at Balaclava in 1854.","The empire declared bankruptcy in 1875."],
 (44.0,32.0,1800),{"gre":None,"mah":None,"all":A("all","British, French and Ottoman forces",44.6,33.5,0),"rus":A("rus","Russian army",44.7,33.7,200,.6)},
 terr=[("ott",["TR","BG","MK","AL","XK","BA","SY","LB","IL","PS","CY","IQ","LY","TN","JO"],["hejaz","crete","thessaly_epirus"]),("rus",[],["russia_euro","left_bank_ukraine","north_caucasus_steppe","crimea_coast"])],cities=[("Sevastopol",44.62,33.52),("Balaclava",44.5,33.6),("Scutari",41.02,29.02)])
scene("1876–1878","Constitution and the Congress of Berlin","The empire adopts its first constitution in 1876, but Sultan Abdul Hamid II soon suspends it. A disastrous war with Russia follows. At the Congress of Berlin, Serbia, Montenegro and Romania become independent, Bulgaria autonomous, and Bosnia and Cyprus are handed to Austria and Britain.",
 ["Russian armies reached the outskirts of Istanbul in 1878.","Abdul Hamid II ruled as an autocrat for 30 years.","He built the Hejaz Railway to Medina."],
 (40.0,28.0,2600),{"all":None,"rus":A("rus","Russian army",41.0,28.8,270,.8),"abd":A("ott","Abdul Hamid II",41.04,29.0,0)},
 terr=[("ott",["TR","SY","LB","IL","PS","JO","IQ","AL","MK","XK","LY","TN"],["thessaly_epirus","hejaz","yemen_coast","crete"]),("bal",["RS","ME","RO","BG"],[]),("hab",["BA"],[]),("all",["CY"],[])],cities=[("Istanbul",41.01,28.98),("Berlin",52.52,13.4),("Sofia",42.7,23.32)])
scene("1908–1913","Young Turks and the Balkan Wars","The Young Turk revolution restores the constitution. But Italy seizes Libya in 1911, and in the Balkan Wars of 1912–13 Serbia, Bulgaria, Greece and Montenegro take almost all the empire's remaining European lands. Only eastern Thrace is left.",
 ["The Committee of Union and Progress (CUP) took real power in 1913.","Albania declared independence in 1912.","Hundreds of thousands of Muslim refugees fled to Anatolia."],
 (39.0,28.0,2800),{"rus":None,"abd":None,"bw":A("bal","Balkan League armies",41.5,26.5,120),"cup":A("ott","Enver Pasha",41.68,26.56,300)},
 terr=[("ott",["TR","SY","LB","IL","PS","JO","IQ"],["hejaz","yemen_coast"]),("bal",["RS","ME","RO","BG","GR","MK","AL","XK"],[])],cities=[("Istanbul",41.01,28.98),("Edirne",41.68,26.56),("Tripoli",32.89,13.19)])
scene("1915","Gallipoli","Having joined the First World War on Germany's side, the empire faces a British and French attempt to force the Dardanelles and take Istanbul. At Gallipoli, troops led by Mustafa Kemal hold the heights. After eight months the Allies withdraw. The same year, the government deports and massacres Armenians: about a million die in the Armenian genocide.",
 ["About half a million soldiers on both sides became casualties at Gallipoli.","Australia and New Zealand mark 25 April as ANZAC Day.","Kemal told his men: 'I do not order you to attack, I order you to die.'"],
 (40.3,27.0,500),{"bw":None,"cup":None,"kem":A("ott","Mustafa Kemal",40.24,26.29,270),"anz":A("all","ANZAC and British troops",40.23,26.27,90,.4)},
 arrows=[("all",(40.0,25.8),(40.23,26.27),"Landings")],
 terr=[("ott",["TR","SY","LB","IL","PS","JO","IQ"],["hejaz","yemen_coast"])],cities=[("Gallipoli",40.41,26.67),("Anzac Cove",40.24,26.28),("Istanbul",41.01,28.98)])
scene("1916–1918","The Arab Revolt and defeat","In Arabia, the Sharif of Mecca launches the Arab Revolt with British help, including T. E. Lawrence. British forces take Baghdad and Jerusalem, and Damascus falls in 1918. On 30 October the empire signs the Armistice of Mudros.",
 ["The Arab Revolt began in June 1916.","General Allenby entered Jerusalem on foot in December 1917.","Allied troops occupied Istanbul from November 1918."],
 (31.0,38.0,2800),{"kem":None,"anz":None,"arb":A("all","Arab Revolt — Faisal",29.5,35.0,0),"brt":A("all","British — Allenby",31.78,35.22,20)},
 arrows=[("all",(30.05,31.25),(33.51,36.29),"Allenby's advance"),("all",(29.0,35.5),(33.51,36.29),"Arab Revolt")],
 terr=[("ott",["TR"],[]),("all",["IQ","PS","IL","JO","SY","LB"],["hejaz"])],cities=[("Mecca",21.42,39.83),("Jerusalem",31.78,35.22),("Damascus",33.51,36.29),("Baghdad",33.31,44.37)])
scene("1920","Treaty of Sèvres","The victorious Allies impose the Treaty of Sèvres, carving up Anatolia among Greece, Armenia, France, Italy and Britain and leaving the sultan a small state around Istanbul and the north. Turkish nationalists in Ankara reject it.",
 ["Greek troops landed at Smyrna (İzmir) in May 1919.","Kemal set up a rival government, the Grand National Assembly, in Ankara.","Sèvres was never put into effect."],
 (39.0,33.0,1500),{"arb":None,"brt":None,"kem":A("ott","Mustafa Kemal — Ankara",39.93,32.86,270),"grk":A("gre","Greek army",38.42,27.14,90)},
 terr=[("ott",[],["sevres_rump"]),("gre",[],["smyrna_zone","east_thrace"]),("arm",[],["armenia_sevres"]),("all",[],["allied_south_anatolia"])],cities=[("Ankara",39.93,32.86),("Istanbul",41.01,28.98),("Smyrna",38.42,27.14)])
scene("1 Nov 1922","Ankara","Kemal's armies drive the Greeks out of Anatolia in the War of Independence. On 1 November 1922 the Grand National Assembly abolishes the sultanate; the last sultan, Mehmed VI, leaves on a British warship. The Republic of Turkey is proclaimed in 1923, and the caliphate is abolished in 1924.",
 ["The Treaty of Lausanne (1923) replaced Sèvres.","Kemal took the surname Atatürk, 'Father of the Turks'.","Ankara became the capital of the new republic."],
 (39.5,32.0,1500),{"grk":None,"kem":A("ott","Mustafa Kemal",39.93,32.86,270)},
 arrows=[("ott",(39.0,30.5),(38.42,27.14),"Greek army driven out")],
 terr=[("ott",["TR"],[])],cities=[("Ankara",39.93,32.86),("Istanbul",41.01,28.98),("İzmir",38.42,27.14)])

add(empire(
 name="Ottoman Empire", aliases=["Ottomans","The Ottoman Empire","Ottoman Turks","Turkish Empire","Osmanli"], subtitle="Six centuries across three continents", date="c. 1299 – 1922",
 context="The Ottomans began as one of many small Turkish principalities on the frontier between the Seljuk Turks and the Byzantine Empire in Anatolia. Under a line of capable sultans they grew into a superpower ruling south-eastern Europe, the Middle East and North Africa, with Istanbul as its capital, and survived for more than six centuries.",
 sides=[S("ott","Ottoman Empire","Osman I, Mehmed II, Selim I, Suleiman the Magnificent and others","#c8463a","At its height perhaps 25–30 million people and over 5 million km²","Expand the realm of Islam and the House of Osman"),
        S("byz","Byzantine Empire","Palaiologos emperors","#a275c9"),S("bey","Anatolian beyliks and Mamluks","Karaman, Germiyan, the Mamluk sultans","#7b8a6a"),S("mam","Mamluk Sultanate","Al-Ghawri","#8a6f4e"),
        S("hab","Habsburgs and crusaders","Charles V, Leopold I, Jan Sobieski","#4f86c6"),S("saf","Safavid Persia","Shah Ismail I","#3f9d6a"),S("tim","Timurids","Timur","#5c6bc0"),
        S("srb","Serbia","Prince Lazar","#9e9e9e"),S("rus","Russian Empire","Catherine the Great, Nicholas I","#d2a55a"),S("egy","Muhammad Ali's Egypt","Muhammad Ali","#b08d57"),
        S("gre","Greece","","#6ea8d8"),S("bal","Balkan states","","#7e57c2"),S("all","Allied powers (Britain, France)","","#2e7d6b"),S("arm","Armenia","","#e57373"),S("mon","Mongol Ilkhanate","","#8d6e63")],
 units={}, scenes=sc,
 key_facts=["The empire lasted about 623 years under 36 sultans of one dynasty.","At its peak it controlled the Black Sea, the Red Sea and much of the Mediterranean coast.","The elite Janissary corps was recruited from Christian boys, converted and trained from childhood.","Coffee houses spread from Ottoman lands to Europe.","Istanbul was one of the largest cities in the world for centuries.","Ottoman rule shaped the borders of over 40 modern countries."],
 outcome="After centuries of power, the Ottoman Empire was defeated in the First World War and dismantled. The sultanate was abolished in 1922 and the Republic of Turkey founded in 1923.",
 legacy="Many modern states in the Balkans, the Middle East and North Africa were carved out of Ottoman lands, and its food, architecture, music and language left deep marks across the region.",
 sources=[W("Ottoman_Empire"),W("History_of_the_Ottoman_Empire"),BR("place/Ottoman-Empire","Ottoman Empire")]))
