# -*- coding: utf-8 -*-
# About and Method text. %(...)s values are filled in by build.py from the data.
TITLE = "Natural Causes"
LEDE = "Who decides how a person died: the deaths nobody registers, the dead who are never named, the bodies nobody opens, the examiners who answer to the police, and the laboratories nobody checks. One story, told on the map."

ABOUT = """
<h2>About This Map</h2>

<p class="big">A killing is counted as a homicide only if a chain of offices does its work: someone registers the death, a doctor examines the body, an official rules on the cause of death, and a laboratory tests the evidence. This map shows how often each link fails, with the figures that governments, courts and the United Nations have published.</p>

<p>I built it for a reader who has never thought about what happens to a body after death. It is not about who commits murder or why. It is about how a death comes to be written down as natural, as an accident, or not written down at all.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides. Part 1 shows how many of the world's births and deaths are registered, how many deaths are given a cause of death, how many bodies are never named, and how few recorded killings end in a conviction. Part 2 counts the doctors who examine the dead and shows whom they answer to. Part 3 is about the person who signs the certificate. Part 4 is about forensic laboratories. Part 5 sets out proved cases, from five continents, of officials who falsified the record of a death. Part 6 puts the whole chain in one view.</p>

<p>It is shorter than the other story maps in this series, and it spends less time on how the system is organised. Most slides carry one finding and say what it means.</p>


<h3>How to Move Through It</h3>

<p>Press Play the story to run it in order, or pick any chapter from the list on the left. The buttons at the bottom of the screen go one slide forward or back, switch chapter, pause, and change the reading speed. Each chapter opens with a box holding a one-line recap of the chapter before and the new chapter's introduction. The box can be closed with its ×. When the story boxes are closed, the map and its lists can be explored freely.</p>

<p>Words with a dotted underline are defined when you hover over them. Slides marked <i>Regional Example</i> show a general failure at work in one country or one office. Slides that compare countries shade every country the source reports on, in the bands shown in the key. On those slides a country left clear has no published figure, and in this subject the absence of a figure is itself a finding.</p>


<h3>Reading Aloud</h3>

<p>The Read aloud button at the top reads the story from the chapter or slide on screen and moves on by itself. It uses the voices built into the browser, so the female and male voices differ from one device to another.</p>

<h3>The Layers in the List on the Left</h3>

<p>Five layers are on when the map opens: funeral directors, funeral halls and crematoria; police stations; prisons; forensic laboratories; and deaths in police encounters in the United States. While a slide is showing, only the layers that slide uses are drawn.</p>

<p>The small dots are %(mm_n)s incidents in which people died or went missing on a migration route, recorded by the Missing Migrants Project of the International Organization for Migration since 2014. Together they account for %(mm_tot)s people. A larger dot is a larger number of people. Hover or click on a dot for the date, the place, the number of people and how the project records that they died. The layer is switched off at the start, comes on for the slide on unidentified bodies, and can be switched on and off in the list on the left.</p>

<p>Three more layers work the same way. <b>Deaths in police encounters</b> is %(fe_n)s dots, one for each death that Fatal Encounters recorded in the United States from 2000 to 2021. It comes on for the slide on police killings. <b>Who rules on a death, by American state</b> shades each state by its system: a state medical examiner, county medical examiners, county coroners, or a mixture. It comes on for the slide on the coroner. <b>Forensic laboratories</b> is %(labs_all)s dots from three lists: the %(labs_n)s laboratories and crime scene units accredited by the ANSI National Accreditation Board, the %(enfsi_n)s members of the European Network of Forensic Science Institutes, and %(wdl_n)s laboratories in Wikidata. It comes on for the slides on outside inspection and untested evidence.</p>

<p>Five more layers are there to be paired with the others. <b>Homicide by area</b> shades counties, districts and regions with the latest homicide figure from the Homicide Worldwide map on this site. <b>Police stations</b> and <b>Prisons</b> are the worldwide building files used across the site. <b>Funeral directors, funeral halls and crematoria</b> and <b>Mortuaries and death examination offices</b> are what volunteers have mapped in OpenStreetMap and Wikidata. Switching on police stations, homicide and forensic laboratories together shows where there is much policing and killing and little examination. None of these layers measures how many officers a police force has. No worldwide file of police numbers by area could be downloaded for this build.</p>


<h3>The Diagram of Who Does What</h3>

<p>The story uses many job titles: registrar, coroner, medical examiner, forensic pathologist, laboratory analyst. The box under the basemap box at the top right holds a diagram that puts them in order, from the bodies that set the rules down to the people who handle each death, so it can stay open beside the slides. It closes with its own button. The order shown is the usual one, and it differs from country to country.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Each slide has a short note under its text saying what the map is showing at that moment and what has been left out. Shaded countries are either every country a source publishes a figure for, or only the countries a slide names. Labels on the map give a regional figure where no country figures are published. Ringed circles are the bodies a slide names. Diamonds mark the documented record a slide rests on.</p>

<p>The ringed circles in the list on the left are %(orgs)s bodies: international agencies, death examination offices, forensic laboratories, professional associations, and the inquiries, courts and researchers whose findings the story uses. A switch shows only the largest of them.</p>

<p>Being on this map says only that a body is part of the system that examines deaths, or of the record about it. Many of the bodies shown are the ones that found and published the failures described.</p>

<p>The map has no chapter on reforms or remedies. Its purpose is to show the system as it is.</p>
"""

