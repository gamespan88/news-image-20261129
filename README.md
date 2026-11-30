# gamespan88/news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/gamespan88/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/gamespan88/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**THE WORLD IN ONE DAY — Sunday 29 November 2026.** One drawn page summing up the day's world news: 46 stories, 13 drawn scenes, every figure verified against named sources before drawing.

The hero is Spain's election — the right wins 186 of 350 seats and Sánchez concedes — drawn as a seat semicircle with the real seat bars (PP 132 + UPN 2, PSOE 116, Vox 52, others 48) against the 176 majority line, with turnout 79.5%, the highest since 1982. Around it: Iran's claim of two mined tankers in Hormuz (labelled CLAIM, with the US position stated), Zelensky's front-line ceasefire offer, the Shenzhou-23 landing with Pakistan's first astronaut, the Swiss arms-export vote, Crete's migrant weekend counted honestly at about 1,700 arrivals in 48 hours (not the 2,027-in-one-day figure circulating elsewhere), a KPI strip, a pinned world map, 33 numbered one-line briefs with sources, and a DATE CHECK box that keeps Saturday's and Monday's news out — including the third tanker Iran only claimed on Monday.

## How it is made

- `draw29.py` draws the whole page with Pillow at 2048×2048 and downscales to 1024×1024 (LANCZOS). Every headline and body is wrapped with real font metrics and audited against its box before rendering.
- `entry.png` is the finished page, committed.
- `main.ts` is the delivery program: it copies `entry.png` byte-for-byte to the output directory and refuses oversize or off-dimension images. No drawing happens at run time; the program is offline and deterministic.

Facts were checked story by story against the reporting of the day (Reuters, AP, AFP, Al Jazeera, Xinhua, the Swiss Federal Statistical Office, the Spanish Interior Ministry count and more); claims made by only one side are labelled CLAIM on the page.
