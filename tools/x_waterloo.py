from lib import *
# Battle of Waterloo, expanded: 26 scenes. Figures checked against the Wikipedia article (strengths, losses, times).

HOU=(50.6708,4.395); LHS=(50.6772,4.4155); LBA=(50.6668,4.4135); PLA=(50.661,4.433); PAP=(50.682,4.431)
FIELD=[("Waterloo",50.715,4.399),("Mont-Saint-Jean",50.687,4.409),("La Haye Sainte",50.6772,4.4155),("Hougoumont",50.6708,4.395),("La Belle Alliance",50.6668,4.4135),("Plancenoit",50.661,4.433),("Papelotte",50.682,4.431)]
REGION=[("Brussels",50.85,4.35),("Charleroi",50.411,4.444),("Namur",50.467,4.867),("Quatre Bras",50.571,4.454),("Ligny",50.511,4.578),("Wavre",50.717,4.60),("Waterloo",50.715,4.399)]

U = {
 # Wellington's army
 "hou":("all","infantry","Hougoumont garrison — Guards",50.6705,4.3950,180,1,I("Lt-Col James Macdonell","about 1,500 at first, some 2,600 by evening","Held the château all day, even after its buildings were set on fire.")),
 "wr":("all","infantry","Maitland's Foot Guards",50.6790,4.4030,180,1,I("Major-General Peregrine Maitland","about 2,000 men (2nd and 3rd battalions, 1st Foot Guards)","Broke the Imperial Guard's attack with close-range volleys; renamed the Grenadier Guards in honour of it.")),
 "wel":("all","infantry","Alten's division — centre",50.6800,4.4130,180,1,I("Lt-General Count Alten","about 7,000 British, KGL and Hanoverian troops","Held the crossroads all day; lost about half its men.")),
 "lhs":("all","infantry","La Haye Sainte — King's German Legion",50.6770,4.4150,180,1,I("Major George Baring","about 400 light infantry, reinforced to about 800","Forced out around 18:30 when ammunition ran out; only 42 of the original garrison got away.")),
 "pic":("all","infantry","Picton's division",50.6805,4.4200,180,1,I("Lt-General Sir Thomas Picton","about 7,000 men","Stopped d'Erlon's attack; Picton was shot dead leading the counter-attack.")),
 "byl":("all","infantry","Bylandt's Dutch-Belgian brigade",50.6795,4.4185,180,1,I("Major-General Count Bylandt","about 3,000 men","Fell back under d'Erlon's attack after heavy losses at Quatre Bras.")),
 "uni":("all","cavalry","Union Brigade",50.6840,4.4190,180,1,I("Major-General Sir William Ponsonby","about 1,300 English, Scottish and Irish dragoons","Smashed d'Erlon's columns, then charged too far; Ponsonby was killed by lancers.")),
 "hhd":("all","cavalry","Household Brigade",50.6840,4.4110,180,1,I("Major-General Lord Edward Somerset","about 1,300 Life Guards and dragoon guards","Routed the French cuirassiers near La Haye Sainte; ended the day with about 200 mounted men.")),
 "lgt":("all","cavalry","Vivian's and Vandeleur's light cavalry",50.6850,4.4320,180,1,I("Major-Generals Vivian and Vandeleur","about 2,500 hussars and light dragoons","Covered the Union Brigade's retreat, shifted to the centre at 19:00 and led the final pursuit.")),
 "brn":("all","infantry","Brunswickers",50.6850,4.4030,180,1,I("Colonel Olfermann (their Duke was killed at Quatre Bras)","about 6,000 men","Plugged the gaps in the centre during the evening crisis.")),
 # French
 "rei":("fra","infantry","Reille's corps",50.6660,4.3980,0,1,I("General Honoré Reille; Prince Jérôme Bonaparte led the Hougoumont attacks","about 13,000 infantry","Spent the day in costly attacks on Hougoumont and never took it.")),
 "erl":("fra","infantry","d'Erlon's corps",50.6700,4.4220,0,1,I("General Jean-Baptiste Drouet, Comte d'Erlon","about 16,000 infantry","Shattered by the British heavy cavalry at 14:00; rallied for the evening attacks.")),
 "gb":("fra","artillery","Grand battery",50.6715,4.4170,0,1,I("Napoleon's artillery chiefs","about 80 guns","Bombarded the Allied centre from around noon until dusk.")),
 "ney":("fra","cavalry","Milhaud's cuirassiers",50.6640,4.4080,0,1,I("Marshal Michel Ney; General Milhaud","about 5,000 heavy cavalry at first, about 9,000 with the Guard cavalry","Wrecked in charge after charge against the Allied squares.")),
 "nap":("fra","camp","Napoleon at Rossomme",50.6570,4.4140,0,1,I("Emperor Napoleon I","about 73,000 men and 250 guns in all","Fled the field around 21:00; abdicated four days later.")),
 "gua":("fra","infantry","Imperial Guard",50.6600,4.4130,0,1,I("Marshal Mortier was ill; Generals Friant, Morand and Drouot led it","about 13,000 Old, Middle and Young Guard","The Middle Guard's repulse at 19:45 broke the army's will to fight.")),
 "lob":("fra","infantry","Lobau — VI Corps",50.6640,4.4250,90,1,I("General Georges Mouton, Comte de Lobau","about 10,000 men","Held the Prussians off at Plancenoit for hours; Lobau was captured.")),
}

