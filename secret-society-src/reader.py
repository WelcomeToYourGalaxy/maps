"""Reader-facing wording for the coverage notes.

The notes in coverage.json are working notes: they record when an item was looked
into, which ruling decided it and what was read. The page describes the map, not how
it was made, so the About page shows each note through plain(), which keeps what the
note says about the case and drops the record of the work. The working notes stay in
the data file for whoever works on the lists next.
"""
import re

_DATE = r'(?:on )?\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) 2026'

# Whole sentences that only record the work.
_DROP = [
    r'Closed under settled ruling \d+, not open\.',
    r'[^.]*\bOCRed\b[^.]*\.',
    r'[^.]*\bread in full\b[^.:]*[.:]',
    r'The CJIP\'s Taiwan section instead produced[^.]*\.',
    r'Not reachable by further research\.',
    r'Researched(?: and)? ' + _DATE + r'\.',
    r'Researched ' + _DATE + r' and not addable(?:, and the annex\'s own typing is wrong here)?\.',
    r'[^.]*removed_records\.json[^.]*\.',
    r'Needs a source showing[^.]*\.',
    r'[^.]*\bthis list was held out\b[^.]*\.',
    r'(?:The|This) list was held out from round \d+\'s research and checked blind[^.]*\.',
    r'[^.]*\b(?:findheld|batch|leads?\.txt)\b[^.]*\.',
    r'It was checked blind: nothing was added to the map because of it\.',
    r'Addable as `possible` at best[^.]*\.',
    r'The item\'s earlier note guessed this; it is now read\.',
    r'Revisitable only if[^.]*\.',
    r'; every item now carries a reason, researched or ruled',
    r'Revisitable from the judgment itself\.',
    r'It is, however, the first list checked here that is not built from English-language enforcement actions\.',
]
# Lead-ins that record the work, replaced by what they mean for the reader.
_SUB = [
    (r'Researched ' + _DATE + r' and held for the owner, because it is', 'It is'),
    (r'Researched ' + _DATE + r' and not addable(?:, and the annex\'s own typing is wrong here)?[,:.]?\s*'
     r'(?:for the same reason as ([^.]+)\.)?', lambda m: ('Not counted, for the same reason as %s. ' % m.group(1)) if m.group(1) else ''),
    (r'Researched to the end of [^,]+ ' + _DATE + r', and it cannot be matched:', 'Cannot be matched:'),
    (r'Researched and not matched, for the same reason as the other two gaps left:', 'Not counted:'),
    (r'Partly screened ' + _DATE + r':\s*', ''),
    (r'^on (?:the \w+ )?ruling(?: \d+)?[.:]\s*', ''),
    (r'It is the Lula record under another name\.', 'It is the Lula case on this map under another name.'),
    (r'and the official register at justice\.gouv\.fr was read past that date on ' + _DATE + r': it adds no probity row',
     'and the official register at justice.gouv.fr adds no probity row after that date'),
    (r'\b(?:an?|the) ([A-Z][\w./ -]*?) record was removed earlier on (?:the same|that) ground',
     r'the \1 case is left off the map on the same ground'),
    (r"a record titled 'La L[^)]*?was removed earlier as run by the state's own officials;",
     "the ring was run by the tax authority's own officials, but"),
    (r'\b[Tt]he held ([^.;)]+?) records? (\([^)]*\) )?is a diff', lambda m: 'The %s case on the map %sis a diff' % (m.group(1), m.group(2) or '')),
    (r'\b(?:The|the) ([A-Z][^.;]*?) file was read on ' + _DATE + r' and fails', r'the \1 file fails'),
    (r'\blimb \d:\s*', ''),
    (r'\s*\(limb \d\)', ''),
    (r'fails on the same limb', 'fails on the same ground'),
    (r', which is the limb the test requires', ', which the test requires'),
    (r'on both limbs', 'on both counts'),
    (r'The A\. Hima file was read on ' + _DATE + r' and fails', 'The A. Hima file fails'),
    (r'\b([Tt])he held (.+?) records?\b', r'\1he \2 case on the map'),
    (r"a record titled .{0,120}? was removed earlier as run by the state's own officials", "the ring was run by the tax authority's own officials"),
    (r'\blimb \d not shown', 'the second part of the test is not met'),
    (r'\(index read ' + r'\d{1,2} \w+\)', ''),
    (r'Not researchable as published', 'Cannot be matched as published'),
    (r'found to fail after research in round \d+:\s*', 'fails the test: '),
    (r'\(HS 30 was found to fail only after research, in round \d+\)', '(among them HS 30)'),
    (r'not on the map at first check[;.]?\s*', ''),
    (r'[;,]? ?(?:treated as qualifying because unsure|to be tested)', ''),
    (r'; a litigant using ties to officials over her own family case could fall under ruling \d+', ''),
    (r', but the list\'s own text has importers paying SAT officers, so it is left qualifying',
     ', but the list\'s own text has importers paying tax officers'),
    (r'a record titled \'[^\']+\' was removed earlier as run by the state\'s own officials;?',
     'the ring was run by the tax authority\'s own officials, but'),
    (r'\s*\((?:ruling[^)]*|[^)]*\bruling \d+[^)]*)\)', ''),
    (r', on the MicroStrategy ruling\.', '.'),
    (r', on ruling \d+:', ':'),
    (r'ruling 15 bars company-to-company bribery', 'the map leaves out bribery between companies'),
    (r'\bruling \d+\b', 'the map\'s rule'),
    (r'the same ground on which the ([^.]+?) are oos on the SFO list', 'the same reason the \\1 are outside the test on the SFO list'),
    (r'(?:Of the (\d+) that qualif(?:y|ied)(?: at the blind check on ' + _DATE + r')?, (\d+) (?:were|was) on the map(?: at the blind check on ' + _DATE + r')?\.)',
     lambda m: 'Of the %s that qualify, %s were on the map when the list was first set against it.' % (m.group(1), m.group(2))),
    (r'(\d+) were on the map at the blind check on ' + _DATE, r'\1 were on the map when the list was first set against it'),
    (r'(\d+) were on the map when it was checked blind on ' + _DATE + r', before anything was added',
     r'\1 were on the map when the list was first set against it'),
    (r'the official register at justice\.gouv\.fr was read past that date on ' + _DATE, 'the official register at justice.gouv.fr after that date'),
    (r'\s*Researched ' + _DATE + r'\.', ''),
    (r'(?:Researched|Screened|Checked) ' + _DATE + r'[,:]?\s*', ''),
    (r'\bThe given address \(ID=\d+\) now serves a different article; the list itself is at ID=\d+, reached through the page\'s next link\.\s*', ''),
    (r'\boos\b', 'outside the test'),
]

def plain(t):
    if not t:
        return t
    for pat in _DROP:
        t = re.sub(pat, '', t, flags=re.I)
    for pat, rep in _SUB:
        t = re.sub(pat, rep, t, flags=re.I)
    t = re.sub(r'\s{2,}', ' ', t).strip(' ;,')
    t = re.sub(r'^[:;,.]\s*', '', t)
    return t
