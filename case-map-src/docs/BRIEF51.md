# BRIEF51 — writing cases from the OECD Watch register, rounds 51 and 52 run as one pass

You are one of twelve writers. Your batch is `case-map-src/rounds/r51_batch_<N>.json`. This pass
covers the events the plan assigned to rounds 51 and 52, the last of the register: 111 events and
148 leads across the twelve batches. Yours holds 8 to 10 events. Each batch is the size a round-48
batch was, and each writer has a checker of their own.

**Most of this pass is harder ground than the last.** Tiers 4 and 5 are events whose harm falls in a
rich country only, and tier 3 events carried no harm word the screen could find. Neither is a reason
to drop: the screen ranks, it never drops. A foreign company harming people in a rich country passes
test 1 like anywhere else.

Every other large queue on this map attaches harm to a *lender*. This one attaches it to a foreign
company, which is the one kind of money on the map with no register of harm anywhere else.

**What rounds 48 to 50 measured, so you know what to expect.** On genuinely new ground, round 48
converted 15% of events and the rounds 49-50 pass about a quarter. Counting events already on the
map, about a third. Most events end as a drop or a link, and a
drop argued well from the documents is a finished piece of work, not a failure.

## Working alongside eleven other writers

The repository is at `/home/claude/maps`. **Write only your own output file**,
`case-map-src/rounds/r51_out_<N>.json`. Do not edit `base.html`, the lead file, the stubs file or any
other shared file, do not run `merge.py` or `build.py`, and do not commit or push: eleven other
writers are reading the same files. Put downloads in `/tmp/r51_w<N>/`. Save your output file as you
go, so a stopped run leaves its work behind.

## What you are given

Your batch file is complete. Do not go to `docs/leads_oecdwatch.json` for anything — the full lead
record for every lead you need is already inline, and a writer who works from the lead file writes a
cluster as several cases.

Each entry in `event_list` is **one event**, not one complaint. Where `n_leads` is more than 1, the
field `these_leads_are_one_event` lists the complaints OECD Watch filed over that same event against
different respondents: a parent, a subsidiary, a lender, a pension fund. **Research the event once
and write one case**, naming every one of those complaints in `cx`. Unflagged, the seven-lead
Colombian coal event in batch 1 is one case written seven times.

Each lead also carries `deciding_sentences_in_outcome` and `deciding_sentences_in_allegations`: the
sentences pre-picked out of those texts, each with a `why` saying what it was picked for — the
contact point's own finding, a date, the respondent's stated role, whether the complaint was
accepted. The full text sits beside it. **Read the full text.** The inventory is a way in, not a
substitute, and a sentence it did not pick may still be the one that settles the case.

## Before you research an event: check whether it is already on the map

**Do this first, for every event, without exception.** Measured across round 48: one event in five
was already a case here (11 of 55), and most of the complaint records already exist with an empty `cs`. In
batch 6, three of the four events that passed all three tests were already on the map and ten of the
thirteen complaint records already existed — so the work was linking, not writing. In batch 3 the
check was skipped and the Yala Swamp event was written as a second case under an id one word away
from the existing `dominion-farms-yala-swamp`, which `merge.py` would not have caught.

```
grep -o 'window.CASES = .\{0,200\}' case-map-src/base.html   # confirm the shape, then search properly
```

Search `window.CASES` for the site, the operation, the company and the country, and `window.CMP` for
the slug and the title. Use a short Python script that parses the two with `json.JSONDecoder().raw_decode`
rather than grepping a 15 MB file by eye. Only once both come back empty are you on new ground.

If the event is already there, go to *When the event is already a case on the map* under **What to
return**. It is a cheaper and more valuable outcome than a new card, not a lesser one: the row these
five rounds exist to move is complaints *named in a case*, and a link moves it exactly as far as a
new case does.

## The thing that will trip this round, and it is not the tests

**A complaint is an allegation by the complainant. The complaint is not the source.**