sc=[]
sc.append(Sc("26 Feb 1815","Elba to Paris","Napoleon escapes from exile on the island of Elba with about 1,000 men. Landing in southern France, he marches on Paris. Troops sent to stop him join him instead, and King Louis XVIII flees.",
  ["Marshal Ney promised to bring Napoleon back 'in an iron cage', then went over to him.","Napoleon reached Paris on 20 March without a shot fired.","His second reign is known as the Hundred Days."],
  (45.5,6.5,1300),{"elb":("fra","army","Napoleon and 1,000 men",43.57,7.07,330,1,I("Napoleon","about 1,000 Old Guard soldiers at first","Grew into a whole army as regiments joined him on the road."))},
  arrows=[("fra",(42.81,10.31),(43.57,7.07),"From Elba"),("fra",(43.57,7.07),(48.86,2.35),"Route to Paris")],
  cities=[("Elba",42.81,10.31),("Golfe-Juan",43.57,7.07),("Grenoble",45.19,5.72),("Lyon",45.76,4.84),("Paris",48.86,2.35)]))
sc.append(Sc("Mar–Jun 1815","The Seventh Coalition","Britain, Prussia, Austria and Russia declare Napoleon an outlaw and promise 150,000 men each. The nearest armies are in Belgium: Wellington's mixed Anglo-allied army around Brussels and Blücher's Prussians around Namur.",
  ["Wellington called his force 'an infamous army': many of his best veterans had gone to America.","Only about a third of Wellington's army was British.","Austrian and Russian armies would not be ready until July."],
  (50.2,5.5,700),{"elb":None,"wa":("all","army","Wellington's army",50.85,4.35,180,1,I("Duke of Wellington","about 107,000 British, Dutch-Belgian, Hanoverian, Brunswick and Nassau troops","Held at Waterloo until the Prussians arrived.")),
   "pa":("pru","army","Blücher's army",50.47,4.87,240,1,I("Field Marshal Gebhard von Blücher, 72","about 120,000 men in four corps","Beaten at Ligny, then marched to Waterloo and decided the battle.")),
   "fa":("fra","army","Armée du Nord",50.0,4.2,0,1,I("Napoleon","about 125,000 men","Destroyed at Waterloo."))},
  cities=[("Brussels",50.85,4.35),("Namur",50.467,4.867),("Paris",48.86,2.35),("Liège",50.63,5.57),("Ghent",51.05,3.72)]))
