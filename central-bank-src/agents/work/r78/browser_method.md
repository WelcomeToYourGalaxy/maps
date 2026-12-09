# Reading a blocked gold host in a real browser

Round 78. The brief said the fifteen blocked gold hosts are a browser job, not an agent job.
They are, and here is what the job actually looks like, tested on Peru.

## What works

Peru's Incapsula wall does not stop a real browser. The same URL that returns a 5,996-byte
Incapsula body to every automated client —

    https://www.bcrp.gob.pe/docs/Publicaciones/Memoria/2025/memoria-bcrp-2025-8.pdf

— loads normally in Chrome as a 61-page PDF. Nothing was spoofed and nothing was worked around.
The document is public and the browser asked for it the way a reader does.

Steps:

1. Navigate to the bank's home page first, so the wall's check runs against an ordinary page.
2. Navigate to the PDF URL. Chrome renders it in its built-in viewer.
3. Read the balance sheet first to get the note number. For Peru the line is `Oro (nota 6)`.
4. Jump by typing the page into the viewer's page-number box, then screenshot and scroll.

Peru's gold note was on PDF page 31. From a standing start that was about ten browser calls.
Budget roughly that per host, and more where the report runs to hundreds of pages.

## What does not work, and should not be retried

Fetching the PDF inside the page and parsing it with an injected copy of pdf.js was refused as
undermining oversight. That refusal is correct and is the same line the brief draws about
user-agent spoofing from the shell: do not route past it. It also means there is no shortcut —
a blocked host's PDF has to be read page by page in the viewer, not extracted wholesale.

A consequence worth planning around: every quote taken this way is read off a screenshot, so it
is `verbatim_unverified: true` by standard 2. Accents and digits are the first things to go.
Treat the browser pass as the pass that finds the note and settles the question; a later pass
re-extracts the exact wording if the host can ever be made to serve the file.

## The triage step that comes first

Three of the names in the blocked column were not blocked.

- **Papua New Guinea** served its 2024 annual report to an ordinary fetch. Only the length cut
  it off; reading on from character 100,000 reached Note 1(k).
- **North Macedonia** serves its audited IFRS statements straight from nbrm.mk.
- **Oman** may have nothing to serve: the IMF's transparency review records that full annual
  audited statements with notes are not published.

So before spending a browser pass on a host, re-fetch it once and read past the first chunk.
The brief already warns the blocked/silent classification is keyword-based and approximate;
this round it was wrong on three of fifteen. On that rate, the browser job is ten or eleven
hosts, not fifteen, and the ceiling arithmetic in `to80.py` is counting some places that can
never convert and some that convert for free.

## Order to work them

Peru is done. Of what is left, take the ones whose documents are already located:
Malta (Part III of the Annual Report 2025) and North Macedonia (try a plain fetch first).
Then Pakistan, which answers a browser with its real site rather than the shell that a script
gets, so the FY-chapter URLs should resolve. Uruguay, Paraguay, Burundi, Algeria, Laos, Libya
and Saudi Arabia have no located document yet, and locating it is a search job, not a browser
job — do that part cheaply before opening a browser at any of them.
