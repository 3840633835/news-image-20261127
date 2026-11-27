# Methodology — news-image-20261127

## The day

Friday 27 November 2026. Every item on the page happened, or was first
reported, on that day in some time zone. The page says so under "THE DAY
IN BRIEF", and the DATE CHECK box at the foot names the four big stories
that look like 27 November news but are not.

## What is on the page

**Lead (3 big stories, drawn scenes)**

1. **DRONES OVER THE GULF** — A Houthi projectile hit Aramco's Jazan
   refinery in south-west Saudi Arabia: one Nepali worker killed,
   several hurt, some operations halted, fire brought under control.
   A drone strike on a Kuwaiti air-defence station killed two Italian
   Rheinmetall technicians; four more people were hurt. Kuwait and
   Italy blame Iran; Tehran denies any role and offers a joint inquiry.
   The Saudi-led coalition says it destroyed 50 Houthi targets and a
   missile launcher; the Houthis claim strikes on Jeddah port. Brent
   crude pushed past $91.
2. **NEPTUNE STRIKES DEEP** — Ukrainian Neptune missiles hit a Russian
   Su-34 airbase deep inside Russia, Kyiv says. Zelensky warns Moscow
   is readying another mass attack on Ukraine's power grid. The US
   approves a $622m deal to keep Ukraine's F-16s flying.
3. **LONDON STOPS, THEN STARTS** — RMT Tube drivers' 24-hour walkout
   runs from midday Thursday to midday Friday: no Circle or Piccadilly
   service, trains resume from 7am Friday, normal by 6pm. The row is
   over a voluntary four-day week; seven more strike days are planned
   to February.

**Illustrated stories (mini-scenes row)**

4. **EU BUDGET ROW** — Sweden walks out of EU budget talks; Merz says
   leaders aim for a deal before year's end. The EU agrees on Spain's
   Hernandez de Cos as the next ECB chief.
5. **BOGOR MINE** — Toll confirmed: 13 dead, 13 missing after flooding
   at an illegal gold mine in Bogor, West Java; the search goes on.
6. **EBOLA** — DR Congo passes 12,000 confirmed cases (12,021) with
   5,904 deaths; responders evacuate some areas.
7. **CAIRO** — Tanker-fire toll confirmed at 31; the driver is held.

**Briefs (21, six region groups)**

- Middle East & Africa: Gaza settlement road; Gaza displacement threat;
  Yemen clashes; Iraq jails eight French IS members; Kenya court halts
  US-backed Ebola facility; Kenya cult-leader conviction; Nigeria Wawa
  attack + Lagos ports rebuild.
- Europe & Asia-Pacific: Georgia pro-EU protests; landmine-treaty
  exits; Netanyahu trial; Hong Kong fire anniversary; Bangkok oil-plant
  blast; Japan missile tests in India; New Zealand coalition short of
  a majority.
- Americas & Global: Costa Rica bars the UN's Albanese; Mexico
  extradition protests; Brazil finance minister; Spain election;
  Colombia aid; Thanksgiving storm clean-up; Trump + Rutte warn Putin.

**Stat strip:** 2 Italians killed (Kuwait) · 1 worker killed (Jazan) ·
31 confirmed dead (Cairo) · 13 + 13 dead & missing (Bogor) · 12,021
Ebola cases (DR Congo) · $91+ Brent crude.

**World map:** 12 numbered pins, keyed at the right of the map.

## Dating — what was checked, and what was left out

Several stories that flooded the morning wires on 27 November actually
belong to earlier days, and the page leaves them out of the lead (the
DATE CHECK box says so in print):

- **Bank of Korea rate hike (3.00% → 3.25%)** — decided Thursday
  26 November, reported that day. Not 27 November news.
- **Kim Jong Un's nuclear-facility tour** — the visit was Wednesday
  25 November; KCNA reported it Thursday 26 November.
- **Macy's Thanksgiving Day Parade postponement** — announced Thursday
  26 November (first postponement in 100 years); the parade moves to
  Saturday 28 November.
- **Cairo tanker fire** — the crash was Wednesday 25 November evening;
  the 31-dead toll and the driver's arrest were confirmed on 27 November,
  which is why it appears as a follow-up, dated as such.
- The **Thanksgiving storm** itself was Thursday 26 November (900,000
  without power); the page covers Friday's clean-up only.

Attribution is kept where it matters: the Kuwait strike is "Kuwait and
Italy blame Iran; Tehran denies it", the Su-34 strike is "Kyiv says",
the Gaza displacement threat is labelled REPORTED. Nothing on the page
is speculation presented as fact.

## Sources

Wire and news-service reporting read on 27 November 2026: Reuters
(via syndication), UPI, Al Jazeera, Anadolu, Xinhua, BBC, TBS News,
The Indian Express live blog, and regional outlets. Figures were
cross-checked across at least two reports where they appear as numbers
on the page (31 Cairo dead, 13 + 13 Bogor, 12,021 Ebola cases, $91
Brent, 900,000 without power, $622m F-16 deal).

## Verification

- `generate.py` run twice: byte-identical `entry.png`
  (sha256 `6cafb7b688eacf44dd4cf165f94542c20d2acdcaaf66a55fcb824702540ebe8f`,
  177,628 bytes).
- `main.py` run twice (as `nobody`, against a 777 output dir, with
  `OUTPUT_DIR`): exit 0, output byte-identical to the repo file.
- `test_determinism.sh`: ALL CHECKS PASSED.
- Image: 1024×1024 RGB PNG, ≤ 1 MiB, Pillow `verify()` passes.
- Visual inspection of the rendered page: masthead, lead, second row,
  mini-scenes, briefs, stat strip, map + key, DATE CHECK all legible;
  three defects found and fixed (DATE CHECK line overran the right
  edge, map-key item 10 overran, EU star circle overlapped its label).