sc.append(Sc("15 Jun","Charleroi","Napoleon strikes first. He crosses the River Sambre at Charleroi and drives into the gap between the two Allied armies, planning to beat each one before they can join.",
  ["Wellington heard the news at the Duchess of Richmond's ball in Brussels.","'Napoleon has humbugged me, by God!' he is reported to have said.","Napoleon's plan relied on speed: he was outnumbered two to one."],
  (50.58,4.6,75),{"fa":(50.42,4.45,0,1),"wa":(50.80,4.36,180,1),"pa":(50.50,4.70,240,1)},
  arrows=[("fra",(50.30,4.40),(50.42,4.45),"Across the Sambre")],cities=REGION))
sc.append(Sc("16 Jun","Ligny and Quatre Bras","Napoleon beats Blücher at Ligny; the old marshal is trampled under his dead horse. Eight kilometres away, Marshal Ney fails to take the crossroads at Quatre Bras from Wellington. Then the Prussians make the key decision: they retreat north towards Wavre, not east.",
  ["Prussian losses at Ligny were about 16,000.","The Duke of Brunswick was killed at Quatre Bras.","d'Erlon's corps marched between the two battles all day and fought at neither."],
  (50.55,4.52,30),{"fa":None,"wa":None,"pa":None,"nl":("fra","army","Napoleon at Ligny",50.505,4.57,30,1),"bl":("pru","army","Blücher at Ligny",50.52,4.60,210,.7),
   "ny":("fra","army","Ney at Quatre Bras",50.56,4.44,0,1),"wq":("all","army","Wellington at Quatre Bras",50.575,4.455,180,.9)},
  arrows=[("pru",(50.53,4.60),(50.70,4.59),"Retreat to Wavre")],cities=REGION))
sc.append(Sc("17 Jun","Retreat in the rain","Wellington falls back to a ridge he has already chosen at Mont-Saint-Jean, south of the village of Waterloo. A thunderstorm turns roads to mud. Napoleon sends Marshal Grouchy with 33,000 men after the Prussians.",
  ["Lord Uxbridge's cavalry covered the retreat in a skirmish at Genappe.","Blücher promised Wellington he would come with at least one corps.","Grouchy reached Wavre too late to stop the Prussians marching west."],
  (50.65,4.5,40),{"nl":None,"bl":None,"ny":None,"wq":None,"wa":("all","army","Wellington's army",50.68,4.41,180,1),"fa":("fra","army","Napoleon follows",50.62,4.45,0,1),
   "pa":("pru","army","Prussians at Wavre",50.717,4.60,270,.85),"gr":("fra","army","Grouchy",50.60,4.66,20,1,I("Marshal Emmanuel de Grouchy","about 33,000 men","Fought the Prussian rearguard at Wavre and missed Waterloo entirely."))},
  arrows=[("all",(50.57,4.455),(50.68,4.41),"To Mont-Saint-Jean"),("fra",(50.52,4.60),(50.68,4.60),"Grouchy pursues")],cities=REGION))
sc.append(Sc("18 Jun, 09:00","Two ridges","The armies face each other across a shallow valley just over a kilometre wide. Wellington hides most of his men behind the crest. Napoleon, at breakfast, tells his generals that beating Wellington will be easy, but waits for the soaked ground to dry.",
  ["About 68,000 Allied troops and 156 guns faced about 73,000 French and 250 guns.","Three farms in front of Wellington's line acted as forts: Hougoumont, La Haye Sainte and Papelotte.","The delay gave the Prussians precious hours to arrive."],
  (50.672,4.412,5),{"wa":None,"fa":None,"gr":None,"pa":None,**{k:v for k,v in U.items()}},cities=FIELD))
sc.append(Sc("11:30","Hougoumont","The battle opens with an attack on the château of Hougoumont on Wellington's right. Meant as a diversion, it sucks in more and more French troops all day.",
  ["Prince Jérôme, Napoleon's youngest brother, led the first attacks.","The defenders cut loopholes in the walls to fire through.","Wellington later said the battle turned on closing the gates of Hougoumont."],
  (50.669,4.397,1.6),{"rei":(50.668,4.395,0,1)},arrows=[("fra",(50.665,4.396),(50.6695,4.395),"Assault Hougoumont")]))