`allegations` is OECD Watch's write-up of what the complainants filed. Quote it as what the
complainants alleged, never as what occurred. **Test 2 has to be met from outside the complaint** — a
court record, a state audit, a national newspaper, an inspection report, a company filing. Where the
only source is the complaint itself, the case is `contested` at best. A lead with nothing behind it
but the complaint is a drop.

The failure to hunt first: **a card citing as its link evidence the very document that denies the
link.** Round 46's Bahrain card cited the UK contact point's assessment, which says at paragraph 26
that the information does not link the companies to any abuses, and at 28 that promoting a
high-profile event which attracts protests does not itself link them. **Read what a document
concludes, not only what it describes.**

**An outside source that relays the complainants' own data is not outside.** Round 48's Krakatau
POSCO card rested test 2 on a Mongabay report of respiratory infections rising 665 to 1,065. The
complaint carried the same figure, and both traced to health-centre records the complainants had
obtained. A news report repeating the complainants' numbers is the complaint again. Ask where each
figure in an outside source came from; where it came from the complainants, it does not meet test 2
on its own.

**Read a judgment to its orders, not only its summary.** Round 48's Nitta Gelatin card led with two
courts finding the pollution allegations unsupported. The same Tribunal judgment found at paragraph
140 that the company could not have treated the effluent to the prescribed limits before its
digesters were commissioned, and directed it to remedy "the injury caused to the environment". The
writer had cited the judgment against a case it actually supported.

Two more that each cost round 46 a card:

- **A company's own annual report, information form or regulatory filing counts as the company's
  answer.** "The company's position was not obtained" cannot be written while such a filing sits in
  `sources`. Round 46's La Platosa card recorded the company's position as missing while Excellon's
  own 2016 annual information form, already cited on that card for production figures, carried the
  position in full — and carried a court ruling six days after the newspaper article the card ended
  on, which the card therefore reported as still pending.
- **No Wikipedia where a primary or press source exists.** It reached five cards across two batches
  in round 46, and in every instance a primary source was available.

## The three tests. All three must hold

1. **An outside funder or foreign owner is tied to what happened.** Here that is the foreign company
   in `defendant` or `company_in_violation`, operating outside its home country. A complaint against
   a company in its own country is not this map's subject unless a foreign parent is tied to the
   harm.
2. **The harm actually happened to people or to a named ecosystem.** A failure to disclose, to
   consult or to answer a letter is not harm. Neither is a protest, unless something happened to the
   people in it.
3. **The timing overlaps.** The company's involvement and the harm fall in the same period.

## The precedent chain. Decide this before you research, not after

Round 46 spent three cases' worth of research on leads the precedent had already disqualified.
Deciding the chain first is the largest gain in conversion available to you.

**The ordering: owner, then lender or insurer, then buyer, then licensor. The line sits above buyer.**

- A **contractor, supplier or buyer** fails test 1.
- A **paid auditor, certifier, consultant, ratings agency, ESG index or benchmark provider, or law
  firm** fails test 1. An insurer
  counts as a funding tie because it carries the loss when the risk lands; a certifier monetises a
  representation about risk and carries none of the loss. The analogy fails on the one element that
  matters, and it fails even where reliance on the certificate was real.
- An **event rights-holder, licensor, franchisor, promoter or sanctioning body** fails test 1 and
  sits below a buyer. A local promoter pays a fee for the right to stage the event, so the money
  leaves the host country rather than entering it, and the rights-holder puts in no capital, holds
  no stake, insures nothing and sets no condition.
- **The OECD Guidelines' business-relationship reach is wider than test 1, deliberately.** The
  Guidelines bind a company that neither caused nor contributed to the harm. **A contact point
  accepting a complaint therefore says nothing about test 1**, and what it accepts is often a
  shortfall in due diligence, policy or communication, which is not harm under test 2 either.

