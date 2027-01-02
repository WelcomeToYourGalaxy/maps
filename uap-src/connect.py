# -*- coding: utf-8 -*-
"""Connections between entries: who paid for, founded, worked for or investigated whom.
One line each: from | kind | to | sentence | where the source is listed (entry:number in its sources).
Kinds: f paid for, s started, w worked for or led, i investigated, d other dealings."""
KINDS = [["f", "Money"], ["s", "Founding"], ["w", "Work"], ["i", "Investigation"], ["d", "Other dealings"]]
L = """
p_bigelow|f|nids|Robert Bigelow paid for the National Institute for Discovery Science from 1995 to 2004.|nids:0
p_bigelow|f|skinwalker|Robert Bigelow bought the ranch in 1996 and sent scientists to live there.|skinwalker:0
nids|i|skinwalker|The institute's scientists watched the ranch for several years.|nids:1
p_bigelow|s|baass|Robert Bigelow created the company at the end of 2007.|baass:0
dia|f|baass|The Defense Intelligence Agency gave the company the contract for its aerospace threat programme.|baass:0
dia|f|aawsap|The programme was paid for and run through the Defense Intelligence Agency.|aawsap:0
baass|w|aawsap|The company did most of the programme's work.|aawsap:0
baass|f|mufon|The company paid MUFON about 336,000 dollars for access to its cases.|baass:1
baass|i|skinwalker|The company sent investigators to the ranch with the Pentagon's money.|baass:0
p_reid|f|aawsap|Senator Harry Reid got 22 million dollars for the programme in 2007, with two other senators.|aawsap:0
p_bigelow|d|p_reid|Robert Bigelow was a friend and donor of Harry Reid and urged the senator to set up the programme.|p_reid:0
p_puthoff|w|nids|Hal Puthoff joined the institute in 1995.|p_puthoff:1
p_puthoff|w|baass|Hal Puthoff worked for the company that did the Pentagon's study from 2008.|p_puthoff:1
p_puthoff|s|tts|Hal Puthoff co-founded the company in 2017.|p_puthoff:1
p_delonge|s|tts|Tom DeLonge founded the company in 2017.|tts:0
p_elizondo|w|tts|Luis Elizondo worked for the company from 2017 to the end of 2020.|tts:0
p_mellon|w|tts|Christopher Mellon was a paid adviser to the company until 2020.|p_mellon:0
p_elizondo|d|aawsap|Luis Elizondo says that they ran the later part of this work. The Pentagon has given conflicting accounts.|p_elizondo:0
p_mellon|w|disclosure|Christopher Mellon chairs the foundation.|disclosure:1
p_stratton|w|aawsap|Jay Stratton worked on the programme.|p_stratton:1
p_stratton|w|uaptf|Jay Stratton directed the task force from 2020.|p_stratton:1
p_stratton|w|radiance|Jay Stratton moved to the contractor in 2022.|radiance:1
uaptf|d|aoimsg|The Pentagon group took over the task force's resources in November 2021.|uaptf:0
aoimsg|d|aaro|The group was renamed and given wider duties as AARO in July 2022.|aoimsg:0
p_kirkpatrick|w|aaro|Sean Kirkpatrick was the office's first director, from July 2022 to the end of 2023.|p_kirkpatrick:0
p_kirkpatrick|w|dia|Sean Kirkpatrick worked for the Defense Intelligence Agency before opening AARO.|p_kirkpatrick:0
congress|s|aaro|Congress created the office by law.|sasc:0
p_gillibrand|s|aaro|Kirsten Gillibrand's amendment of 2021 led to the office.|sasc:0
p_gillibrand|f|aaro|Kirsten Gillibrand pressed for the office to be fully funded.|p_gillibrand:1
p_gillibrand|w|sasc|Kirsten Gillibrand has chaired AARO's public hearings on this committee.|p_gillibrand:0
aaro|i|konablue|AARO found the proposal while checking claims of hidden crash programmes, and it was released in April 2024.|konablue:0
aaro|i|yankee|AARO came across the practice while looking for where claims of hidden craft began.|yankee:2
usaf|w|yankee|Air Force officers gave recruits false briefings about recovered craft.|yankee:0
dhs|s|konablue|The department's science office drew up the proposal in 2011, and its deputy secretary turned it down.|dhs:1
dhs|d|aawsap|The proposal was meant to carry on the Pentagon programme's work.|konablue:0
p_grusch|w|nro|David Grusch represented the satellite agency on the UAP task force from 2019 to 2021.|nro:0
p_grusch|w|nga|David Grusch worked for the mapping agency before going public in 2023.|nga:0
p_grusch|w|uaptf|David Grusch sat on the task force for the satellite agency.|p_grusch:1
p_burlison|w|p_grusch|Eric Burlison hired David Grusch as an adviser.|p_grusch:2
p_burlison|i|mitre|Eric Burlison asked in May 2026 for any UAP records back to 1930.|mitre:0
p_burlison|i|northrop|Eric Burlison named the company in a request for UAP records in May 2026.|northrop:0
p_burlison|i|rtx|Eric Burlison named the company in a request for UAP records in May 2026.|rtx:0
p_burlison|i|battelle|Eric Burlison named the institute in a request for UAP records in May 2026.|battelle:0
p_burlison|w|skywatcher|Eric Burlison hired the company's founder, Jake Barber, as an adviser in December 2026.|skywatcher:1
p_coulthart|w|newsnation|Ross Coulthart joined the channel in November 2023 and presents its UAP programme.|p_coulthart:2
newsnation|d|p_grusch|The channel showed David Grusch's first television interview in June 2023.|p_coulthart:1
p_coulthart|w|nhir|Ross Coulthart has been the institute's head of projects.|nhir:0
p_kean|d|p_grusch|Leslie Kean co-wrote the article that first published David Grusch's claims in June 2023.|p_kean:0
p_kean|w|cfi2002|Leslie Kean led the coalition from 2002.|p_kean:0
p_kean|d|aawsap|Leslie Kean co-wrote the newspaper article that revealed the programme in December 2017.|aawsap:0
p_kean|d|cometa|Leslie Kean wrote about the French report for the Boston Globe.|p_kean:0
lockheed|f|p_rogers|Lockheed Martin was the largest defence contributor to Mike Rogers in 2021 and 2022, at 60,750 dollars. The report doesn't show that it changed a vote.|lockheed:1
p_rogers|d|congress|Mike Rogers is named in reporting as an opponent of the 2023 Disclosure Act. Rogers has criticised it in public.|p_rogers:0
p_turner|w|hpsci|Mike Turner chaired the committee when the 2023 Disclosure Act was cut back.|p_turner:0
p_schumer|d|p_rounds|Chuck Schumer and Mike Rounds introduced the Disclosure Act together in July 2023.|p_schumer:0
p_luna|w|taskforce|Anna Paulina Luna chairs the task force.|taskforce:0
taskforce|d|p_knapp|The task force heard George Knapp as a witness in September 2025.|p_knapp:1
p_graves|s|asa|Ryan Graves co-founded the group in 2023.|asa:0
p_loeb|s|galileo|Avi Loeb co-founded the project in July 2021.|galileo:0
p_loeb|s|uapsac|Avi Loeb announced the council in June 2026 and leads it.|uapsac:0
p_nolan|w|uapsac|Garry Nolan is a member of the council.|p_nolan:1
p_nolan|s|sol|Garry Nolan co-founded the foundation in 2023.|sol:1
p_nolan|d|p_vallee|Garry Nolan and Jacques Vallée analysed metal said to come from UFO cases and published on it together.|p_nolan:2
p_sheehan|s|npi|Daniel Sheehan founded the institute.|npi:0
p_sheehan|w|p_elizondo|Daniel Sheehan represented Luis Elizondo in a complaint against the Pentagon.|p_sheehan:0
p_sheehan|w|cseti|Daniel Sheehan advised the Disclosure Project.|p_sheehan:0
p_greer|s|cseti|Steven Greer founded both bodies, in 1990 and 1993.|cseti:0
p_knapp|d|p_lazar|George Knapp put Bob Lazar on the air in 1989.|p_lazar:1
p_lazar|d|area51|Bob Lazar claimed to have worked near the base on alien craft. No employer or university has confirmed it.|p_lazar:1
p_lazar|d|nvhwy|The road was renamed after Bob Lazar's story drew visitors.|nvhwy:0
p_corbell|d|p_lazar|Jeremy Corbell made the documentary of 2018 about Bob Lazar.|p_corbell:0
p_knapp|s|weapon|George Knapp hosts the podcast with Jeremy Corbell.|weapon:0
p_corbell|s|weapon|Jeremy Corbell hosts the podcast with George Knapp.|weapon:0
p_knapp|w|c2c|George Knapp often presents the programme at weekends.|c2c:0
p_knapp|d|skinwalker|George Knapp co-wrote the book that made the ranch known, in 2005.|p_knapp:2
p_bell|s|c2c|Art Bell began the programme and presented it through the 1990s.|c2c:0
p_noory|w|c2c|George Noory has been the main host since 2003.|p_noory:0
p_howe|w|c2c|Linda Moulton Howe reported for the programme for years.|p_howe:0
p_west|s|metabunk|Mick West opened the forum.|p_west:1
p_west|i|p_corbell|Mick West offered ordinary explanations for military films that Jeremy Corbell published.|p_corbell:2
p_elizondo|w|ageof|Luis Elizondo narrates the film.|ageof:0
p_graves|d|ageof|Ryan Graves is interviewed in the film.|ageof:0
p_stratton|d|ageof|Jay Stratton is interviewed in the film.|ageof:0
p_puthoff|d|ageof|Hal Puthoff is interviewed in the film.|ageof:0
history|f|skinwalker|The channel broadcasts a long-running series filmed at the ranch.|skinwalker:0
p_tsoukalos|w|history|Giorgio Tsoukalos has been the face of the channel's Ancient Aliens from the start.|p_tsoukalos:0
p_daniken|d|history|The channel's Ancient Aliens rests on ideas that Erich von Däniken made popular.|history:0
p_daniken|s|mysterypark|Erich von Däniken opened the park in May 2003.|mysterypark:0
aas|d|p_daniken|The society was started in 1973 for Erich von Däniken's readers.|aas:0
p_tsoukalos|d|aas|Giorgio Tsoukalos carried on the society's American side in a magazine.|aas:2
afosi|w|p_doty|Richard Doty was an agent of the office at Kirtland in the early 1980s.|p_doty:0
afosi|d|bennewitz|The office's agents fed Paul Bennewitz false information.|bennewitz:0
p_doty|d|bennewitz|Richard Doty has described feeding Paul Bennewitz forged papers.|bennewitz:0
p_moore|d|bennewitz|William Moore admitted in 1989 to helping with the operation.|bennewitz:0
p_moore|d|p_doty|William Moore passed information to Richard Doty about other researchers.|p_moore:0
p_moore|d|mufon|William Moore told the network's 1989 conference about the arrangement.|p_moore:0
p_doty|d|p_howe|Richard Doty showed Linda Moulton Howe false papers about crashed craft in 1983.|p_howe:0
cia|s|robertson|The agency convened the panel in January 1953.|cia:0
robertson|i|bluebook|The panel reviewed the Air Force's best cases and advised that interest be played down.|robertson:0
p_hynek|w|robertson|J. Allen Hynek attended the panel.|robertson:0
p_hynek|w|bluebook|J. Allen Hynek was scientific consultant to all three Air Force projects.|bluebook:1
p_ruppelt|w|bluebook|Edward Ruppelt led the project from 1951 to 1953.|p_ruppelt:0
usaf|f|bluebook|The Air Force ran and paid for the projects.|bluebook:0
battelle|i|bluebook|Battelle turned about 3,200 of the project's cases into statistics.|bluebook:0
usaf|f|stork|The Air Force commissioned the study.|stork:1
battelle|w|stork|Battelle carried out the study.|stork:1
usaf|f|condon|The Air Force paid for the university study of 1966 to 1968.|condon:0
condon|i|bluebook|The study's negative verdict led the Air Force to close the project in 1969.|condon:0
nicap|d|condon|NICAP gave the study cases and broke with it in April 1968.|condon:0
p_mcdonald|i|condon|James McDonald studied the committee's work and attacked its conclusions.|p_mcdonald:0
p_hynek|s|cufos|J. Allen Hynek founded the centre in 1973.|cufos:0
p_clark|w|cufos|Jerome Clark edited the centre's journal.|p_clark:0
p_clark|w|fate|Jerome Clark was an editor of the magazine.|p_clark:0
p_arnold|d|fate|Kenneth Arnold wrote the cover story of the first issue in 1948.|fate:0
p_keyhoe|w|nicap|Donald Keyhoe led the group from 1957 to 1969.|nicap:0
p_hall|w|nicap|Richard Hall ran its daily work from 1958 to 1969.|p_hall:0
p_hall|w|mufon|Richard Hall edited the network's journal.|p_hall:0
p_hall|w|fufor|Richard Hall was a director and later led the fund.|p_hall:0
p_maccabee|s|fufor|Bruce Maccabee helped to found the fund in 1979.|fufor:0
apro|d|mufon|Members in the Midwest left APRO in 1969 to start what became MUFON.|apro:0
p_mcdonald|w|apro|James McDonald was a scientific consultant to the group.|apro:0
nufohrc|d|nicap|The records centre holds NICAP's files.|nufohrc:0
nufohrc|d|apro|The records centre holds APRO's files.|nufohrc:0
nufohrc|d|cufos|The records centre holds the files of the Center for UFO Studies.|nufohrc:0
csila|d|nicap|The group's files went to NICAP.|csila:0
csinz|d|nicap|Most of the group's papers went to NICAP.|csinz:0
crifo|w|nicap|Its founder, Leonard Stringfield, later advised NICAP.|crifo:1
aprg|s|nuforc|The group's founder, Robert Gribble, opened the reporting centre in 1974.|aprg:0
mufon|d|scu|The coalition grew out of people who met through MUFON.|scu:2
mufonces|w|mufon|The German society worked as MUFON's Central European section.|mufonces:1
mufonmaroc|w|mufon|This is the network's Moroccan chapter.|mufonmaroc:0
p_klass|s|csi|Philip Klass helped to found the committee and led its UFO work.|p_klass:0
p_rock|f|mackinst|Laurance Rockefeller gave money to John Mack's research on abduction accounts from 1993.|mackinst:1
p_randles|w|bufora|Jenny Randles was director of investigations from 1982 to 1994.|p_randles:0
p_randles|s|asap|Jenny Randles was among the five founders in 1981.|asap:0
luforo|s|bufora|The London group joined with others to form the association in the early 1960s.|luforo:0
yufos|s|ufomaguk|The society's members published the magazine.|yufos:1
fsr|d|contactint|Brinsley Le Poer Trench edited the magazine before founding the society.|contactint:0
p_moseley|s|saucernews|James Moseley helped to start the magazine in 1954.|saucernews:0
p_barker|f|saucernews|Gray Barker bought the magazine in 1968.|saucernews:0
p_moseley|w|nufoc|James Moseley ran the conference for decades.|p_moseley:0
p_barker|w|ifsb|Gray Barker was a member of the bureau and made a book out of its closing.|ifsb:1
p_moseley|d|p_adamski|James Moseley exposed George Adamski's claims, and also sent Adamski a forged official letter in 1957.|p_moseley:0
p_barker|d|p_moseley|Gray Barker and James Moseley forged the State Department letter together.|p_barker:0
p_adamski|s|igap|George Adamski asked readers in other countries to form the groups.|igap:1
gaf|d|p_adamski|The foundation carries on George Adamski's teaching.|gaf:0
giantrock|d|p_adamski|George Adamski attended in 1955.|giantrock:0
p_vorilhon|s|rael|Claude Vorilhon founded the movement in 1974.|rael:1
p_gevaerd|s|revufo|Ademar José Gevaerd founded the magazine and edited it until their death in 2022.|revufo:0
p_gevaerd|s|cbpdv|Ademar José Gevaerd built up the centre.|cbpdv:0
p_pinotti|w|cun|Roberto Pinotti leads the centre.|cun:0
cun|d|cisu|Sceptical members left in 1985 to start CISU.|cun:0
sobeps|d|cobeps|Investigators carried on under the new name when SOBEPS closed in 2007.|cobeps:0
belaf|w|sobeps|The air force worked with the civilian group on the wave of reports.|belaf:0
geipan|w|uapcheck|The founder of UAP Check, Michaël Vaillant, worked with the French office for three decades.|uapcheck:1
sigma2|w|geipan|Several of the society's experts sit on the panel that advises the office.|sigma2:0
frassem|i|geipan|The head of the office spoke at the assembly's conference in June 2026.|frassem:0
p_hamada|w|japleague|Yasukazu Hamada chairs the lawmakers' group.|japleague:0
japleague|d|jmod|The lawmakers asked for a dedicated government body in March 2026.|jmod:0
denmark|d|sufoi|The air force left the work to the volunteer group after 2002.|denmark:0
p_hind|s|afrinews|Cynthia Hind started the magazine and edited it until their death in 2000.|afrinews:2
p_salatun|s|lapan|Jacob Salatun helped to found the space agency, which then collected reports.|p_salatun:0
p_salatun|s|sufoiid|Jacob Salatun led the study group.|sufoiid:1
p_gairy|d|un|Eric Gairy asked the United Nations to research the subject in 1977 and 1978.|p_gairy:1
p_hynek|d|un|J. Allen Hynek came to the 1978 meeting with Grenada's prime minister.|p_gairy:1
p_vallee|d|un|Jacques Vallée came to the 1978 meeting with Grenada's prime minister.|p_gairy:1
p_vallee|d|p_hynek|Jacques Vallée worked with J. Allen Hynek on UFOs for years.|p_vallee:0
p_hellyer|d|stpaul|Paul Hellyer opened the landing pad as defence minister in June 1967.|stpaul:0
p_maussan|d|mexcong|Jaime Maussan showed supposed alien bodies to the chamber in September 2023.|mexcong:0
sedena|d|p_maussan|The defence ministry gave Jaime Maussan the Campeche film in 2004.|sedena:0
xppac|d|prg|Stephen Bassett was behind both.|xppac:1
ipri|s|rahma|The contact movement grew out of the institute.|rahma:0
p_benitez|d|rahma|J. J. Benítez wrote about the group's claims and made it famous.|rahma:0
vision|s|cefora|The group helped to found the campaign in 2009.|vision:0
unifa|s|cefora|The group's founder helped to set up the campaign.|unifa:1
kosmo|s|stalker|The group began in 2003 as a branch of the network.|stalker:0
dia|i|iran76|The agency received the American officer's account and rated it an outstanding case.|iran76:0
eridani|d|ummo|The society's president, José Luis Jordán Peña, later claimed to have written the letters.|ummo:0
ceimadrid|d|eridani|Members left Eridani in 1971 to form it.|ceimadrid:0
ceimadrid|w|cei|It was the Madrid branch of the Barcelona centre.|ceimadrid:0
cuco|s|anomalia|The foundation grew out of the journal's circle and took the journal over in 1998.|cuco:0
malmo|d|duist|Karl Veit of DUIST lectured in Malmö in the month that the society was formed.|malmo:0
malmo|w|ufosverige|The society joined the national organisation in 2010.|malmo:0
p_michel|w|ouranos|Aimé Michel worked with the commission.|ouranos:0
cleveland|d|uapa|The agency's founder also belonged to the Cleveland project.|uapa:1
whitestar|d|ashtar|The group published messages said to come from the Ashtar Command.|whitestar:0
csaaa|s|kpufo|Its Plzeň branch became KPUFO.|csaaa:0
beta|w|iun|BETA-UFO is one of the network's 28 groups.|iun:0
""".strip().splitlines()
def links(E):
    by = {q["k"]: q for q in E}; out = []
    for l in L:
        a, kind, b, say, src = l.split("|")
        if not say: continue
        e, n = src.split(":"); s = by[e]["src"][int(n)]; assert a in by and b in by and a != b and kind in "fswid", l
        out.append([a, b, kind, say, s[0], s[1]])
    assert len({(o[0], o[1], o[2]) for o in out}) == len(out)
    return out