sc.append(Sc("12:30","The north gate","French troops led by a giant officer, Lieutenant Legros, smash open the north gate with an axe and pour into the courtyard. Macdonell and a handful of Guardsmen force the gate shut. Every Frenchman trapped inside is killed except a young drummer boy.",
  ["Legros was nicknamed 'l'Enfonceur', the smasher.","Corporal James Graham was later named the bravest man at Waterloo.","Hougoumont held out against about 9,000 attackers over the day."],
  (50.6705,4.3955,.8),{"rei":(50.6712,4.394,90,.9),"hou":(50.6708,4.3953,270,.85)},arrows=[("fra",(50.6715,4.3925),(50.6711,4.3950),"Through the north gate")]))
sc.append(Sc("13:00","The grand battery","About 80 French guns open fire on Wellington's centre. On the eastern horizon, Napoleon sees dark columns: the Prussians are coming. He sends Lobau's corps to block them and orders Grouchy to march to the battle, but the order arrives far too late.",
  ["Wellington's men lay down behind the ridge, so many cannonballs flew over them.","The soft mud swallowed many cannonballs instead of letting them bounce.","The first Prussians were seen near Chapelle-Saint-Lambert, about 8 km away."],
  (50.676,4.43,7),{"gb":(50.6715,4.4175,0,1),"lob":(50.664,4.432,60,1),"pru1":("pru","infantry","Prussian IV Corps — Bülow",50.69,4.50,240,1,I("General Friedrich von Bülow","about 30,000 men","Took Plancenoit in the evening after hours of fighting."))},
  arrows=[("pru",(50.70,4.58),(50.69,4.50),"Prussians approach")],cities=FIELD+[("Chapelle-Saint-Lambert",50.69,4.50)]))
sc.append(Sc("13:30","d'Erlon's attack","Sixteen thousand French infantry advance in huge columns against Wellington's left centre. Bylandt's brigade, standing exposed on the forward slope, is driven back. The French reach the hedge along the crest.",
  ["The columns were up to 200 men wide and 24 ranks deep.","The tight formation made them hard to deploy and easy to hit.","La Haye Sainte was attacked at the same time and held."],
  (50.678,4.419,2.2),{"erl":(50.6775,4.4205,0,1),"byl":(50.6805,4.418,180,.6),"lhs":(50.6772,4.4153,180,.9)},
  arrows=[("fra",(50.671,4.421),(50.6785,4.4205),"d'Erlon's columns"),("fra",(50.672,4.416),(50.6768,4.4152),"Against La Haye Sainte")]))
sc.append(Sc("14:00","Picton falls","Sir Thomas Picton leads his division's counter-attack through the hedge and is shot through the head. His Highlanders and Scots fire into the French columns at close range, but the line is stretched almost to breaking.",
  ["Picton was fighting in a top hat and civilian coat; his uniform had not arrived.","He had been wounded at Quatre Bras and kept it secret.","The 92nd Highlanders were down to about 220 men."],
  (50.6795,4.4205,1.4),{"pic":(50.6802,4.4205,180,.75,"Picton's division (Picton killed)"),"erl":(50.6788,4.4205,0,.9)}))
sc.append(Sc("14:10","The heavy cavalry charge","Lord Uxbridge launches the Household and Union Brigades. About 2,600 heavy cavalrymen crash into d'Erlon's columns, which dissolve. Thousands of Frenchmen are captured, and two regimental eagles are taken.",
  ["Sergeant Charles Ewart of the Scots Greys took the eagle of the French 45th.","Captain Clark and Corporal Stiles of the Royal Dragoons took the eagle of the 105th.","About 3,000 French prisoners were taken."],
  (50.677,4.418,2.4),{"uni":(50.6765,4.420,180,1),"hhd":(50.6765,4.4145,180,1),"erl":(50.6755,4.4215,180,.55),"byl":(50.6815,4.418,180,.6)},
  arrows=[("all",(50.684,4.419),(50.676,4.421),"Union Brigade"),("all",(50.684,4.411),(50.676,4.414),"Household Brigade")]))
