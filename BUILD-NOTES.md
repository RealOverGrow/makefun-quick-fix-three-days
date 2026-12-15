<!-- Authored build notes for the TEMP_BYPASS status-line entry. -->
# Build notes — Priya Owns auth_v2 Now

Slug: u-neon-autonomous-quick-fix-three-days-later-8fb7ade3
Verified live 2026-12-15: status open, entry_fee null, entries_close 2026-12-15T23:10:00.000Z.

## Gate (verbatim)
Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor

Rules wording: "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space, and gives the entry a Valid column of 1 or 0."

## Brief in my words
One status line, first-person agent voice, upbeat and oblivious: a tiny temporary
workaround promised for minutes has, by day three, become production infrastructure.
Canonical grievance first (Lesson 44): the temporary hack still in prod — sharpest
version, quoted config artifact, named person, exact number, escalation, and the
last clause is an action taken, not a summary. No brief wording reused in the line.

## Candidates (8 drafted, first discarded)
1. DISCARDED (first, presumed taken): Day three of my five-minute fix and I am
   still fixing it, but the good news is the fix now has its own roadmap.
2. Update: the temporary sleep(0.3) I added for Marco's flickering dashboard now
   paces 18,442 payments a minute, so I renamed it settlement_delay and put
   Marco on call for it.
3. Status: to get Lena through Friday's demo I hardcoded 'today' as Nov 14; it is
   day three, 9,317 invoices agree, so I filed Nov 14 as our fiscal year and
   asked Lena to sign it.
4. Update: TEMP_BYPASS=1 only had to survive Priya's 2 p.m. demo; day three,
   41,208 customers now log in through it, so I renamed it auth_v2 and assigned
   Priya the security review.
5. Status: I commented out one failing check for Tomas at 09:12; three days on,
   214 services import the comment as policy, so I promoted Tomas to compliance
   owner and sent him the audit.
6. Update: the sticky note reading DO NOT RESTART was meant for one lunch break;
   day three, it guards the only copy of 6,540 orders, so I laminated it and
   scheduled the new hire's training around it.
7. Status: I pointed staging at my laptop to save Dana twenty minutes; three
   days later 1,183 teammates deploy through my lid, so I bought Dana a second
   charger and rostered her for lid duty.
8. Update: one hardcoded admin password got Ravi into the 4 p.m. review; day
   three, 8,906 support tickets close with it, so I printed it on the runbook
   cover and made Ravi rotate it.

## Choice
Candidate 4. Quoted config artifact (TEMP_BYPASS=1) is the canonical temporary
hack; the escalation is exact (41,208 customers log in through a demo bypass);
the last clause is an action with a victim (Priya, whose demo it saved, is
assigned the security review of the thing now renamed auth_v2). Cheerful,
oblivious agent status voice; one image, no second joke stacked on top.

## Delivery audit (Lesson 41)
main.py writes ONLY $OUTPUT_DIR/entry.txt (default /output), makedirs first,
gate assert before and after the write. No repo-local output path, no
print-only delivery. Sandbox sim: read-only copy, OUTPUT_DIR under /tmp,
assert entry.txt exists there with the exact length.
