# -*- coding: utf-8 -*-
"""The types of UFO shown under Sightings. Definitions follow The UFO Encyclopedia (Jerome Clark, 3rd edition, 2018), retold in our own words.
Every picture is public domain or openly licensed. None is taken from the book."""
from urllib.parse import quote
BOOK = "https://search.worldcat.org/search?q=" + quote("The UFO Encyclopedia Jerome Clark 2018")
def pic(name, who, lic, say, img=None):
    page = "https://commons.wikimedia.org/wiki/File:" + quote(name.replace(" ", "_"))
    return [img or "https://commons.wikimedia.org/wiki/Special:FilePath/" + quote(name) + "?width=960", page, who, lic, say]
TH = "https://thumb.wikimedia.org/wikipedia/commons/thumb/"
# key, name, group, short line for the hover, text, encyclopedia articles, how reports were chosen, picture or None
T = [
 ["light", "Night lights", "shape", "A light in the dark with no clear shape behind it.",
  "A light in the night sky with no visible body behind it. This is the most common kind of report and the one that investigators most often explain, because aircraft, bright planets, stars, meteors, balloons and satellites all look like this at a distance. What is left over usually rests on how the light moved, such as sudden stops and sharp turns, and a single point of light in the dark gives the eye little to judge distance or speed by.",
  ["Nocturnal lights, in the introduction"], "Reports coded as a nocturnal light, or whose shape was given as a light.", None],
 ["disc", "Discs and saucers", "shape", "A flat, round object, usually seen by day.",
  "A flat, round object, often metallic and sometimes with a dome. A farmer near Denison, Texas, compared one to a large saucer in January 1878, but discs only came to dominate the reports from June 1947, when the press took up the phrase “flying saucer”. They have since given way to lights and triangles. Two photographs taken on a farm near McMinnville, Oregon, in May 1950 are still argued over. The Air Force's own scientific review found them consistent with a real object, and two sceptics took the shadows as a sign of a hoax.",
  ["Daylight Discs", "McMinnville Photos"], "Reports whose shape was given as a disc or saucer, and daylight discs with no shape given.",
  pic("Trent1 UFOA 1200dpi.jpg", "Paul Trent", "CC BY 3.0", "One of the two McMinnville photographs, Oregon, 11 May 1950. Whether it shows a distant object or a model on a thread is disputed.")],
 ["orb", "Spheres and orbs", "shape", "A ball, glowing or metallic.",
  "A ball, either glowing or metallic. Round shapes are among the easiest to get wrong, since a balloon, a lantern, a planet out of focus and an insect close to a lens all turn into a disc of light. Military cameras have also filmed small metallic spheres. The Pentagon's UFO office showed one filmed over the Middle East in July 2022 as typical of what it sees most, and said that it did nothing beyond known technology but could not be fully identified from the video. Bellingcat traced the place to eastern Syria and concluded that it was probably a party balloon.",
  ["Foo Fighters", "Green Fireballs and Other Southwestern Lights"], "Reports whose shape was given as a sphere, ball, orb or circle.",
  pic("MiddleEast UAP 20220712 Official Footage from the USG for Public Release.webm", "United States Department of Defense", "Public domain", "A frame of the video filmed by a military drone in the Middle East on 12 July 2022. The Pentagon has not identified the object.", TH + "f/f7/MiddleEast_UAP_20220712_Official_Footage_from_the_USG_for_Public_Release.webm/960px-MiddleEast_UAP_20220712_Official_Footage_from_the_USG_for_Public_Release.webm.jpg")],
 ["cigar", "Cigars and cylinders", "shape", "A long, wingless body, sometimes wrapped in cloud.",
  "A long body without wings. Some are described as wrapped in cloud, with small discs coming out and going back in. The best known of these “cloud cigars” were reported in France in 1954, over Vernon on 23 August and in the Vendée on 14 September, where many people were said to have watched from different villages. An aircraft seen side on with the sun on it, its wings lost in the glare, looks much the same.",
  ["Cloud Cigars"], "Reports whose shape was given as a cigar, cylinder, torpedo or rocket.",
  pic("Cigar shaped UAP.webp", "United States Air Force Office of Special Investigations, through the National Archives", "Public domain", "A photograph kept in an Air Force file. What it shows has not been established for this map.")],
 ["tri", "Triangles and boomerangs", "shape", "A dark wedge with lights at its corners.",
  "A dark wedge, usually at night, often with a light at each corner and little or no sound. Reports come in waves, among them the Hudson Valley in New York State in the 1980s and Belgium from 1989 to 1991. The eye easily joins separate lights in a dark sky into one solid shape, so aircraft in formation are a common explanation. Over Phoenix, Arizona, on 13 March 1997, people reported a great V of lights at about 8 pm, and the lights filmed at 10 pm were traced to flares dropped by A-10 aircraft.",
  ["Phoenix Lights"], "Reports whose shape was given as a triangle, V, chevron, delta or boomerang.",
  None],
 ["fire", "Fireballs", "shape", "A bright ball with a tail or trail.",
  "A bright ball, often with a tail. Most are meteors or falling pieces of satellites. The case that worried the United States military was a run of green fireballs over New Mexico from December 1948, close to its nuclear weapons laboratories. The meteor specialist Lincoln LaPaz studied them and found no fragments where some should have been, and no witness had heard a sound. LaPaz told Air Force investigators that they were probably artificial. Others held that they were unusual meteors, and the matter was never settled.",
  ["Green Fireballs and Other Southwestern Lights"], "Reports whose shape was given as a fireball.", None],
 ["other", "Other shapes", "shape", "Ovals, eggs, diamonds, rectangles, cones and more.",
  "Ovals, eggs, diamonds, rectangles, cones, teardrops and crosses. Reports rarely agree on one fixed design. That is hard to square with a single kind of craft, and it is also what would be expected if many different ordinary things were being misread. A disc seen at an angle looks oval, so the line between this group and the discs is not sharp.",
  ["Daylight Discs"], "Reports whose shape was given as an oval, egg, diamond, rectangle, cone, teardrop, cross, cube, dome or crescent.", None],
 ["radar", "Radar and instruments", "near", "Seen by eye and picked up by an instrument too.",
  "An object seen by eye and picked up by an instrument at the same time. These carry more weight because two kinds of evidence agree, though radar can also be fooled by weather, birds and faults. On 17 July 1957 the crew of an RB-47 reconnaissance jet over the southern United States followed a light that they saw, that ground radar tracked and that their own equipment picked up as a radio signal. The Air Force's scientific review could not explain it, and sceptics have offered explanations that the encyclopedia rejects.",
  ["RB-47 Electronic Intelligence Case, 1957"], "Reports coded as radar and visual.",
  pic("FLIR1 Official UAP Footage from the USG for Public Release.webm", "United States Navy", "Public domain", "A frame of the infrared video taken by a Navy jet off California in November 2004. The Navy released it in 2020 and lists the object as unidentified.", TH + "7/70/FLIR1_Official_UAP_Footage_from_the_USG_for_Public_Release.webm/330px-FLIR1_Official_UAP_Footage_from_the_USG_for_Public_Release.webm.jpg")],
 ["ce1", "Close, without traces", "near", "Close encounters of the first kind, within 500 feet.",
  "An object or very bright light within 500 feet of the witness that leaves nothing behind. The astronomer J. Allen Hynek, who advised the Air Force, called it a close encounter of the first kind in 1972. Being close should make a mistake less likely, but witnesses can also be wrong about how close they are. Investigators in the United States traced some silent, hovering craft to advertising planes that were much further off than people believed.",
  ["Close Encounters of the First Kind"], "Reports coded as a close encounter of the first kind.",
  pic("Drawing of a UFO sighted in Brighton, Victoria, Australia (1970-71).jpg", "RileyXeon", "CC BY-SA 4.0", "A drawing of an object reported in Brighton, Australia, in 1970 or 1971.")],
 ["ce2", "Close, with effects", "near", "Close encounters of the second kind, with marks, injuries or stalled engines.",
  "An object that is said to have acted on its surroundings. Stalled cars, burns, flattened plants and marks in the soil all count, and Hynek called them close encounters of the second kind. Scientific American printed a letter about a family near Maracaibo, Venezuela, who fell ill after a dazzling light lit their hut in October 1886. In January 1966 a ring of flattened reeds was found in a lagoon near Tully, Australia, after a farmer saw an object rise from it. Traces can be tested, but a test seldom shows what made them.",
  ["Close Encounters of the Second Kind", "Tully and Other UFO Nests"], "Reports coded as a close encounter of the second kind.",
  pic("UFO-monumentet i Ängelholm 1.jpg", "David Castor", "Released to the public (CC0)", "The monument at Ängelholm, Sweden, with casts of the marks that Gösta Carlsson said a landed craft had left in May 1946. Carlsson told the story in the early 1970s.")],
 ["ce3", "With beings", "near", "Close encounters of the third kind, with figures in or near the object.",
  "Figures seen in or near the object. Hynek called this a close encounter of the third kind and admitted to a wish to leave it out. Stories of crews go back to the airship tales of 1896 and 1897, and descriptions range from ordinary people to small beings with large heads. At a farmhouse near Kelly, Kentucky, in August 1955 a family said that small figures with shining eyes came to the doors and windows for hours. Police found only broken windows and holes in the screens, and sceptics think that the visitors were great horned owls.",
  ["Close Encounters of the Third Kind"], "Reports coded as a close encounter of the third kind.",
  pic("Emilcin-pomnik.jpg", "Lukke", "CC BY-SA 2.5", "The memorial at Emilcin, Poland, where a farmer said that two small beings took them aboard a craft in May 1978. Later Polish researchers concluded that it was a hoax played on the farmer.")],
 ["taken", "Abductions", "near", "People who say they were taken aboard.",
  "People who say they were taken aboard and examined. The idea reached the public in the 1960s with Betty and Barney Hill, who reported an encounter in New Hampshire in September 1961, and it stood at the centre of the subject in the 1980s and 1990s. Many accounts, the Hills' among them, were filled in under hypnosis, which psychologists say encourages detailed fantasies. Cases that begin in bed share much with sleep paralysis, in which a person wakes unable to move and senses somebody in the room.",
  ["Abduction Phenomenon"], "Reports coded as a close encounter of the fourth kind.",
  pic("Travis Walton Hangar view.jpg", "Dan Frederiksen", "CC BY-SA 2.5", "An illustration of the hangar that Travis Walton described after disappearing in Arizona in November 1975. His account is disputed.")],
 ["old", "Old sky signs", "past", "Battles, serpents and wonders in the sky before 1850.",
  "Armies, crosses, serpents, dragons and globes in the sky, written down as omens or wonders. The printed sheet about Nuremberg on 14 April 1561 describes globes, rods and crosses fighting around the rising sun, and sceptics think of a sun dog, the false suns and arcs that ice crystals make. Flying serpents are recorded from 793 in England to the 1890s in the United States, where newspapers also made such stories up. The Nuremberg sheet calls its sight a warning from God, and reading such accounts as craft is a modern habit.",
  ["Sky Serpents", "Space Animals"], "Every catalogue report dated before 1850.",
  pic("Himmelserscheinung über Nürnberg vom 14. April 1561.jpg", "Hanns Glaser, in the Zentralbibliothek Zürich", "Public domain", "The sheet printed at Nuremberg in 1561.")],
 ["ship", "Mystery airships", "past", "The American airship reports of 1896 and 1897.",
  "From November 1896 to the spring of 1897, newspapers across the United States printed accounts of a great airship with searchlights, years before any such craft could cross a country. Some told of landings and talks with its inventor. Many were jokes by reporters or readers and some were sightings of Venus. The encyclopedia finds that no single answer covers them all.",
  ["Airship Sightings in the Nineteenth Century"], "Every catalogue report from October 1896 to June 1897, whatever its shape. Nearly all are from the United States.",
  pic("Mystery airship SFCall Nov 22 1896.jpg", "San Francisco Call", "Public domain", "A drawing printed in the San Francisco Call on 22 November 1896.")],
 ["foo", "Foo fighters", "past", "Lights that followed aircraft in the Second World War.",
  "Lights and balls of fire that airmen said kept pace with their aircraft in the Second World War. Most reports come from its last two years, over Germany and the Pacific, and crews on both sides suspected an enemy weapon. None was ever found. Electrical discharge at the wingtips, light reflected by ice crystals, anti-aircraft rockets and illusions of night flying have all been proposed.",
  ["Foo Fighters"], "Every catalogue report from September 1941 to August 1945, whatever its shape.",
  pic("Roswell UFO Museum - Diorama Nazi Foo-Fighter (6080671892) (cropped).jpg", "mr_t_77", "CC BY-SA 2.0", "A museum model in Roswell that imagines a German secret weapon. There is no hard evidence that it existed.")],
 ["ghost", "Ghost rockets", "past", "Missiles reported over Scandinavia in 1946.",
  "Rocket and cigar shapes reported over Sweden and its neighbours in 1946, when people feared that the Soviet Union was testing captured German missiles. Several were seen to fall into lakes, and soldiers searched Lake Kölmjärv after a report on 19 July without finding anything. Many sightings were meteors. The Swedish military said in October 1946 that some clear observations could not be explained as natural events, Swedish aircraft or imagination. A Soviet origin has never been shown.",
  ["Ghost Rockets"], "Every catalogue report from May to December 1946 in Scandinavia, Finland and the coasts near by.",
  pic("Ghost rocket search July 1946.jpg", "Swedish military", "Public domain", "The military search for a ghost rocket in a Swedish lake in July 1946.")],
 ["earth", "Recurring local lights", "past", "Lights that keep coming back to one place.",
  "Lights that keep returning to one place. At Hessdalen in Norway people reported them up to four times a day in the early 1980s, and researchers who camped there in 1984 recorded 188 sightings, some of them aircraft. One theory holds that strain in the rocks makes them, but it rests mostly on statistics. At Marfa in Texas, students who watched for four nights in 2004 and scientists who watched for 20 nights in 2008 traced the lights to car headlights and small fires.",
  ["Earthlights and Tectonic Strain Theory", "Hessdalen Lights"], "Every catalogue report within 30 km of Hessdalen, Marfa, Brown Mountain or Boulia in Queensland, whatever its shape.",
  pic("The Marfa Mystery Lights (3525821502).jpg", "Jon Hanson", "CC BY 2.0", "People watching for the lights at night near Marfa, Texas, in 2009.")],
 ["uso", "Underwater objects", "sea", "Objects seen in the water, entering it or leaving it.",
  "Objects seen in the water, going into it or coming out of it. Something that only flew over the sea is not counted. At Shag Harbour in Canada on 4 October 1967 witnesses, police officers among them, saw lights come down into the water. A three-day search by navy divers found nothing, and the object was never officially identified.",
  [], "", pic("Shag Harbour Incident Park.jpg", "SnowyBadger", "CC BY-SA 4.0", "The park at Shag Harbour, Nova Scotia, that marks the 1967 report.")],
 ["ifo", "What they turn out to be", "ifo", "Ordinary things taken for UFOs, and how often.",
  "Most reports that are properly investigated turn out to be ordinary things such as aircraft, stars and planets, balloons, satellites, meteors and odd clouds. The United States Air Force left 701 of 12,618 reports unidentified, which is about 6 per cent. France's official office leaves about 3 per cent unexplained. In a civilian study of 1,307 American reports published in 1979, 29 per cent were bright stars or planets, 19 per cent advertising planes and about 16 per cent other aircraft. The encyclopedia argues that such figures mislead, because cases with too little information should count neither as solved nor as unsolved. Some answers were hidden at the time. The wreckage at Roswell in 1947 came from a secret balloon project, according to the Air Force in 1994.",
  ["UFO, IFO, and Insufficient Data"], "",
  pic("Iotw2232a Not a Flying Saucer.jpg", "International Gemini Observatory/NOIRLab/NSF/AURA/J. Chu", "CC BY 4.0", "Lens-shaped clouds, which form over mountains and are often reported as saucers.")],
]
GROUPS = [["shape", "By shape"], ["near", "By how close"], ["past", "By time and place"], ["sea", "In the water"], ["ifo", "Explained"]]
W = "https://en.wikipedia.org/wiki/"
# other sources for facts that are not from the encyclopedia
MORE = {
 "orb": [["Bellingcat, on the Middle East video, October 2023", "https://bellingcat.com/news/2023/10/24/isnt-that-a-balloon-deflating-a-dod-ufo-video"]],
 "tri": [["History.com, on black triangles", "https://www.history.com/articles/black-triangle-ufos-facts"], ["Belgian UFO wave, Wikipedia", W + "Belgian_UFO_wave"]],
 "radar": [["Pentagon UFO videos, Wikipedia", W + "Pentagon_UFO_videos"]],
 "ce2": [["Atlas Obscura, on the Ängelholm memorial", "https://atlasobscura.com/places/angelholm-ufo-memorial"]],
 "ce3": [["Atlas Obscura, on the Emilcin memorial", "https://atlasobscura.com/places/emilcin-ufo-memorial"], ["Kelly–Hopkinsville encounter, Wikipedia", W + "Kelly%E2%80%93Hopkinsville_encounter"]],
 "taken": [["The Conversation, on explanations of abduction accounts", "https://theconversation.com/some-scientific-explanations-for-alien-abduction-that-arent-so-out-of-this-world-71255"], ["Barney and Betty Hill incident, Wikipedia", W + "Barney_and_Betty_Hill_incident"], ["Travis Walton incident, Wikipedia", W + "Travis_Walton_incident"]],
 "old": [["1561 celestial phenomenon over Nuremberg, Wikipedia", W + "1561_celestial_phenomenon_over_Nuremberg"]],
 "foo": [["Foo fighter, Wikipedia", W + "Foo_fighter"]],
 "earth": [["Marfa lights, Wikipedia", W + "Marfa_lights"]],
 "uso": [["Shag Harbour UFO incident, Wikipedia", W + "Shag_Harbour_UFO_incident"]],
 "ifo": [["Identification studies of UFOs, Wikipedia", W + "Identification_studies_of_UFOs"], ["Project Blue Book, Wikipedia", W + "Project_Blue_Book"], ["GEIPAN, Wikipedia", W + "GEIPAN"]],
}
def add(counts):
    """One record for each type: key, name, group, hover line, text, sources, how chosen, picture, number of reports."""
    return [[k, n, g, h, t, [["The UFO Encyclopedia, 3rd edition, Jerome Clark, 2018: " + "; ".join(a), BOOK]] * bool(a) + MORE.get(k, []), how, p, counts["n"].get(k)] for k, n, g, h, t, a, how, p in T]