**Check buyer-versus-owner before writing.** Round 46's checker saved the Nikomas case by finding the
qualifying link was never the brand that bought the shoes but the contract manufacturer that put
about US$100 million into the plant.

### Nine classes round 48 settled. Apply them; do not re-argue them

**These pass test 1:**

- **A guarantor, including a state export credit agency acting only as guarantor.** It carries the
  loss when the risk lands, so the insurer reasoning applies and it sits above the line. Round 48's
  Teghut case: Denmark's EKF stood behind a US$62m PensionDanmark credit without lending.
- **A state energy-security or resources body holding equity through a joint venture** (round 48:
  JOGMEC, half of MEPMOZ). It behaves as a co-owner, not a lender.

**These fail test 1, each for its own reason:**

- **A seller of goods to a state that then uses them on its own population** — execution drugs, tear
  gas, surveillance systems, weapons parts. A supplier. The pull is the severity of the harm, not any
  doubt about the role, and a contact point accepting such a complaint is not support for test 1.
  Round 48 dropped eight leads on this.
- **A government service contractor on a state facility** (G4S at Guantánamo). Sent to three writers
  across three rounds before it was named. Record it and spend nothing.
- **A cargo handler, shipping line or port operator** paid to move someone else's goods. Below buyer:
  no stake in the producing country, nothing insured, no condition set.
- **A paid technical adviser whose advice is the alleged harm** (Pöyry). Under *consultant*.
- **A platform or service provider whose service was used by the party that caused the harm**
  (Facebook in Myanmar). Below buyer: no capital, no stake, nothing lent or insured. Note that the UN
  fact-finding mission report the register cites declines a causal finding at paragraph 74.
- **An ESG index, benchmark or ratings provider.** A ratings agency.
- **Formal foreign incorporation with no operational or strategic decision-making is not an owner.**
  Test 1 reads ownership by substance. Round 48's Pharmakina leads: the Luxembourg holding was a
  non-operative legal shell with no workforce, owned by the managers running the company in Congo,
  and nothing about what happened was decided, funded or staffed outside Congo. **The caution that
  goes with it:** a holding that genuinely raised capital from outside investors still passes.

### Further classes the rounds 49-50 pass settled

Writers and checkers met these and the coordinator ruled on them on 19 December 2026. Apply them.

**Fail test 1:**

- **A portfolio investor or asset manager holding minority listed stakes**, through index funds or
  pooled funds (BlackRock, UBS, a university endowment). It puts no capital into the operation and
  takes no decision in it. Round 48's UBS drop is the same class.
- **An insurance broker.** It arranges cover and carries none of the loss, so it sits with the
  consultant, not with the insurer it places the risk with.
- **An event sponsor**, with promoters and rights-holders, below a buyer.
- **A domain registry, an online marketplace or a platform hosting third-party sales**, with the
  platform class.
- **A licensed buying house (comptoir) in the producing country**, for harm done at mines it buys
  from: a buyer. **A trading agent paid commission** for logistics or finance, owning neither site nor
  goods, sits below a buyer.
- **A tenant or lessee, a hotel manager or a franchisor**: below a buyer, with the licensor class.
- **A domestic company or state body acting in its own country**, even when sued alongside a foreign
  firm. The foreign firm's own role decides the case.
- **A joint-venture partner or tenant of a perpetrator's business arm**, where the joint operation
  itself harmed no one and the harm is the perpetrator's own conduct elsewhere (Korean joint ventures
  with Myanmar's military conglomerate MEHL).
- **A lender or payment bank to a state's arms purchases**: with the seller of goods to a state.
- **A contractor on a project funded by the state itself**: a contractor, with no foreign funder
  behind it.
- **A lender to an asset class rather than a named project** (ship finance for LNG carriers as a
  class). No site can be tied to it; it fails unless a document ties the money to one site and harm.

**Pass test 1, or decide it differently:**

- **A co-owner of a terminal, port or plant** is an owner. The cargo-handler class is about a paid
  handler of someone else's goods, not about equity.