METHOD = """
<h2>Method and Sources</h2>

<p class="big">Every figure in the story is taken from a named source, and the link is on the slide. Nothing is estimated by me. Where published figures disagree, as the three world figures for death registration do, the slide gives all of them.</p>

<p>Built on %(built)s.</p>


<h2>Which Sources I Checked on the Day, and Which I Did Not</h2>

<p>The country figures and the dot layer were downloaded from their publishers on the build date and every number quoted from them is counted from the files.</p>

<p>I opened and read the following on the build date: the World Health Organization's page on civil registration; the 2022 report of the UN Special Rapporteur on extrajudicial, summary or arbitrary executions; the 1974 opinion of the Attorney General of Montana; and Al Jazeera's November 2026 report on Mexico. For the Lancet study of police killings, the Philippine death certificates, the Shipman Inquiry, the forensic pathologist shortage and the American unidentified remains figures, I read the search results and extracts of the sources named on the slides, not every full text.</p>

<p>The remaining figures come from two fact compilations prepared earlier for this site, one on death registration and coroners and one on forensic laboratories, and from the site's own written section on coroners. Each recorded a link for every figure. Those links are the ones on the slides. I did not reopen them for this build. They cover the garbage code study, the pathologist count, the estimate that fewer than one death in three is given a cause of death, the conviction figures, the Maryland audit, the excited delirium figures, the California sheriff-coroner material, the American coroner system, Biomedical Tissue Services, the National Academy of Sciences and presidential council reports, the FBI hair review, the Massachusetts, Queensland, Randox and Motherisk cases, the South African backlog, the exoneration figures, the Mediterranean and Mexican figures up to 2021, and the Red Cross and UN disappearance figures. The FBI's own press release could not be opened on the build date.</p>

<p>A few connecting statements are general knowledge with no link: the populations of Zambia and the Philippines, that Harold Shipman used a painkiller and was caught after forging a will, that Mexico sent its army against drug cartels at the end of 2006, and that death certificates were altered in the Biomedical Tissue Services case.</p>


<h2>One Figure Is Arithmetic, Not a Measurement</h2>

<p>The story says that between 69 and 89 per cent of the world's deaths have no cause of death on record or one that cannot be used, and that this is roughly %(wlow)s to %(whigh)s million deaths a year. Nobody has measured this. It is worked out from two published figures: that fewer than one death in three is given a coded cause of death, and that 7 to 66 per cent of coded deaths in a twenty-country study carried a garbage code. One third multiplied by the share that is usable leaves 11 to 31 per cent of deaths with a usable entry, and so 69 to 89 per cent without. The twenty-country range is not weighted by population and is applied here to the whole world, which the study itself does not do. The number of deaths in a year, about %(wdeaths)s million, is the World Bank's crude death rate for the world in %(wyear)s multiplied by its world population for the same year. The UN Special Rapporteur, working from a different registration figure, put the share of deaths that may hide an unlawful killing at 30 per cent or more.</p>

<p>The diagram of positions is drawn from the roles described in the story's sources and from general knowledge of how death examination is organised. It has no single source.</p>


<h2>Country Figures</h2>

<p>Seven slides shade countries.</p>

<p><b>Deaths registered with a cause of death.</b> World Bank indicator SP.REG.DTHS.ZS, completeness of death registration with cause-of-death information, which the World Bank takes from the World Health Organization. The most recent year for each country is used, whatever its age, and hovering shows the year. %(cod_n)s countries on the map have a figure and %(cod_none)s do not. The regional and world figures for 2017 in the text are from the WHO Global Health Observatory series on completeness of cause-of-death data.</p>

<p><b>Births registered.</b> World Bank indicator SP.REG.BRTH.ZS, completeness of birth registration, most recent year. %(birth_n)s countries have a figure; in %(birth_low)s it is below 50 per cent.</p>

<p><b>Ill-defined cause of death.</b> WHO Global Health Observatory indicator WHS10_9, ill-defined causes in cause-of-death registration, most recent year, which for most countries is 2015. %(ill_n)s countries have a figure; in %(ill_high)s it is 20 per cent or more. This is a narrower measure than the garbage codes in the twenty-country study quoted on the same slide, which is why Japan and France show lower figures on the map than in the text.</p>

<p><b>Cremation.</b> The Cremation Society's table of international statistics for 2022, cremations as a share of deaths. %(crem_n)s countries on the map have a rate. Where the table gives an earlier year for a country, that year is used and hovering shows it. Hong Kong has a rate in the table but is not drawn separately on the map. The American projections are from the National Funeral Directors Association.</p>

<p><b>People killed by police.</b> No international body publishes this. The figures are from Wikipedia's list of countries with annual rates and counts for killings by law enforcement officers, read on 5 December 2026: %(pk_rows)s countries and territories, each with its own year between 2014 and 2025 and its own source, which the list cites. I did not open those sources. A rate is for every 10 million people. Hong Kong is in the list and is not drawn.</p>

<p><b>Corruption scores.</b> World Justice Project Rule of Law Index 2025, historical data file: sub-factor 2.3, police and military officials do not use public office for private gain, and sub-factor 8.5, the criminal system is free of corruption. Scores run from 0 to 1 and are shown multiplied by 100. %(wjp_n)s of the index's 143 countries are drawn. The scores come from household surveys and questionnaires to local lawyers and experts. They measure what people report and are not counts of proved cases. The executive-branch figure in the text is sub-factor 2.1.</p>

<p>The first four were downloaded from the publishers on 4 December 2026 and the corruption scores on 5 December. Territories that the map's country layer does not draw separately are not shaded.</p>


<h2>The Dot Layer</h2>

<p>The dots are the full incident file of the IOM Missing Migrants Project as downloaded on the build date: %(mm_n)s incidents from January 2014 to 1 December 2026. Two records with no coordinates are left out and nothing else is. Each dot is placed at the coordinates the project gives, which are often approximate, especially at sea. The number shown is the project's total of dead and missing for the incident. The project states that its figures are a minimum.</p>


<h2>The Added Layers</h2>

<p><b>Deaths in police encounters.</b> The full Fatal Encounters spreadsheet as downloaded on the build date: %(fe_n)s records from 2000 to 2021 with coordinates. Two records without coordinates are left out and nothing else is. The project stopped updating at the end of 2021. It counts every death during a police encounter, including pursuits, accidents and suicides, and it has not checked every record. Mapping Police Violence keeps a newer list, but it offers no file to download, so it is not used.</p>

<p><b>Who rules on a death, by American state.</b> The state-by-state list of the Centers for Disease Control and Prevention. Each state is put in one of four groups by the agency's own description, which is shown on hover. The agency also publishes the system for every county. Its website refused the download of that table, so the layer is by state and a state with a mixture is one colour throughout. The map does not show every death examination office: no public file lists all of them with a location.</p>

<p><b>Homicide by area.</b> Taken from the by-area files of the Homicide Worldwide map on this site: for each of %(hom_c)s countries, the finest level of area that map holds, %(hom_n)s areas in all, each with its latest figure. The sources are the national statistics offices and police forces listed on that map and shown on hover. Some publish counts and some publish rates, so each country keeps the shading bands that map gives it, and colours cannot be compared across borders. Where a European country has its own file, its areas in the Eurostat regional file are left out so they are not drawn twice. Area outlines were simplified to keep the file small. The layer is held in a separate file, death_investigation_areas.json, and is fetched only when the layer is switched on.</p>

<p><b>Police stations and prisons.</b> The building tile files already used by the site's other maps, read from their own address. They show buildings, not staff numbers.</p>

<p><b>Funeral trade and mortuaries.</b> OpenStreetMap, read on 5 December 2026 through the QLever planet service: everything tagged shop=funeral_directors (%(fun0)s), amenity=funeral_hall (%(fun1)s), amenity=crematorium (%(fun2)s) and amenity=mortuary (%(off0)s). Areas are placed at their centre. OpenStreetMap is drawn by volunteers and is far from complete outside Europe and North America.</p>

<p><b>Death examination offices.</b> No list of the world's coroners, medical examiners or forensic medicine institutes exists. The %(off1)s Wikidata dots are every entry with coordinates returned by a search for coroner, medical examiner, forensic medicine, legal medicine and morgue in English, Spanish, Portuguese, German, French and Russian. Nothing was removed, so some are historic mortuary buildings and some are sheriff's offices.</p>

<p><b>Forensic laboratories, the two added lists.</b> The member list on the website of the European Network of Forensic Science Institutes on 5 December 2026: %(enfsi_n)s institutes in %(enfsi_c)s countries were read from the page, which itself states 75 members in 41 countries. Each is placed at its city. Twelve whose entry names no city that could be matched were placed by hand at the city of their headquarters: those in Tirana, Cergy-Pontoise, Tbilisi, Vilnius, Malta, Krakow, Lisbon, Chisinau, Zurich, Kharkiv, Kyiv and Teddington. Membership is not accreditation. The %(wdl_n)s Wikidata entries come from a search for forensic laboratory, forensic institute and crime laboratory.</p>

<p><b>Untested evidence</b> is a slide and not a layer. End the Backlog publishes a count of untested rape kits on a separate page for each American state. Only a few of those pages could be opened from the build, so the states are not shaded. No country publishes its untested evidence by area.</p>

<p><b>Accredited forensic laboratories, the first list.</b> The public directory of the ANSI National Accreditation Board on the build date: every active accreditation for forensic testing or calibration and for forensic inspection, %(labs_n)s in all. American entries are placed at the centre of their postal code and the rest at their city. Six were placed by hand at the city centre because the address could not be matched: those in Tijuana, Puebla, Penang, Seoul, Casablanca and Muscat. This is one accrediting body among many. Those of Britain, Australia, the European countries and others are not included, and no single worldwide list exists.</p>

<p><b>Exonerations</b> are not mapped. The National Registry of Exonerations gives its case file only on request, and its website could not be reached from the build.</p>


<h2>The Cases in Part 5</h2>

<p>Each case in Part 5 rests on a court judgment, a public inquiry, a truth commission or a conviction, as reported by the source linked on the slide. I read search extracts and, where they opened, the pages themselves on the build date. Where a claim is an allegation and not a finding, the slide says who makes it: the planting of bone fragments in the Ayotzinapa case is the prosecutors' charge, and the hiding of bodies in Jalisco is the dismissed director's own statement. The 215 burials in Hinds County are the count in the coroner's records of all pauper burials since 2016; the slide does not say that all 215 families went unnotified. The cases were chosen to show each kind of official involved, and they are not a count of how often it happens. No such count exists.</p>


<h2>The Bodies and the Records</h2>

<p>The directory holds %(orgs)s bodies and %(recs)s documented records. Each entry states what its cited source says and no more. The positions of bodies are their headquarters cities as I know them and were not checked against a geocoder; the National Association of Medical Examiners and the National Registry of Exonerations are the two I am least sure of. A record is placed at the body that published it or the place it concerns. The records for the garbage code study, the Lancet birth registration review and the pathologist count are placed by me at a university or agency connected with them and those positions carry no meaning.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story currently covers</th><th>Depth</th></tr>
<tr><td><b>Registration of deaths</b><div class="mute">World and regional completeness; birth registration; ill-defined entries; unidentified bodies on migration routes, in Mexico and in the United States; the Red Cross and UN registers of the missing. Missing: unidentified bodies in every other country; mass graves; how registration works country by country; verbal autopsy; deaths in war.</div></td><td>Moderate</td></tr>
<tr><td><b>Outcomes of recorded killings</b><div class="mute">Convictions by region. Missing: the share of murders solved, country by country; conviction figures by country; killings recorded as suicide or accident outside the cases shown; femicide; deaths of children.</div></td><td>Thin</td></tr>
<tr><td><b>The examining workforce</b><div class="mute">Pathologists by continent; sub-Saharan Africa; the American autopsy rate; cremation rates. budgets of American coroner and medical examiner offices. Missing: what any other country spends on examining its dead; cremation rates for most countries, including India and China; any count of forensic pathologists by country, because none is published; autopsy rates for most of the world.</div></td><td>Thin</td></tr>
<tr><td><b>Independence from police</b><div class="mute">The UN finding; the Philippines; American police killings; Maryland; California. Killings by police for 65 countries from a volunteer-kept list; uncounted deaths in American prisons and jails; police custody deaths in India; Indigenous deaths in custody in Australia; American immigration detention. Missing: deaths in custody in Brazil, Russia, China and most other countries; any worldwide count of deaths in prison.</div></td><td>Moderate for the United States, thin elsewhere</td></tr>
<tr><td><b>Coroners and certifying doctors</b><div class="mute">The American coroner; funeral directors; the Shipman case; the body parts trade. Missing: coroner systems in the rest of the Commonwealth; hospital deaths; care home deaths.</div></td><td>Moderate</td></tr>
<tr><td><b>Forensic laboratories</b><div class="mute">American scientific reviews; hair comparison; cases in four countries; the South African backlog; exonerations; one accrediting body's laboratories and the European network's members; untested evidence in four countries. Missing: other accrediting bodies; untested evidence by state or district; fingerprint and DNA mixture errors; laboratories in Asia, Latin America and most of Europe; any worldwide count of analysts, which does not exist.</div></td><td>Moderate</td></tr>
<tr><td><b>Deliberate falsification</b><div class="mute">Twenty-one proved cases in twelve countries; survey scores for police and criminal justice corruption in 142 countries. Missing: any measure of corruption among coroners, medical examiners or laboratories, which no index covers; cases in China, the Gulf states and most of Africa and Asia, where no court or inquiry has published findings.</div></td><td>Examples only</td></tr>
</table>

<p>Most of the measured evidence is American, British, Australian or Canadian. That is where audits and public inquiries have been held and published. It does not show that these countries are worse than others. A country with no audit has no figures to put on a map.</p>
"""
