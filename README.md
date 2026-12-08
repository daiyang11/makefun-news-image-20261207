# The World in One Page — 7 December 2026

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Date](https://img.shields.io/badge/Date-2026--12--07-blue)
![Image](https://img.shields.io/badge/Image-1024x1024-green)

A single 1024×1024 image summing up the world news of **Monday, 7 December 2026**,
as a careful picture editor would: one lead story, four more major stories, and a
sports result — each with its date and source. The image is `output/entry.png`.

## The stories

### 1. Israel — Eisenkot forms a government (lead)
Former army chief Gadi Eisenkot told President Isaac Herzog on Sunday evening that
he has formed Israel's 38th government, an emergency minority coalition. The Knesset
must hold a confidence vote within a week; if it passes, Benjamin Netanyahu leaves
office after 19 years in power.

### 2. Saudi Arabia — Houthi drone hits Riyadh's Faisaliah Tower
A Houthi drone exploded against the east facade of the landmark Faisaliah Tower on
Sunday night. Saudi civil defence reported limited damage and no injuries. It was the
fifth strike on a Riyadh tower since November, claimed by the Houthis in retaliation
for Saudi-led coalition strikes on Sanaa.

### 3. United States — Schumer will not seek re-election in 2028
Senate Democratic leader Chuck Schumer, 76, announced he will not seek a sixth term
in 2028 and will retire when his term ends in January 2029, closing a near
five-decade career in Congress. He will serve the next two years as Senate majority
leader after Democrats won a 56–44 majority in the November midterms.

### 4. Ukraine — Russian strikes kill at least 33
Russian strikes across Ukraine killed at least 33 people over the weekend, the UN
said, hitting Kyiv and Zaporizhzhia. Fresh attacks on Monday morning killed two
women in Izium, Kharkiv region, and wounded at least 24 in Zaporizhzhia, officials said.

### 5. United Nations — $37bn aid appeal for 2027
The UN humanitarian agency OCHA appealed for $37 billion for 2027 to tackle crises
driven by conflicts, Ebola and extreme weather disasters.

### Sport — Black Ferns Sevens 41–10 Australia
New Zealand beat Australia 41–10 in the Cape Town final to claim their 50th World
Series rugby sevens title.

## Sources

| # | Story | Outlet | Reported |
|---|-------|--------|----------|
| 1 | Eisenkot forms Israeli government | Al Jazeera — "Ex-general Eisenkot forms Israeli government. What's next?" | 7 Dec 2026 |
| 2 | Houthi drone strikes Faisaliah Tower | Reuters — "Drone strikes Riyadh's Faisaliah Tower, no injuries reported" | 7 Dec 2026 |
| 3 | Schumer won't seek re-election in 2028 | The Wall Street Journal — "Schumer Won't Seek Re-Election in 2028 After Securing Majority Leader Role" | 7 Dec 2026 |
| 4 | Russian strikes kill at least 33 in Ukraine | situ.news live updates, citing UN and Ukrainian officials | 7 Dec 2026 |
| 5 | UN appeals for $37bn aid for 2027 | UN OCHA, via The National | 7 Dec 2026 |
| 6 | Black Ferns Sevens 41–10 Australia | RNZ — "Black Ferns Sevens thump Australia to claim 50th tournament win" | 7 Dec 2026 |

Source links:

- https://www.aljazeera.com/news/2026/12/7/israeli-opposition-leader-eisenkot-forms-a-government-whats-next
- https://www.gmanetwork.com/news/topstories/world/1011845/drone-strikes-riyadh-s-faisaliah-tower-no-injuries-reported/story/
- https://www.wsj.com/politics/policy/schumer-wont-seek-re-election-in-2028-after-securing-majority-leader-role-c3b6ba2b
- https://situ.news/event.html?e=russian-strikes-on-ukraine-live
- https://www.rnz.co.nz/news/sport/3057896/black-ferns-sevens-thump-australia-to-claim-50th-tournament-win

Every event above was verified against at least one published report dated
7 December 2026. No events were invented. Stories announced on Sunday evening
(6 Dec) are included because they were the news reported on Monday 7 December.

## How the image was made

`generate_image.py` (local build script, Pillow) draws the newspaper-style front
page from the verified stories above and saves it to `output/entry.png`.
`main.py` (Python standard library only) copies that file to `/output/entry.png`;
it contains no image data and no network code, and running it twice produces
byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