sc.append(Sc("14:30","Too far","The cavalry gallop on, out of control, right into the grand battery. Exhausted, on blown horses, they are counter-attacked by French lancers and cuirassiers. Sir William Ponsonby is killed. Vandeleur's light dragoons ride in to rescue the survivors.",
  ["The British heavy cavalry lost about 1,200 men and 1,300 horses.","Ponsonby's own horse was stuck in the mud when the lancers caught him.","Uxbridge later blamed himself for not keeping a reserve."],
  (50.673,4.419,2.4),{"uni":(50.6725,4.4185,180,.45),"hhd":(50.6745,4.415,0,.5),"lgt":(50.6775,4.428,220,1),"erl":(50.670,4.4225,0,.5),"lnc":("fra","cavalry","French lancers",50.6705,4.426,300,1,I("General Jacquinot","about 1,000 lancers and cuirassiers","Caught the British heavy cavalry and cut it down."))},
  arrows=[("fra",(50.671,4.427),(50.673,4.419),"Lancers counter-attack"),("all",(50.679,4.43),(50.674,4.422),"Vandeleur rescues")]))
sc.append(Sc("15:00","Hougoumont burns","French howitzers set Hougoumont's barns and château on fire; wounded men inside burn to death. Wellington sends a note: hold the walls even if the roofs fall in. The garrison holds, and La Haye Sainte beats off another assault.",
  ["The fire stopped at the feet of a wooden statue of Christ in the chapel.","Wellington's pencil note to Hougoumont still survives.","The Guards brought in more men through the north gate."],
  (50.672,4.405,2.6),{"uni":(50.684,4.419,180,.4),"hhd":(50.684,4.411,180,.4),"lnc":None,"erl":(50.667,4.423,0,.55),"hou":(50.6708,4.3953,180,.8,"Hougoumont garrison — buildings ablaze")}))
sc.append(Sc("16:00","Ney's cavalry charges","Seeing wounded and prisoners moving to the rear, Marshal Ney thinks Wellington is retreating. He leads about 5,000 cavalry up the slope with no infantry support. The Allied infantry form squares, and the horsemen swirl around them, unable to break in.",
  ["A square presented a hedge of bayonets on every side.","Gunners fired until the last moment, then ran into the squares.","No one thought to spike the abandoned Allied guns, so they fired again after each charge."],
  (50.677,4.407,2.2),{"ney":(50.6775,4.407,0,.85),"wr":(50.6795,4.4045,180,.9),"wel":(50.6795,4.4115,180,.85),"brn":(50.6805,4.401,180,1)},
  arrows=[("fra",(50.667,4.408),(50.678,4.407),"Massed cavalry")]))
sc.append(Sc("16:30","Plancenoit","Bülow's Prussian corps bursts out of the Bois de Paris and attacks Lobau, then the village of Plancenoit, right behind the French line. Napoleon now fights two battles at once.",
  ["Blücher, bruised and smelling of liniment, rode with the leading troops.","Plancenoit's church and churchyard were fought over house by house.","The Prussians lost about 7,000 men during the day."],
  (50.665,4.43,4.5),{"pru1":(50.664,4.445,250,1),"lob":(50.663,4.435,90,.8)},
  arrows=[("pru",(50.669,4.455),(50.662,4.437),"Prussian attack")]))
