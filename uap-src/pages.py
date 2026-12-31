# -*- coding: utf-8 -*-
# Title, lede, About and Method text. %(...)s values are filled in by build.py.
TITLE = "Nothing to See Here"
LEDE = "The offices, laws, contractors and false stories that surround reports of unidentified objects in the sky and the sea: how small the effort to study them is, how recent, how much of it is kept secret, and who has been paid."
STORYDESC = "It starts with what people report and which governments study the reports. Later parts cover how the offices were built, what is kept secret, the false stories, and who has been paid."

ABOUT = """
<h2>About This Map</h2>

<p class="big">Every year thousands of people report something in the sky or the sea that they could not identify. Most of these turn out to be ordinary, and some are never explained. This map covers what governments have built around those reports: the offices that take them, the rules that keep them secret, the companies that have been paid, and the false stories that officials and promoters have spread. It is written for a reader who has never looked into the subject.</p>

<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides. Part 1 covers how common sightings are, a public database of %(uf_n)s sighting reports, the share that official programmes could not explain, the %(office_active)s countries with an office today, where reports come from, and the size of the offices. Part 2 goes back to the seven programmes that closed and follows the American restart from 2007 to 2022. Part 3 is about secrecy, from classified recordings and late reports to the 2023 disclosure act and the files released in 2026. Part 4 covers false stories, both those planted by the armed forces and those sold by promoters, and why most witnesses stay silent. Part 5 follows the money and the conflicts of interest. Part 6 puts the system in one view and shows the bodies with the most influence over it.</p>

<h3>How to Move Through It</h3>

<p>Press Play the story to run it in order, or pick any chapter from the list on the left. The buttons at the bottom of the screen go one slide forward or back, switch chapter, pause, and change the reading speed. Read aloud reads the story in a female or a male voice. Any box can be closed with its ×, and when the story is closed the map and its lists can be explored freely. Words with a dotted underline are defined when you hover over them. A slide marked <i>Regional Example</i> shows a general practice at work in one country.</p>

<h3>What Is on the Map</h3>

<p><b>The directory</b> has %(orgs)s bodies, each a ringed circle in its home city: government offices, closed programmes, defence and intelligence bodies, legislatures and advisers, science and aviation bodies, civilian report centres, companies and advocacy groups. Being on the map says only that a body is part of the subject or of the record about it.</p>

<p><b>The circles</b> are %(uf_map)s sighting reports from UFOSINT, a public database that merges several catalogues. Wide views add up the reports in each small square. Zoom in to separate them, then click a circle to read its reports. They are what people said they saw and have not been verified for this map.</p>

<p><b>Accounts from before 1900</b> are a separate set of %(pre_n)s historical entries, from about 8000 BCE to 1897. The set is off when the map opens and can be ticked in the On the map box. Each entry gives a possible ordinary explanation and a rating of its source.</p>

<p><b>The shaded countries</b> show where a government office exists, where one was closed, and who runs or ran the work.</p>

<p><b>The diamonds</b> are %(recs)s documented records, such as a panel's report, a regulation, a law or an official count, each placed where it was made.</p>

<p><b>The diagram</b> charts the path from a sighting to what the public is told and follows the slides while the story plays. It can be opened from the list on the left, where the Index also lists every body and record in alphabetical order.</p>
"""

