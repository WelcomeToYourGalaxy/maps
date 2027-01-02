# -*- coding: utf-8 -*-
"""The types of UFO shown under Sightings. Definitions follow The UFO Encyclopedia (Jerome Clark, 3rd edition, 2018), retold in our own words.
Every picture is public domain or openly licensed. None is taken from the book."""
from urllib.parse import quote
BOOK = "https://search.worldcat.org/search?q=" + quote("The UFO Encyclopedia Jerome Clark 2018")
def pic(name, who, lic, say, img=None):
    page = "https://commons.wikimedia.org/wiki/File:" + quote(name.replace(" ", "_"))
    return [img or "https://commons.wikimedia.org/wiki/Special:FilePath/" + quote(name) + "?width=960", page, who, lic, say]
TH = "https://thumb.wikimedia.org/wikipedia/commons/thumb/"
# key, name, group, short line for the hover, text, encyclopedia articles, how reports were chosen, picture or None for our own drawing
# No example that was shown to be false is used, and no caption argues over what a picture shows.
T = [
 ["light", "Night lights", "shape", "A light in the dark with no clear shape behind it.",
  "A light in the night sky with no visible body behind it. This is the most common kind of report, and also the one most often traced to aircraft, planets, satellites or meteors. Reports stand out when the light stops, turns sharply or changes speed in a way that those do not.",
  ["Nocturnal lights, in the introduction"], "The catalogues coded them as a light at night, or gave their shape as a light.",
  pic("Still from VHS footage of UFO sent to the British Ministry of Defence.jpg", "The National Archives UK", "No known copyright restrictions", "A frame of a home video sent to the British Ministry of Defence, dated 27 December 2000.")],
 ["disc", "Discs and saucers", "shape", "A flat, round object, usually seen by day.",
  "A flat, round object, often metallic and sometimes with a dome. A farmer near Denison, Texas, compared one to a large saucer in January 1878. Discs came to dominate the reports after 24 June 1947, when the pilot Kenneth Arnold saw nine fast objects near Mount Rainier in Washington State and the press took up the phrase “flying saucer”. They have since given way to lights and triangles.",
  ["Daylight Discs"], "The catalogues gave their shape as a disc or saucer, or coded them as a daylight disc.",
  pic("Arnold AAF document.jpg", "Kenneth Arnold", "Public domain", "The last page of Kenneth Arnold's 1947 report to the Army Air Forces, with a drawing of what was seen.")],
 ["orb", "Spheres and orbs", "shape", "A ball, glowing or metallic.",
  "A ball, either glowing or metallic. Airmen on both sides of the Second World War described balls of light that kept pace with their aircraft, and military crews still report round objects. On 8 September 2021 the crew of an American AC-130 gunship saw about 25 cold round objects on infrared over the Gulf of Oman, some of them in formation. The Pentagon released six videos of them in 2026 and lists the case as unresolved.",
  ["Foo Fighters"], "The catalogues gave their shape as a sphere, ball, orb or circle.",
  pic("DOW-UAP-PR121, Unresolved UAP Report, Gulf of Oman, 2021 (1017802).webm", "United States Department of Defense", "Public domain", "A frame of one of the six videos from the Gulf of Oman, filmed off the gunship's infrared display.")],
 ["cigar", "Cigars and cylinders", "shape", "A long, wingless body, sometimes wrapped in cloud.",
  "A long body without wings. Some are described as wrapped in cloud, with small discs coming out and going back in. The best known of these “cloud cigars” were reported in France in 1954, over Vernon on 23 August and in the Vendée on 14 September, where many people were said to have watched from different villages.",
  ["Cloud Cigars"], "The catalogues gave their shape as a cigar, cylinder, torpedo or rocket.",
  pic("Cigar shaped UAP.webp", "United States Air Force Office of Special Investigations, through the National Archives", "Public domain", "A photograph kept in an Air Force file.")],
 ["tri", "Triangles and boomerangs", "shape", "A dark wedge with lights at its corners.",
  "A dark wedge, usually seen at night, often with a light at each corner and little or no sound. Reports come in waves. The largest in Europe was over Belgium from November 1989 to April 1990. A Belgian group collected as many as 2,600 reports, and on the night of 30 March 1990 the air force sent up two F-16 fighters to look for the objects.",
  [], "The catalogues gave their shape as a triangle, V, chevron, delta or boomerang.",
  pic("Sketch of 'spacecraft' seen near Woolwich.jpg", "The National Archives UK", "No known copyright restrictions", "A witness's sketch sent to the Ministry of Defence after a sighting over Woolwich, London, in 2003.")],
 ["fire", "Fireballs", "shape", "A bright ball with a tail or trail.",
  "A bright ball, often with a tail. Most are meteors or falling pieces of satellites. The case that worried the United States military was a run of green fireballs over New Mexico from December 1948, close to its nuclear weapons laboratories. The meteor specialist Lincoln LaPaz studied them, found no fragments where some should have been, and told Air Force investigators that they were probably artificial. The matter was never settled.",
  ["Green Fireballs and Other Southwestern Lights"], "The catalogues gave their shape as a fireball.", None],
 ["other", "Other shapes", "shape", "Ovals, eggs, diamonds, cones, wheels, airships and more.",
  "Ovals, eggs, diamonds, rectangles, cones, teardrops and crosses. Older accounts add ships in the sky, wheels of light and airships. Reports rarely agree on one fixed design. A disc seen at an angle looks oval, so the line between this group and the discs is not sharp.",
  ["Daylight Discs"], "The catalogues gave their shape as an oval, egg, diamond, rectangle, cone, teardrop, cross, cube, dome or crescent.",
  pic("CIA annotated drawing - UFO above the trees.jpg", "Central Intelligence Agency", "Public domain", "A witness's drawing from files that the CIA put online in 2017. Its notes describe an orange glow from three portholes, just above the treetops.")],
 ["radar", "Radar and instruments", "near", "Picked up by radar, sonar or another instrument, and often seen by eye as well.",
  "An object seen by eye and picked up by an instrument at the same time. These carry more weight because two kinds of evidence agree. A few cases known only from radar or sonar are here as well. On 17 July 1957 the crew of an RB-47 reconnaissance jet over the southern United States followed a light that they saw, that ground radar tracked and that their own equipment picked up as a radio signal. The Air Force's scientific review could not explain it.",
  ["RB-47 Electronic Intelligence Case, 1957"], "The catalogues coded them as seen both by radar and by eye.",
  pic("FLIR1 Official UAP Footage from the USG for Public Release.webm", "United States Navy", "Public domain", "A frame of the infrared video taken by a Navy jet off California in November 2004. The Navy released it in 2020.", TH + "7/70/FLIR1_Official_UAP_Footage_from_the_USG_for_Public_Release.webm/330px-FLIR1_Official_UAP_Footage_from_the_USG_for_Public_Release.webm.jpg")],
 ["ce1", "Close, without traces", "near", "Close encounters of the first kind, within 500 feet.",
  "An object or very bright light within 500 feet of the witness that leaves nothing behind. The astronomer J. Allen Hynek, who advised the Air Force, called it a close encounter of the first kind in 1972. Being close should make a mistake less likely, though distance is hard to judge at night.",
  ["Close Encounters of the First Kind"], "The catalogues coded them as a close encounter of the first kind, which means within 500 feet and with nothing left behind.",
  pic("Drawing of a UFO sighted in Brighton, Victoria, Australia (1970-71).jpg", "RileyXeon", "CC BY-SA 4.0", "A drawing of an object reported in Brighton, Australia, in 1970 or 1971.")],
 ["ce2", "Close, with effects", "near", "Close encounters of the second kind, with marks, injuries or stalled engines.",
  "An object that is said to have acted on its surroundings. Stalled cars, burns, flattened plants and marks in the soil all count, and Hynek called them close encounters of the second kind. Scientific American printed a letter about a family near Maracaibo, Venezuela, who fell ill after a dazzling light lit their hut in October 1886. At Valensole in France on 1 July 1965 the farmer Maurice Masse reported an egg-shaped craft in a lavender field. The gendarmes recorded a hole about 40 cm deep with shallow grooves around it, and the case has never been explained.",
  ["Close Encounters of the Second Kind"], "The catalogues coded them as a close encounter of the second kind, which means that something was affected near by.",
  pic("Plateau de Valensole.jpg", "Ylliab Photo", "CC BY-SA 2.0", "A lavender field on the Valensole plateau in France. The photograph is recent and shows the area, not the spot.")],
 ["ce3", "With beings", "near", "Close encounters of the third kind, with figures in or near the object.",
  "Figures seen in or near the object, which Hynek called a close encounter of the third kind. Descriptions range from ordinary people to small beings with large heads. Near Socorro, New Mexico, on 24 April 1964 the police sergeant Lonnie Zamora reported two figures in white beside a shiny oval craft, which then rose on a flame. Officers who came to the spot found smouldering brush and shallow holes in the ground. The Air Force listed the case as unknown.",
  ["Close Encounters of the Third Kind"], "The catalogues coded them as a close encounter of the third kind, which means that figures were seen.",
  pic("Lonnie Zamora-tuig van 24 April 1964 te Secorro, NM, a.jpg", "JMK", "CC BY-SA 3.0", "A modern illustration of Lonnie Zamora's description. It is not a photograph of the event.")],
 ["taken", "Abductions", "near", "People who say they were taken aboard.",
  "People who say they were taken aboard and examined. The idea reached the public in the 1960s with Betty and Barney Hill, who reported an encounter on a night drive through New Hampshire in September 1961, and it stood at the centre of the subject in the 1980s and 1990s. Many accounts, the Hills' among them, were filled in under hypnosis.",
  ["Abduction Phenomenon"], "The catalogues coded them as a close encounter of the fourth kind, which means an abduction.", None],
 ["uso", "Underwater objects", "sea", "Objects seen in the water, entering it or leaving it.",
  "Objects seen in the water, going into it or coming out of it. Something that only flew over the sea is not counted. At Shag Harbour in Canada on 4 October 1967 witnesses, police officers among them, saw lights come down into the water. A three-day search by navy divers found nothing, and the object was never officially identified.",
  [], "", pic("Shag Harbour Incident Park.jpg", "SnowyBadger", "CC BY-SA 4.0", "The park at Shag Harbour, Nova Scotia, that marks the 1967 report.")],
]
GROUPS = [["shape", "By shape"], ["near", "By how close it came"]]
W = "https://en.wikipedia.org/wiki/"
# other sources for facts that are not from the encyclopedia
MORE = {
 "disc": [["Kenneth Arnold UFO sighting, Wikipedia", W + "Kenneth_Arnold_UFO_sighting"]],
 "orb": [["DOW-UAP-D101, the report on the Gulf of Oman, war.gov", "https://war.gov/medialink/ufo/release_05/Aug_07/documents/DOW-UAP-D101_IIR_Unresolved-UAP-Report-Gulf-of-Oman_2021.pdf"]],
 "tri": [["History.com, on black triangles", "https://www.history.com/articles/black-triangle-ufos-facts"], ["Belgian UFO wave, Wikipedia", W + "Belgian_UFO_wave"]],
 "radar": [["Pentagon UFO videos, Wikipedia", W + "Pentagon_UFO_videos"]],
 "ce2": [["Futura, on the Valensole case", "https://www.futura-sciences.com/sciences/actualites/univers-5-histoires-extraordinaires-non-resolues-ovnis-cas-toujours-inexplique-valensole-102033/"]],
 "ce3": [["Lonnie Zamora incident, Wikipedia", W + "Lonnie_Zamora_incident"]],
 "taken": [["Barney and Betty Hill incident, Wikipedia", W + "Barney_and_Betty_Hill_incident"]],
 "uso": [["Shag Harbour UFO incident, Wikipedia", W + "Shag_Harbour_UFO_incident"]],
}
def add(counts):
    """One record for each type: key, name, group, hover line, text, sources, how chosen, picture, number of reports."""
    return [[k, n, g, h, t, [["The UFO Encyclopedia, 3rd edition, Jerome Clark, 2018: " + "; ".join(a), BOOK]] * bool(a) + MORE.get(k, []), how, p, counts["n"].get(k, 0) + counts["more"].get(k, 0)] for k, n, g, h, t, a, how, p in T]