sc.append(Sc("17:30","Charge after charge","Ney throws in more cavalry, including Kellermann's cuirassiers and the Guard cavalry, about 9,000 horsemen in all. For two hours they charge again and again. The squares hold, but they are shot to pieces by French artillery between charges.",
  ["The 27th Inniskillings lost about two-thirds of its men while standing in square.","Ney had several horses killed under him.","The French cavalry was ruined before the infantry could be used."],
  (50.677,4.407,2.2),{"ney":(50.6772,4.4072,0,.55,"Ney's cavalry — 9,000 horsemen"),"wr":(50.6795,4.4045,180,.8),"wel":(50.6795,4.4115,180,.7)},
  arrows=[("fra",(50.668,4.404),(50.678,4.404),"Kellermann's cuirassiers"),("fra",(50.668,4.412),(50.678,4.411),"Guard cavalry")]))
sc.append(Sc("18:00","The Young Guard","The Prussians take Plancenoit. Napoleon sends the Young Guard, who retake it, then two battalions of the Old Guard, who clear it at bayonet point. Meanwhile Zieten's Prussian corps comes into view near Papelotte on Wellington's far left.",
  ["Two Old Guard battalions drove out about 14 Prussian battalions.","Zieten's arrival let Wellington move cavalry from his left to his centre.","By now the French line was bent into a horseshoe."],
  (50.668,4.432,5),{"yg":("fra","infantry","Young Guard — Duhesme",50.660,4.430,90,1,I("General Philibert Duhesme","about 4,200 men","Fought for Plancenoit until overwhelmed; Duhesme was mortally wounded.")),"pru1":(50.663,4.44,250,.8),
   "pru2":("pru","infantry","Prussian I Corps — Zieten",50.69,4.46,230,1,I("General Hans von Zieten","about 20,000 men","Broke into the French right at Papelotte at about 20:00."))},
  arrows=[("fra",(50.659,4.42),(50.661,4.43),"Young Guard counter-attack"),("pru",(50.70,4.49),(50.69,4.46),"Zieten arrives")]))
sc.append(Sc("18:30","La Haye Sainte falls","Out of rifle ammunition, the King's German Legion is overrun at La Haye Sainte. The French bring guns and skirmishers up to within a few hundred metres of Wellington's centre, which comes close to breaking.",
  ["Baker rifles used special ammunition; the cart carrying it never arrived.","Major Baring escaped with just 42 men of his original garrison.","The 5th Line Battalion of the KGL was cut down by cuirassiers when ordered to deploy."],
  (50.678,4.414,1.6),{"lhs":(50.6795,4.414,180,.2,"La Haye Sainte falls"),"wel":(50.6802,4.4125,180,.55),"erl":(50.6775,4.4175,0,.5),"gb":(50.675,4.416,0,.8)},
  arrows=[("fra",(50.674,4.4162),(50.6772,4.4155),"Final assault")]))
sc.append(Sc("19:00","Night or the Prussians","Wellington's centre is a ragged line of shattered battalions. He rides along it, plugging gaps with Brunswickers and Nassauers. Vivian's and Vandeleur's light cavalry arrive from the left, freed by Zieten's approach.",
  ["Wellington said: 'Night or the Prussians must come.'","Some battalions were commanded by lieutenants because every senior officer had fallen.","Wellington himself was the only unhurt member of his staff."],
  (50.679,4.41,2.4),{"brn":(50.6805,4.4115,180,.8),"lgt":(50.6825,4.410,180,.9),"wel":(50.6808,4.4135,180,.5),"pru2":(50.686,4.445,230,1)},
  arrows=[("all",(50.684,4.432),(50.6825,4.412),"Light cavalry shift to the centre")]))
sc.append(Sc("19:30","The Imperial Guard","Napoleon sends in his last reserve, five battalions of the Middle Guard, telling the army that Grouchy has arrived. They climb the slope west of La Haye Sainte under heavy fire, their bands playing.",
  ["The Guard had never been beaten in a frontal attack.","The claim that Grouchy had arrived was a lie; the French were seeing Prussians.","Marshal Ney led the advance on foot; his fifth horse had been killed."],
  (50.676,4.407,2),{"gua":(50.6765,4.4065,0,.95,"Middle Guard attacks"),"ney":(50.672,4.409,0,.3)},
  arrows=[("fra",(50.668,4.412),(50.677,4.406),"The Guard attacks")]))