METHOD = """
<h2>What the Map Shows</h2>

<p>The map has four layers: the story, the diagram that follows it, the directory of bodies, and the circles for public reports. Documented records appear inside the story as evidence and can be opened on their own. The map was built on %(built)s.</p>

<h2>What the Map Does Not Claim</h2>

<p>The map makes no claim about what any unexplained object is. It reports what official programmes counted as unexplained, using their own terms. It also makes no claim that a government or company holds recovered material. Where a person has alleged that, the slide presents it as an allegation and gives the official reply.</p>

<h2>How Slides Are Sourced</h2>

<p>Every slide names one source, linked beneath it, and each chapter lists all of its sources. They were read on 30 December 2026.</p>

<p><b>Official publications used directly:</b> the Sky Canada Project report of the Office of the Chief Science Advisor of Canada (June 2025), which supplies the Canadian survey, the staff and case counts for France, and the comparison of countries; a yearly report of the Argentine Air Force's Aerospace Identification Centre; and the United Kingdom National Archives' account of the closing of the defence ministry's desk.</p>

<p><b>The Pentagon office's report for fiscal year 2025</b> is cited through three press accounts of it (The Black Vault, MeriTalk and The Debrief), which were read in place of the report itself. The figures of 319 new reports, 114 resolved, 370 cases resolved in all, 238 resolved as satellites, 191 archived, 9 kept for analysis, 1,870 held, 50 drone reports near nuclear sites and 262 submissions come from those accounts.</p>

<p><b>The Wall Street Journal article of June 2025</b> on stories planted by the armed forces could not be opened. The slides rest on summaries of it by Semafor, Futurism and Fox television stations. The findings they describe had not been published by the Pentagon office, so this part of the story is press reporting about an unpublished official finding.</p>

<p><b>Facts cited to Wikipedia articles</b>, which in turn cite the original documents: Project Blue Book and its counts and regulations; the Robertson Panel; the 2007 programme and its funding; the Pentagon office's history and directors; the 2023 records law; the Navy videos; the Roswell reports of 1994 and 1997; the U-2 figure, which Wikipedia attributes to the Central Intelligence Agency's history of the aircraft; Institute 22; Project Condign; the events of February 2023; the drone figures for 2024; Jaime Maussan and the Nazca figures; Luis Elizondo; To The Stars; Skinwalker Ranch; David Grusch's claims; the cost and size of the National UFO Reporting Center; the Mutual UFO Network; and the address to the United Nations in 1978, which the article on Eric Gairy marks as needing a citation.</p>

<p><b>Statements from general knowledge</b>, with no separate link: that the United Nations has 193 member states, and agencies for aviation, shipping and weather; the populations of Canada and France; that the General Assembly's decision of December 1978 invited states to coordinate research; that the 2023 bill was modelled on the law that opened the Kennedy assassination records; that the Navy videos were filmed off California and off the Atlantic coast; and that most advanced military work in the United States is done by private contractors.</p>

<h2>The Country Shading</h2>

<p>The two country maps were compiled for this map from the sources above. They cover %(office_n)s countries. A country is shaded only where a source makes a clear statement about it.</p>
<ul>
<li><b>Active office (%(office_active)s):</b> the United States, France, Chile and Uruguay (Sky Canada report and Wikipedia); Argentina (the centre's own yearly reports); Peru (a 2013 news agency report that the department was revived; its present activity was not confirmed); China (the Sky Canada report, which says a task force of the armed forces operates; China publishes nothing about it).</li>
<li><b>Reports accepted, no office that publishes findings (%(office_part)s):</b> Japan, Italy and New Zealand (Sky Canada report).</li>
<li><b>Closed (%(office_closed)s):</b> the United Kingdom, Australia, Canada, the Soviet Union (shown as Russia), Brazil and Sweden.</li>
<li><b>No official body, by an official statement (2):</b> Germany and Mexico (Sky Canada report).</li>
</ul>
<p>Every other country is left clear. Those countries were not found in these sources and may still have an office. Some are known to have opened military files in the past. The figure of seven active offices counts only the ones these sources name.</p>

<h2>The Circles</h2>

<p>The circles are the public database of UFOSINT, release 0.17, which merges four compilations: UFOCAT (320,412 entries), UPDB (296,956), UFO-search (54,751) and Capella (30,453). Those in turn carry reports from the National UFO Reporting Center, the Mutual UFO Network, Project Blue Book, other civilian groups, and files released by the British, Canadian and Brazilian governments. The database has %(uf_n)s entries dated from the year 19 to 2023, and %(uf_map)s have a position. The other 208,727 are counted in the total and cannot be drawn. About 200,000 of the mapped entries were placed by UFOSINT from the name of the town, so they mark the town and not the spot. No entry was left out, except that the names of witnesses are not carried.</p>

<p><b>Repeats.</b> The same report can be listed by several compilations, and UFOSINT does not merge them. Reports from the National UFO Reporting Center, for example, appear under both UFOCAT and UPDB. The story therefore also gives a second count that allows one report for each day and each square of a tenth of a degree. That leaves about 323,000. It removes most repeats, and also some genuine separate reports from large cities on the same day. About 23,000 mapped entries without a full date are outside this count.</p>

<p><b>Countries.</b> UFOSINT leaves the country blank for about half of its entries, so each mapped entry was given a country here from its coordinates. About 7,300 fall at sea or outside the outlines used and are in no country's total. The share of entries from government files counts those labelled as Blue Book or as released British, Canadian or Brazilian files, 23,895 in all. Entries from UFOCAT often carry no such label, so the true share may be higher.</p>

<p>The reports are unverified, and the catalogues cover the English-speaking world far better than the rest. A circle shows only that a report exists.</p>

<h2>Accounts From Before 1900</h2>

<p>These %(pre_n)s entries were compiled from chronicles, newspapers and later retellings. Many are religious or legendary texts read afterwards as sightings. Each one has a possible ordinary explanation, a rating of how likely that explanation is, and a rating of how well the account is documented. The ratings are judgements. The story does not rely on these entries.</p>

<h2>The Directory and the Bodies With the Most Weight</h2>

<p>Each body is placed in its headquarters city and is accurate to the city, not the building. Where several share a city they are set a short distance apart so that each can be selected. Website addresses and coordinates were written from general knowledge and were not each checked. The link for the Disclosure Foundation goes to the news report that names it.</p>

<p>The %(top)s bodies of the closing slide were chosen by formal position: the active offices, the bodies that hold the sensors and files, the legislature and adviser with the largest role, the one world body to have taken up the subject, the two closed programmes with the largest public archives in the story, its two largest civilian centres, and the two companies through which public money and former officials passed. The selection is a judgement. It leans toward the United States, where most of the published record is.</p>

<h2>What Is Covered and What Is Missing</h2>

<table>
<tr><td><b>Reports and counts</b><div class="mute">One Canadian survey, one merged database of reports, and the official counts of the United States, France, Uruguay and the Soviet Union. Missing: counts for China, Chile, Argentina and Peru; the Mutual UFO Network's full database, which is not public; sightings after 2023; systematic collection of reports in Africa, the Middle East and most of Asia.</div></td></tr>
<tr><td><b>Offices</b><div class="mute">%(office_n)s countries. Missing: a full survey of every government; the present state of Peru's office; file releases by Spain, Denmark, Ireland, New Zealand and others, which are widely reported and were not checked here.</div></td></tr>
<tr><td><b>Secrecy and law</b><div class="mute">United States law and practice, and one British study. Missing: the secrecy rules of other countries, and the contents of the 2026 file releases, which are described here from press reports.</div></td></tr>
<tr><td><b>False stories</b><div class="mute">Cases from the United States armed forces and from promoters in Mexico and the United States. Missing: Soviet and other state uses of the subject as cover; a count of how many well-known cases have been traced to secret aircraft.</div></td></tr>
<tr><td><b>Money</b><div class="mute">One contract, one company, one town's tourism. Missing: the Pentagon office's budget, which is classified; campaign contributions to the legislators who opposed the 2023 bill, for which no checked source was found; spending by other governments; the income of television and publishing from the subject.</div></td></tr>
<tr><td><b>The sea</b><div class="mute">Two figures. Almost nothing is published about objects detected under water.</div></td></tr>
</table>

<p>Most of the measured examples are from the United States, because that is where most of the laws, hearings and reports found for this map were published.</p>
"""