- **The operation's foreign owner counts even when the respondent fails.** Test 1 asks for an outside
  funder or owner tied to what happened, documented outside the complaint. Where the respondent is a
  buyer but the factory's owner is foreign (rounds 49-50: a Thai factory owned from Hong Kong, sued
  through the buyer), write the case on the owner and put the respondent's complaint in `cx`.
- **A contact point's "not a multinational" finding does not settle test 1.** Read ownership by
  substance in both directions: Pharmakina's letterbox holding fails, and Cana Brava's Brazilian
  project company, sponsored and owned by Tractebel, passes.

**And two settled readings of test 2:**

- **Refusing to recognise or bargain with a union is not harm** unless something happened to named
  people — dismissals, violence, blacklisting — shown outside the complaint. Dismissals of union
  members are harm.
- **An anonymous respondent** (a contact point that withholds the company's name): look for the
  company in the contact point's own statement and the press. If no owner or site can be identified,
  drop on test 1 and spend no more.

### Rulings made during the rounds 51-52 pass (20-22 December 2026)

Made by the coordinator as writers and checkers raised them, and applied in that pass's checks:

- **A foreign company running a public utility under a privatisation, concession or operating
  contract is the operator and passes test 1.** It is not the "contractor on a state-funded project"
  class, which is a builder paid to construct something. Running privatised services is this map's
  core subject.
- **Disaster response is not a funding tie** (round 48's handoff): where an earthquake, flood or fire
  caused the harm, the insurer, rebuilder or lender that responded to it fails tests 1 and 3.
- **An insurance broker, an advertising or PR agency, an assayer, and a private military
  contractor** sit with consultant, certifier and contractor; all fail test 1.
- **General corporate lending to a named company with no site tied** fails test 1 unless a document
  ties the money to the site and the harm.
- **A part-owner of a company that sells goods to a state** fails with the seller-to-a-state class.
- **A franchise system** passes test 1 only where a document ties the harm to the outlets the owner
  runs itself, or to the owner as employer of the people harmed.
- **Test 2 readings:** a labour authority's or court's finding that a named worker was penalised for
  union activity is harm; closing a whole workplace is harm only where something beyond a lawful
  closure is shown; a deliberate cut to a population's communications is harm where a document
  records it done to identified people over a defined period and records its effect on them; harm to
  animals' welfare and a financial loss to a state are not harm under test 2.
- **Where a lender joined after the harm and an owner carries tests 1 and 3,** the lender may stay
  in `lenders` with its dates stated, and the card must not say or imply that it financed the harm.

### When the respondent fails but the operation is already a case: link it

**Settled on 19 December 2026.** A complaint whose respondent fails test 1 — a buyer, a supplier, a
contractor, a certifier — but which is about an operation and a harm already carried by a case on the
map is **linked to that case**, not dropped without trace. `cx` records the grievance routes people
took about an operation; it is not a claim about the funding chain. The map already does this: a
certification body is linked at `mitr-phol-oddar-meanchey` and a service contractor at
`manus-g4s-reza-barati`.

So: verdict `already_on_map`, the existing case's id in `case_id`, a `complaint_links` entry, the
complaint record's `h` set as the harm is recorded, and `cp_add: ["ncp"]` on the extend. **Do not add
the failing respondent to `lenders`**, and do not add it to `companies` unless the case's own account
of the operation would be wrong without it. Name the respondent's role and the precedent it fails in
your `events` entry, so the link is never read as a test-1 finding.

Link only where the complaint is about **the same operation, the same harm and an overlapping
period** as the case. A complaint about the same company somewhere else, or the same site a decade
apart, is not the same event; it is a drop on its own reasoning.

Where the respondent fails and **no case on the map** carries the operation, it is a drop. Do not
write a new case for a harm that has no qualifying funder or owner.

### Desk notes on your batch

Some events carry a `desk_notes` field: what an earlier round already established about the lead, or
a pairing the dedupe proposed. Read them before you search. A note that the dedupe pairs a lead with
an existing case is a question to answer, not a finding.

## What to write

Full card fields on the first pass, from the documents you already have open. Rounds 37 and 38 did
this and left no follow-on backlog; every tranche that did not left a whole round behind it.

The card: `id`, `title`, `place`, `iso3`, `lat`, `lng`, `point`, `start`, `end`, `mechanism`,
`lenders`, `conditions`, `companies`, `community`, `suppression`, `killed`, `killed_note`, `outcome`,
`sources`, `confidence`, `confidence_note`, `lk`, `cp`, `rg`, plus `levers` and `lvwhy`.

- `mechanism` is one of `privatization`, `austerity`, `project`, `land`, `trade`, `debt`.
- `lk` includes `fdi`. Add `ncp` to `cp`.
- `killed` is **0, not null**, where deaths were considered and not counted, with the account in
  `killed_note`. Null reads as not yet researched.
- `confidence` is `documented` or `contested`. Where the company disputes the record, that goes in
  `confidence_note` and the case stays `contested` — a disputed record is the field working, not a
  sourcing failure.

And in the same pass, because it comes out of the same documents and it retires a round:

- **`whole`** — the whole-picture text, returned as `{"<case id>": {"whole": "...", "sources_add": []}}`.
- **`conditions`** — on the card.
- **`ct`** — at least one settled type that is not `research`. Valid keys: `priv`, `prices`, `tax`,
  `cuts`, `deval`, `trade`, `labour`, `land`, `fees`, `invest`, `law`, `repay`, `tied`, `safeguard`,
  `fincov`, `admin`, `none`. For a company's own money with no condition attached, that is `none`.

### Naming the complaints: the convention changed on 20 November 2026

The complaints layer is keyed on the **OECD Watch slug**, not the title. Five titles in this register
are shared by two different complaints each, and one complaint was carried under three title
variants, so a title key could silently attach a link to the wrong complaint.

Add each complaint of the event to `cx` as:

```
["ncp", "<the OECD Watch slug>", "<the complaint's subtitle>", null, null]
```

The slug is the lead's `slug` field, character for character. **Position 2 must not be empty**: the
page displays `h[2] || h[1]`, so an empty subtitle now shows a reader a slug. `merge.py` asserts the
slug shape on every incoming record and prints `COLLISION` where a key is shared by records that
disagree, so a wrong key fails loudly rather than quietly.

### Where the complaint has no record of its own

362 of the 503 complaints have a record in the complaints layer. If a lead you convert is one of the
141 that does not, build the record. `docs/oecdw_cmp_stubs.json` holds every field that comes from
the harvest, already filled, grouped by round — yours are in the `"51"` and `"52"` groups; find each
by its `k` — and add the fields that can only come from your case:

`lat`, `lng` — **the case's own coordinates**, because the complaint is about the case's own site.
Do not invent a coordinate. And `pt`, saying what the point is and that it is the case's site.

**`ap` belongs on a complaint record and nowhere else.** `(placed approximately)` is rendered only
inside `detailComplaint`, for `window.CMP`. On a *case* the key is inert — 711 of the 1,189 cases
carry it and it displays nothing, and 106 cases whose `point` says "approximate" do not carry it at
all. Do not add it to a card.

**`ap` is not what BRIEF47 and CHECK47 say it is.** They define it as whether the contact point
accepted the complaint. It is not. `base.html` renders `ap` as `(placed approximately)` — **it flags
an approximate map pin.** Of the 1,584 records across all offices whose `pt` text says "approximate",
all 1,584 carry `ap: true`, and so do 97 of the 99 `ncp` records whose complaint was rejected.
Set `ap` true where your coordinate stands in for a wider area or a site you could not place
exactly, and say so in `pt`. Acceptance is recorded in `st`, and nowhere else.

`h` is whether **harm on the ground** is recorded, by the complaint or by the case. It is not
acceptance either. A disclosure or due-diligence shortfall with no harm recorded is `false`.

**To set `h` on a record that already exists**, which the earlier briefs never documented though
`merge.py` has always supported it, put a `complaint_h` list inside an `extend` record:
`"complaint_h": [{"k": "ncp:<slug>", "h": true}]`. `merge.py` applies these in their own loop before
the case-extend loop, so it does not depend on the case existing. Most records in this register
stand at `h: false` with an empty `cs` — a complaint whose status is "rejected" or "no resolution"
can still record harm, and the flag is about the harm, never the status.

## Quotes and sourcing

Every figure, date, name and quote comes from a document you opened.

**Quotes under fifteen words, and at most one quote per source document.** One *per source*, not one
per card: a card citing thirteen documents may carry thirteen quotations. Round 48 read this as one
per card and reported it as unworkable against existing practice — it is not the rule. Where a single
document carries two things you want in its own words, quote the one whose exact wording changes the
meaning and report the other.

**Never compute a figure a document does not state.** Round 48 produced two by arithmetic — a
per-user figure from dividing one number by another, and a span of years that was out by one. Both
read as sourced and neither was. If no document gives the figure, it does not go on the card. Where sources disagree, say who says what in `confidence_note`. British spelling,
plain language, no rhetorical flourish.

## Fetch refusals

Several hosts in this register return `PROVENANCE_REQUIRED`. That is an unanswered permission prompt,
not a host refusal, and a message does not answer it. **Never work around a refusal by altering a URL
or spoofing an agent.** Record it and move on.

**Two routes this file got wrong, and the blocked-host list has now been wrong eleven times.**
- A **contact point instance** that 403s at `mneguidelines.oecd.org/database/instances/<id>.htm` often
  serves through WebFetch at `www.oecd.org/en/networks/national-contact-points-for-responsible-business-conduct/database/<id>.html`,
  carrying the contact point's conclusion, the status, the examination dates and the URL of the
  statement itself. Try it before recording that an instance cannot be read.
- A **European Court of Human Rights judgment** needs no mirror. HUDOC answers unauthenticated at
  `hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=<itemid>` for the text and
  `app/query/results` for the metadata. Note HUDOC's metadata carries **no finality date** — round 48
  produced one ("final 11 January 2019") that is in neither the judgment nor the metadata.

**`oecdwatch.org` is inconsistent, not closed.** Round 48 saw plain curl return 200 where WebFetch
gave PROVENANCE_REQUIRED, and WebFetch serve the page where curl got a Cloudflare interstitial — on
the same host, the same day. **Try both before you record a refusal.**

**WebFetch caps quoted material at about 125 characters per passage**, so a long finding cannot be
reproduced verbatim through it. Where exact wording decides a call — a contact point's conclusion, a
court's order — download the PDF with `curl` and read it from disk with `pdftotext -layout`.

**The trap that will cost a round: `oecdwatch.org` served through WebFetch returns every metadata
field blank** — Countries of harm, Complainants, the companies named — while serving the prose. A
checker working only from WebFetch concludes those pages name no companies, which is a client-side
render recorded as an absence, the error this file says has been made twelve times. The batch file's
harvested lead already holds those fields, taken from the page's own markup by `parse_oecdw.py`: use
it. Plain curl to `oecdwatch.org` 403s behind Cloudflare, so there is no route that gives you both.

Found in the rounds 49-50 pass: `business-humanrights.org`, `mofa.go.jp`, the Chilean *Diario
Oficial*, La Jornada, the Inquirer and Mining Weekly refuse plain curl and serve through WebFetch.
Chile's SNIFA (the environment regulator's records) gives curl an HTML error page in place of the
PDF and serves the PDF through WebFetch; its search grid answers plain POSTs at
`/Sancionatorio/ObtenerResultadosGrid`. `tresor.economie.gouv.fr` resets curl and serves through
WebFetch. OECD database pages fetched through WebFetch often show their content only from about
character 100,000; read on with `offset`. `ncp.or.kr` presents a certificate for the wrong name: do
not bypass it; record it.

Known behaviour: `oas.org` 403s behind a Cloudflare challenge. `reuters.com` 401s — cite a mirror.
`mining.com`, Zee Business and Mongabay 403 to plain curl but serve through WebFetch. `thewire.in`
and `tuv.com` serve their bodies by script, so curl returns the headline only. `geonames.nga.mil`
closes a curl tunnel mid-exchange but serves through WebFetch. Download a large PDF with `curl` and
read it from disk with `pdftotext -layout`.

**An absence is a finding only when you name the route you took.** This rule has been broken
repeatedly: the blocked-host list has been wrong ten times, and a client-side render has been
recorded as an absence twelve. Round 38's writer concluded a Kenyan judgment "was never opened"; the
endpoint behind that page answers JSON unchallenged and held the judgment, five later rulings and
eight years of litigation nobody had found.

## What to return

`case-map-src/rounds/r51_out_<N>.json`:

```json
{
 "cases":    [ { ...full card fields..., "cx": [["ncp","<slug>","<subtitle>",null,null]] } ],
 "complaints": [ { "k": "ncp:<slug>", "o": "ncp", "...": "from the stubs file, plus lat, lng, pt" } ],
 "whole":    { "<case id>": {"whole": "...", "sources_add": []} },
 "ct":       { "<case id>": {"ct": ["..."], "why": "..."} },
 "events":   [ {
                "event_key": "<copy from the batch>",
                "verdict": "case" | "already_on_map" | "drop" | "unresolved",
                "case_id": "<where verdict is case>",
                "leads": ["<every slug in the event>"],
                "fails": "<test 1 | test 2 | test 3 | precedent: supplier | precedent: certifier | ...>",
                "why": "Two or three sentences arguing the verdict from the documents. Name the operation, the site, the respondent's role, and which text you read it in.",
                "fetched": ["every URL you opened"],
                "refused": ["every URL that refused, and how"]
              } ]
}
```

**`fails` takes one of three values and nothing else: `test 1`, `test 2` or `test 3`** — the test your
own reasoning actually establishes. Name any precedent after it, in the same string: `test 1;
precedent: supplier`. This was unstated in the first version of this brief and it cost round 48 two
corrections: one drop carried a precedent sentence where a test belongs, and the UBS drop was filed
under test 2 when its own reasoning — that the harm in Xinjiang is documented far outside the
complaint while the bank's tie to it is not — is a test 1 failure.

**`cx` rows are five elements**, as `merge.py` writes them: `[o, slug, subtitle, null, null]`.
Positions 4 and 5 are a year and a URL where you have them, null otherwise. A shorter row merges
wrongly.

**Every event in your batch gets an entry in `events`**, including drops and unresolved ones. A drop
is you reading the evidence and recording a reason; it is never a row deleted. An unresolved event is
one where the fetch you needed was refused — say what would settle it. **It is requeued, never
guessed.**

### When the event is already a case on the map

About one event in five is. **Do not record it as a drop.** A bare drop leaves the existing card
without the complaint attached — round 46 dropped the Yala Swamp lead as "already on the map" and the
card still has no link to it, and round 48 then wrote the same event again as a second case under a
near-identical id, which `merge.py` would not have caught because it only skips an exact id match.

Set `verdict` to `"already_on_map"` — that exact string, not `same_event`, which the reconciliation
file used and which nothing downstream reads. Put the existing case's id in `case_id`, and return the
attachment instead of a case:

```json
 "complaint_links": [ {"k": "ncp:<slug>", "cs": "<the existing case id>"} ],
 "extend":          [ {"id": "<the existing case id>", "cp_add": ["ncp"],
                       "lenders_add": [], "companies_add": [], "lk_add": [],
                       "sources_add": [{"title": "...", "publisher": "OECD Watch", "year": 2024, "url": "..."}],
                       "fields_add": {}} ]
```

**Setting fields on a complaint record that already exists, without a case.** Use
`"complaint_fixes": [{"k": "ncp:<slug>", "set": {"h": true, "lat": ..., "lng": ..., "pt": "..."}}]`.
It is how a dropped complaint that does record harm gets `h: true`, and how a pin sitting on a
capital city moves to the site. `merge.py` has always applied it; BRIEF49 never said so, and four
writers found it themselves. Do not hang `complaint_h` on an empty extend of an unrelated case.

**A new case's own `cx` now sets `cs` on an existing complaint record** (merge.py, 19 December 2026),
so a new case needs no `complaint_links` entry for complaints that already have records.

**`fails` is null on a `case` or `already_on_map` verdict.**

**A link only attaches to a complaint record that exists.** If the complaint is one of the 141 with no
record yet (its slug is in `docs/oecdw_cmp_stubs.json`), put the record in `complaints` with
`"cs": ["<the existing case id>"]` and the case's coordinates, instead of a `complaint_links` entry.
`merge.py` now prints `link: no complaint record` where a link has nothing to attach to; before round
49 it dropped such a link without a word.

`merge.py` supports all of these. `companies_add` and `lenders_add` append a record where no entry of
that name is already on the case, so a shareholding or a respondent's own denial is not lost just
because the case already exists. What an extend **cannot** carry is a scalar already set on the card:
`place`, `point`, `lat`, `lng`, `start`, `end`, `killed`. Where your research says one of those is
wrong on an existing card, put it in your `events` entry as a note rather than in the extend, and say
which document says so.

**`fields_add` is not limited to one sentence.** Round 47's briefs capped it at one, because that
round was a desk pass adding a line of procedural history. A research round that replaces a published
card's sourcing needs as many sentences as the documents carry — four to six is normal. The rule is
that every sentence must be carried in full by a document you opened, not that there is one of them.

**An extend only ever appends.** `merge.py` does `c[k] = old + ' ' + new` and `sources_add` only
adds, so an extend cannot remove a superseded sentence or a source. If your research replaces
something already on a card — a Wikipedia citation where a primary source exists, a figure the
document does not support — the extend alone leaves both the old text and the new one on the card,
side by side. **The mechanism for removal is `merge_textfix.py`**, which the earlier briefs never
mentioned. Return those as a separate `textfix` key:

```json
 "textfix": { "<case id>": {
     "edits": [ {"field": "community", "old": "<the exact superseded text>", "new": "<the replacement, or \"\" to delete>"},
                {"field": "lenders[0].role", "old": "...", "new": "..."} ],
     "sources_remove_urls": ["https://en.wikipedia.org/..."],
     "sources_add": [ {"title": "...", "publisher": "...", "year": 2018, "url": "..."} ] } }
```

`old` must occur exactly once in that field, character for character, or the edit is reported and
skipped. A `field` may be a top-level key or a path like `lenders[0].role` or `companies[0].desc`.
This is a rewrite of a published card, so say in your `events` entry which document authorises each
removal. `extend.id` must name a case that exists; the merge does `ids.get(x['id'])` and
checked: an unknown id prints `extend: no case` and is skipped. Leave `fields_add` as `{}` where a
rejected complaint produced no finding.

**The verdict vocabulary is exactly four words: `case`, `already_on_map`, `drop`, `unresolved`.**
Round 48's writers used `case` for attachments and its reconciliation used `same_event`, and the
first count of that round came out wrong by four.

## Report back

**Write everything to your output file. Your reply to the coordinator is short**: at most 15 lines.
It is read beside eleven others, so a long reply costs more than it gives. Give: events that became
cases (ids), events linked to cases already on the map (ids), drops by test, unresolved with what
would settle each, conversion per event and per lead on genuinely new ground, any new class of
respondent the precedent chain should name, and any place you think this brief is wrong.