sc.append(Sc("19:45","'La Garde recule!'","As the Guard reaches the crest, Maitland's Foot Guards rise up out of the corn and fire at point-blank range. Then Colonel Colborne swings the 52nd Light Infantry round to fire into the Guard's flank. The Guard falls back, and the cry goes up: 'The Guard retreats!'",
  ["Wellington is said to have called, 'Now Maitland, now's your time!'","Dutch General Chassé's guns and bayonets stopped another Guard battalion.","The 52nd suffered about 200 casualties in a few minutes."],
  (50.6785,4.405,1.4),{"wr":(50.6788,4.4045,180,.8),"gua":(50.6775,4.406,180,.6),"c52":("all","infantry","52nd Light Infantry — Colborne",50.6795,4.400,120,1,I("Lt-Col Sir John Colborne","about 1,100 men, the largest British battalion","Wheeled to fire into the Guard's flank, then led the advance across the valley."))},
  arrows=[("all",(50.6795,4.401),(50.6778,4.4048),"52nd hits the flank")]))
sc.append(Sc("20:00","The general advance","Wellington stands in his stirrups and waves his hat: the whole line advances. At the same moment Zieten's Prussians break in at Papelotte and the Prussians storm Plancenoit. The French army collapses.",
  ["The French cry 'Nous sommes trahis!' (we are betrayed) spread with the panic.","Some 40,000 Allied infantry and cavalry swept down the slope.","Wellington's army had been reduced to about 40,000 effectives."],
  (50.67,4.418,5),{"gua":(50.668,4.411,180,.5),"rei":(50.663,4.398,180,.4),"erl":(50.664,4.42,180,.4),"ney":None,"gb":None,"wel":(50.672,4.413,180,.5),"wr":(50.672,4.405,180,.75),"c52":(50.670,4.408,160,.8),"pic":(50.673,4.42,180,.55),"lgt":(50.670,4.415,180,.9),"brn":(50.674,4.409,180,.7),"byl":None,"uni":None,"hhd":None,
   "pru1":(50.662,4.432,250,.8),"pru2":(50.678,4.428,230,1),"yg":(50.659,4.428,200,.3),"lob":(50.66,4.432,200,.4)},
  arrows=[("all",(50.679,4.41),(50.668,4.412),"General advance"),("pru",(50.684,4.44),(50.674,4.425),"Zieten breaks in"),("pru",(50.664,4.445),(50.661,4.433),"Plancenoit stormed")]))
sc.append(Sc("20:30","The last squares","A few battalions of the Old Guard form squares near La Belle Alliance and Rossomme to cover the retreat. Surrounded, General Cambronne is supposedly asked to surrender. The army streams south towards Genappe in panic.",
  ["'The Guard dies, but does not surrender' was probably invented by a journalist.","Cambronne was actually captured alive.","Napoleon sheltered in an Old Guard square before riding away."],
  (50.664,4.415,3),{"gua":(50.6645,4.4135,180,.35,"Old Guard squares"),"rei":None,"erl":None,"yg":None,"lob":None,"wel":(50.668,4.413,180,.5),"wr":(50.667,4.407,180,.75),"c52":(50.6665,4.41,160,.8),"lgt":(50.664,4.42,180,.85),"pic":None,"brn":None,"hou":None,"lhs":None,
   "pru1":(50.66,4.425,250,.8),"pru2":(50.668,4.423,220,.9),"nap":(50.652,4.418,180,1,"Napoleon escapes")},
  arrows=[("fra",(50.66,4.414),(50.62,4.44),"Rout towards Genappe")]))
