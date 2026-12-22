# Brief: patterns behind the scenes of today's hate violence

You are researching "pattern layers" for a public world map of hate violence (hate crimes, racist and religious attacks, lynchings, police killings, massacres, genocide). The map already shows the events. A pattern layer shows one recurring structure behind the events, across countries or over time: who organises, funds, inspires, shelters or protects the people who commit hate violence, how they connect, and what might grow next. It should get readers investigating the big picture, but everything in it must be true and sourced. No unverified conspiracy theory is presented as fact; where a popular theory exists (for example "ODESSA", "a Fourth Reich"), say exactly what records confirm and what they do not.

## Hard rules
1. Never invent anything. Every fact must come from a source you opened (WebFetch). If you cannot open a source, do not cite it.
2. Three levels, never blurred:
   - **Confirmed**: court rulings and indictments, official inquiries and government reports, terrorist designations, declassified records, peer-reviewed research, or two independent reputable news outlets.
   - **One author's claim**: something only one book, memoir, witness or outlet says. Only in `claims_per_author`, worded "[Author] says ...".
   - **Unproven**: suspected, argued or disputed. Only in `uncertain`, in plain words, naming who disputes it.
3. Where a person or group denies or was acquitted, say so and cite it. Name private individuals only when they were convicted, charged, designated, or are public figures; otherwise describe them by role.
4. Never link to or quote a terrorist manifesto, recruitment material or extremist site. Describe them from court records, inquiries or research.
5. Plain, short English for a novice. Figures, names, dates and mechanisms, not adjectives. Quotes under 15 words, at most one per source. Use "they" or neutral wording for generic actors, not "he".
6. Also write `hook`: one short, true question or line that invites curiosity (no exaggeration), e.g. "Why did a German prince's plot to storm the Bundestag have a former judge and soldiers in it?"
7. Do not use the words "brief", "I", or "sources opened" in any text field.

## Search budget
At most 20 web searches. Prefer WebFetch on pages you know or find linked (court and government pages, inquiry reports, designation notices, Wikipedia pages to reach their cited primary sources, reputable outlets, research centres such as ISD, GNET, CTC West Point, Hope not Hate, and official statistics). Write your output file early and update it as you go, so work is not lost if you are stopped.

## Output
Write a JSON object `{"patterns": [...], "dropped": [{"idea": ..., "why": ...}]}` to the file path you are given. Each pattern:

```
{
 "id": "kebab-case",
 "title": "short plain title (under 60 characters)",
 "hook": "one true, curious line",
 "kind": "network | chain | infiltration | funding | haven | wave | risk",
 "summary": "one to three paragraphs: the structure, with key figures, names and dates",
 "countries": [ {"iso3": "DEU", "role": "short role label", "note": "one or two sentences: this country's part, with figures and dates, naming the source"} ],
 "places": [ {"name": "place or event", "lat": 0, "lon": 0, "year": 2019, "note": "one sentence", "source_url": "https://..."} ],
 "links": [ {"from": "who", "from_city": "city or null", "from_iso3": "USA", "to": "who", "to_city": "city or null", "to_iso3": "NZL", "label": "what flowed or happened (under 60 characters)", "years": "2011-2019", "a": [lng, lat], "b": [lng, lat]} ],
 "timeline": [ {"year": 2011, "event": "one sentence", "source_url": "https://..."} ],
 "confirmed_by": [ {"title": "source title, publisher, year", "url": "https://..."} ],
 "claims_per_author": [ {"author": "...", "work": "...", "claim": "... says ...", "status": "what records confirm or contradict"} ],
 "uncertain": [ "plain sentence on what is unproven or disputed, and who disputes it" ]
}
```
- At most 4 distinct `role` labels per pattern; detail goes in `note`.
- `a`, `b` are [longitude, latitude] of the cities (country centre if no city; then city null). `places` are points for specific events or sites (attacks, trials, headquarters), each with its own opened source.
- Aim for depth: 5 to 25 countries per pattern where the record supports it, 8 to 20 timeline events, every source listed.