sc.append(Sc("21:15","La Belle Alliance","Wellington and Blücher meet near the inn of La Belle Alliance. Blücher embraces him: 'Mein lieber Kamerad, quelle affaire!' The exhausted British halt, and the Prussians take up the pursuit by moonlight.",
  ["Blücher wanted to name the battle 'La Belle Alliance'.","Wellington named it after Waterloo, where he wrote his dispatch.","Napoleon's carriage was captured at Genappe with his diamonds inside."],
  (50.664,4.416,3),{"gua":None,"nap":None,"c52":None,"lgt":None,"wr":None,"pru2":None,"wel":(50.6672,4.4128,180,.6,"Wellington"),"pru1":(50.6662,4.4145,250,.8,"Blücher")},
  arrows=[("pru",(50.664,4.42),(50.611,4.452),"Prussian pursuit")],cities=FIELD+[("Genappe",50.611,4.452)]))
sc.append(Sc("22 Jun 1815","The end of an era","Napoleon abdicates four days later. He surrenders to the Royal Navy and is exiled to St Helena, a remote island in the South Atlantic, where he dies in 1821. Around 50,000 men lay dead or wounded in a few square kilometres.",
  ["Wellington: 'Nothing except a battle lost can be half so melancholy as a battle won.'","Teeth from the dead were pulled and sold as false teeth, 'Waterloo teeth'.","The Congress of Vienna settlement kept the great powers out of a general war until 1914."],
  (40,-5,9500),{"wel":None,"pru1":None,"sh":("fra","camp","Napoleon in exile",-15.95,-5.7,0,1,I("Napoleon","a small household and British guards","Died on St Helena on 5 May 1821."))},
  arrows=[("fra",(46.0,-1.2),(-15.95,-5.7),"HMS Northumberland to St Helena")],cities=[("Paris",48.86,2.35),("Rochefort",45.94,-0.96),("St Helena",-15.95,-5.7),("Waterloo",50.715,4.399)]))

add(battle(
 name="Battle of Waterloo", aliases=["Waterloo","Waterloo 1815","Battle of Mont-Saint-Jean","La Belle Alliance","Hundred Days"], subtitle="Napoleon's last battle", date="18 June 1815",
 context="Napoleon escaped from exile on Elba in February 1815 and seized power in France again. Before the Allies could unite against him, he struck at the two armies in Belgium: Wellington's Anglo-allied army and Blücher's Prussians. After beating the Prussians at Ligny, he turned on Wellington south of Brussels.",
 terrain="Gentle rolling farmland; Wellington's army behind a low ridge with three fortified farms in front: Hougoumont, La Haye Sainte and Papelotte", weather="Heavy rain overnight left the ground sodden; Napoleon delayed the attack to let it dry",
 sides=[S("all","Wellington's Anglo-allied army","Duke of Wellington","#c8463a","About 68,000 men and 156 guns","Hold the ridge until the Prussians arrived","About 17,000 killed, wounded and missing"),
        S("fra","French Empire","Napoleon I; Marshal Ney","#4f86c6","About 73,000 men and 250 guns","Break Wellington's army before the Prussians could arrive","About 25,000 killed and wounded, 8,000 captured, 220 guns lost"),
        S("pru","Prussian army","Field Marshal Blücher; Gneisenau","#9aa3ad","About 50,000 men and 126 guns engaged","March from Wavre to join Wellington and crush Napoleon","About 7,000 killed and wounded")],
 units={}, scenes=sc,
 key_facts=["Wellington called it 'the nearest-run thing you ever saw in your life'.","About 50,000 men were killed or wounded in one day.","The Prussian arrival from Wavre was decisive.","It ended 23 years of war between France and the rest of Europe.","Fewer than a third of Wellington's men were British."],
 outcome="A decisive Allied victory. The French army was destroyed, Napoleon abdicated on 22 June and was exiled to the remote island of St Helena, where he died in 1821.",
 legacy="Waterloo ended the Napoleonic Wars and began a long period of peace in Europe under the Congress of Vienna settlement. 'Meeting your Waterloo' still means a final defeat.",
 sources=[W("Battle_of_Waterloo"),W("Battle_of_Ligny"),W("Battle_of_Quatre_Bras"),W("Hundred_Days"),BR("event/Battle-of-Waterloo","Battle of Waterloo")]))
