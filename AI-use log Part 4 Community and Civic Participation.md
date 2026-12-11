# AI-Use Log — Final project (Introduction, Part 4 and Synthesis)

**Name:** Mostova Anastasiia

**Assignment:** Final group project «Easy In, Easy Out: Is Long-Term Commitment Disappearing or Changing Form? Evidence from Wartime Ukraine against European Trends». My parts: Introduction (whole paper), Part 4. Community and Civic Participation, and the Synthesis. I also assembled the unified version of the paper, the presentation and the website text.

**Dates:** October–December 2026. Main work on the first version: 16–18 October 2026. Redesign «Ukraine vs Europe»: 5–6 December 2026. Unified paper, presentation and website: 6–11 December 2026. Log: 11 December 2026.

**Sessions:** two long chats with pauses, so section 2 lists all my prompts in order, not a single exchange.

- **Chat A (claude.ai), October – 6 December 2026, prompts 1–35.** Claude worked as an agent: it wrote and ran code (R, Python), analysed ESS microdata that I downloaded, wrote documents in Claude Docs and ran three parallel search sub-agents for the source base.
- **Chat B (Claude Code in the Claude desktop app), 6–11 December 2026, prompts 36–59.** Claude worked on files on my computer: it rewrote the Introduction and Part 4, built the unified Word file of the paper, built the presentation, edited the website and pushed it to our GitHub repository, and checked sources with web-fetch sub-agents.

## 1. Tool / tier / date

Claude, model Claude Opus 5.5 (claude-opus-5-5), Pro plan.

- Chat A: claude.ai desktop app; agent session with code execution, Claude Docs and a link to my computer.
- Chat B: Claude Code (Code tab of the desktop app), with access to my project folder, Microsoft Word and PowerPoint (for PDF export and checks), the web (sub-agents that read source pages) and my GitHub account.

Dates: October–December 2026, final prompt 2026-12-11.

**What the AI produced:**

- *Chat A:* Introduction and Part 4 as Claude Docs (latest version «Introduction and Part 4 — Ukraine vs Europe», 5–6 December 2026; earlier versions of 16–18 October 2026); the R script ess_participation.R and the Python script ess_ukraine_vs_europe.py, with tables and figures in sociology/output and sociology/output_v2; figure PNGs and captions for the Google Doc; a verified source base.
- *Chat B:*
  - Introduction, Part 4 and the Synthesis rewritten for the «Ukraine vs Europe» design. Part 4 now uses the published ESS figures for rounds 6, 10 and 11 (Moskotina 2026a, b), because Ukraine's round 10 is not in the integrated ESS file.
  - The unified paper (Sociology_final_paper_unified.docx): one format for all parts, one APA reference list, the team review's fixes, and Word comments for each co-author on what they still have to check.
  - The presentation (8 slides with phone screenshots of our website) and a speaking script for my slide, the opening and the ending.
  - Website text aligned with the paper, a README for the repository, and this merged log.

## 2. Exact prompts used (verbatim, in order)

Typed text is copied as written, typos included. Notes in *[square brackets, italics]* describe attachments or context and are not part of the prompt.

### Chat A (claude.ai)

**Stage 1. Idea and scope (October 2026)**

1. *[attached the project brief PDF]* "привіт, нам потрібно робити фінальний проєкт, це має бути будь-яке дослідження в довільній формі, я дуже хочу щоб це було щось виділящейся і потужне, тому накидай ідеї по самому виконанню дослідження, тобто чи варто нам робити опитування наприклад студентів, чи можемо ми зробити якийсь інтерактивний показ цього дослідження потім: можливо додаток якийсь побудувати з результатами дослідження чи щось"
2. "але наша робота повністю має базуватися на датасетах з інтернету, а не на формі, тому чи варто її робити взагалі?"
3. "а якщо в нас буде онлайн презентація, дай формати інтерактивів які пропонуєш лишити"
4. *[attached the project brief PDF again]* "в мене вступна частина і 4 частина про громадськість виконай"
5. "але наше дослідження має покривати не оише украіну, думаю краще буде щоб кожен розділ розкривав глобальну ситуацію а також мав малий пункт по украіні"
6. *[sent while Claude was working]* "всьупна частина має бути для всього документу не тільки для моєі теми про громадськість і тд"
7. "цей документ в R це для моєї частини лише чи як?"
8. "йой, я забула, треба англійською, але дай окремо спочатку документ з вступом а потім вже з моєю частиною, окремо"
9. "а дай ще повну назву дослідження типу"
10. *[comment in the document on the note about the working table]* "@Claude що це означає"
11. "ти думав як соціолог?"
12. "перероби все як соціолог та дослідник, тобто формат дослідження має бути офіційним регламентним" + "і те що потрібно щоб інші частини зробили то залишай пустим"
13. "а хіба норм такий великий вступ? може трохи зменшити? ну але хз роби як знаєш" + "а, і я потім всеодно тобі закину весь файл, коли вже будуть частини моїх колег, тому ти зможеш там подоповнювати що треба буде, тому ти можеш залишати підказки одразу для себе щоб ти їх потім міг зрозуміти"
14. "а звір пліз референси в вступі та 4 частині по актуальності та їхній доступності, тобто мають лишитись лише ті референси, які є в безкоштовному, не піратьському доступі, лише перевірені джерела"

**Stage 2. Part 4 on ESS data (October 2026)**

15. "нє, чекай, тепер працюємо тільки над 4 частино, в ній ти все робиш, я ж не залежна в ній від інших частин колег, я її всю сама маю виконати типу"
16. "які дії від мене потрібно?"
17. "варіант 2, я зареєструвалась туди, але що мені там шукати?"
18. *[after downloading ESS_all.csv from the ESS Data Portal]* "готово"
19. "навіщо мені ці два апендикси вкінці? а ще ти думав як соціолог? і можливо більше графіків зробити? хз чи варто"
20. "так, але що ти маєш на увазі додати пункти в обговорення?"
21. "а про що лімітейшнс в пункті 4.6?"
22. "в мене це виходить на 20 сторінок, це дуже багато, давай зменшувати, запропонуй варіанти скорочення"
23. "* 4.2 точно скорочуємо до 1 або 2х коротких речень кожен підпункт * 4.5 скоротити сильно * 4.6 «Обмеження»: з 8 пунктів до 4 найважливіших. Решта вже згадана в тексті. * 4.7 «Висновки»: лишити таблицю статусу гіпотез і один короткий абзац. * 4.4 «Результати»: прибрати цифри, які дублюють графіки. Таблицю 4.4 (благодійність в Україні) скоротити до 4–5 рядків."
24. "так, давай 4.3 також скоротимо"
25. "а можна в гугл доці якось зменшити вигляд таблиць?"
26. "стоп, а в мене не вставились графіки ще"
27. "дай підпис до кожноі картинки"

**Stage 3. Redesign «Ukraine vs Europe» and sources (December 2026)**

28. *[re-attached two earlier PDFs]* "привіт, нам потрібно переробити вступну частину і мою четверту під аналіз україни і взяти європу як контрольну групу щоб визначити чи це світовий тренд чи вплив війни опирайся на загальну ідею як в Part 1. Work and Career бо це подруга робила вже по новій ідеї типу https://docs.google.com/document/d/1XrHG6Fz9NH-u7bI9DmKjCkZ5ro0Y6HYvZIdsoMlLb5E/edit?tab=t.0#heading=h.padz53z8sr7"
29. *[attached Sociology_final_project.pdf, the group's current draft]* "нє не потрібно прям повністю опиратись на частину 1, це просто про те що ми аналізуємо саме україну як основне сформуй тут в документі мою вступну частину і 4 частину, але не розтягуй, скороти більше ніж було"
30. *[sent while Claude was working, with a screenshot of the table of contents: Part 1. Introduction / 1.2 Research design / 1.3 Theoretical framework / 1.4 Methodology / 1.5 Structure of the paper]* "можливо лишити такі частини вступної частини?"
31. "а ти додавав де потрібно що потім зробити тобі клоду?"
32. "але чекай, хіба в україні через війну не збільшилась кількість волонтерських організації і залученості до політичного життя? ну звісно і менша кількість молоді а тобто і молодіжних організацій"
33. "чекай, давай щоб робота була якомога грунтовніше, спочатку підберемо ресурси, і запамʼятай шо так завжди треба якомога грунтовніше підходити до таких робіт"
34. "а можна конкретні ресурси з конкретними посиланнями, і думай як соціолог, тобто покроково як би соціолог робив таку роботу"
35. "зроби ai log з цієї переписки про фінальний проєкт"

*Note: prompts 1–18 were recovered from the chat history after the chat was compressed; check them against the chat in claude.ai before submitting.*

### Chat B (Claude Code)

**Stage 4. Introduction, Part 4 and Synthesis on the final design (6–7 December 2026)**

36. *[attached Sociology final project.docx, the group's draft]* "привіт, нам потрібно в дослідницькій роботі написати вступну частину і мою четверту частину під аналіз україни і взяти європу як контрольну групу щоб визначити чи це світовий тренд чи вплив війни
опирайся на загальну ідею як в інших частинах
https://docs.google.com/document/d/1XrHG6Fz9NH-u7bI9DmKjCkZ5ro0Y6HYvZIdsoMlLb5E/edit?tab=t.0#heading=h.padz53z8sr7

думай як соціолог, тобто роби все покроково від пошуку ресурсів визначення термінології і тд, не потрібно розтягувати, тобто не більше 6ти сторінок щоб зайняло але вже як буде"
37. *[sent while Claude was working]* "а і не потрібно дуже багато ресурсів, перевіряй їх всі на безкоштовний доступ і ефективність ресурсу, тільки тоді додавай"
38. "ну"
39. "а можеш розділити референси для інтродакшн і 4 частини окремо"
40. "а як взагалі в роботах має бути в таких роботах ще висновок типу загальний да?"
41. "Так, напиши"
42. "а як можна зробити цей звіт в інтерактивному форматі, може як сайт чи шось

поки просто ідеї дай, може типу спотіфай врепд"
43. "можеш, будь ласка, кинути мою ESS csv дату"
44. *[screenshot of the team chat about adding Mykola's Part 3 figure to the website; no text]*
45. "так, запуш"

**Stage 5. Unified paper and presentation (9 December 2026)**

46. *[with the Google Doc link and the team's review list by Solomiia Polunets pasted below it]* "дивись це ми ось обговорювали що потрібно виправити, хтось можливо вже щось і робив, але давай зведемо все вже в один формат, гарненько щоб було, можеш змінювати все окрім змістів 1-3 частин, це частини колег тому там напиши просто що потрібно буде ще змінити окремо їм"
47. *[sent while Claude was working; then I chose «Do it here» on the app's offer to start a separate session]* "і нам там ще наче презентацію треба, мож зробити? може додати на кожен слайд скрін типу телефона з нашою спотіфай врепд штукою"
48. *[pasted formatting rules, sent while Claude was working]* "Visual and formatting rules (strictly enforced):
- Do NOT use blue or colored text anywhere (no blue headings, colored callouts, or accent fonts). Keep all text dark gray or black (`#111827` or `#000000`).
- Do NOT use blue backgrounds, shaded headers, or alternating zebra stripes in tables. Style tables with a white background, bold dark text for headers, and thin light-gray borders (`#E5E7EB` or `#D1D5DB`).
- Avoid decorative colored boxes, callout banners, gradients, and emojis. Use plain bold text (e.g., **Note:** or **Warning:**) or a simple left gray border for callouts.
- Keep styling minimal, monochrome, and print-ready—like standard technical specs (Stripe/GitHub docs style), not a marketing slide deck."
49. *[sent while Claude was working]* "презентацію можеш робити кольорову, але
Presentation design and layout rules (strictly anti-AI aesthetic):
- Color palette: Do NOT use default AI blue, indigo, purple gradients, or neon dark-mode themes. раджу якось скомпонувати з нашою спотіфай врепд
- Typography & Hierarchy: Rely on bold typography and negative space instead of decorative shapes. Use large, punchy headlines (action titles that state the takeaway, not generic labels like "Overview"). Keep body text minimal (max 15–25 words per slide).
- Ban AI clichés:
  * NO 3-column feature grids with little icons inside colored circles/squares.
  * NO rounded pill badges above every headline.
  * NO stock-style vector illustrations, glowing cards, drop shadows, or glassmorphism.
  * NO emojis anywhere on slides.
- Layouts & Tables: Vary layouts across consecutive slides (e.g., big metric callout, asymmetric split layout, clean typographic list, minimal chart). Style tables with zero background fill—use white/transparent cells, bold dark headers, and thin horizontal dividers (`#E4E4E7`) only.
- Leave at least 35–40% of every slide as empty whitespace."
50. "чи можеш ти перенести презентацію в мою канву? оці штуки з телефоном гарно, але картинка на самому телефоні трохи зʼїхала, і в канві можеш також додати якісь ще елементи на слайди

а ще можеш виправити ті штуки які написав що треба виправити колегам якщо вони не потребують конкретного погодження людей"
51. "мені не подобається як референси виглядають, наче не уніфіковано, чи так і потрібно шоб по нашим частинам вони окремо були? і якось їх по пунктам зроби чи шо хз, спитай у мене перед тим як робити

і ти не редагував жоден текст чи графік окрім того про який писав в роботах моїх колег правильно?"
52. "Варіант 1"

**Stage 6. Speaking script, repository and log (10–11 December 2026)**

53. "дай текст до мого слайду презентації, та давай ще на всякий випадок вступний слайд і кінцівку теж, враховуй що Each presentation is 10 minutes + 5 minutes of Q&A."
54. *[quoted Claude's draft script for my slide]* "мож скоротити трохи"
55. "давай може менше цифр бо вони і так на екрані, але трохи більше текста"
56. "а мож зробити ще гарне рідмі для репозиторію, я приєднала сюди гітхаб"
57. "Так, запуш"
58. "а що від мене ще потрібно додати окрім логу?"
59. *[attached the draft log from Chat A]* "зроби з цього і цієї переписки один аі лог і запуш в гітхаб"

## 3. What I did with the output

*Partly drafted from the chats. Add your own reasons where only the action is recorded, since only you know them.*

**Rejected or changed**

- **Rejected a self-made survey.** The AI's first ideas included surveying students. I rejected this because the course requires analysis of open datasets, so the whole study uses only data from the internet (prompt 2).
- **Changed the scope several times.** I asked for a global picture plus a short Ukrainian subsection in every part (prompt 5), an introduction for the whole paper rather than for my topic only (prompt 6), and English text (prompt 8). In December the group moved to «Ukraine as the case, Europe as the control» (prompts 28, 36).
- **Did not accept the first version as "sociological".** I asked twice whether the AI thought like a sociologist (prompts 11, 19). After the first time, the text was rebuilt in a formal research format: research question, hypotheses with criteria for support, operationalisation, limitations. After the second time, an "Alternative explanations" paragraph was added, and one explanation was tested on the data: the rise in one-off action is not only easier e-petitioning, because other one-off actions also doubled (6.7% to 13.5%).
- **Removed parts I did not need.** I questioned the two appendices (prompt 19); the presentation-ideas appendix was deleted and the replication appendix became one "Data and code availability" paragraph.
- **Set source rules.** Only free, legal, verified references stay (prompts 14, 37); I asked for a full source base with concrete links before rewriting (prompts 33–34).
- **Rejected the split reference list.** First I asked for separate lists for the Introduction and Part 4 (prompt 39). When the whole paper was assembled, the per-part lists looked inconsistent, so I asked for options before any change (prompt 51) and chose one alphabetical APA list (prompt 52).
- **Set the design rules myself.** For the paper: monochrome, print-ready tables (prompt 48). For the slides: colour taken from our website, no AI-style visual clichés, short action titles, at least a third of each slide empty (prompt 49). I pointed out that the screenshots sat off-centre inside the phone frames (prompt 50), and they were re-captured.
- **Shortened the speaking script twice** and asked for fewer numbers, since they are on the slide (prompts 54–55).

**Did myself**

- **Got the data.** The AI could not download from the ESS portal, so I registered and downloaded ESS rounds 1–11 (ESS_all.csv) myself (prompts 16–18). The October version of Part 4 was computed from this file. The December version uses the published round 6, 10 and 11 figures instead, because Ukraine's round 10 is not in the integrated file.
- **Chose the cuts.** The draft ran to 20 pages; from the AI's options I picked exactly what to shorten in 4.2–4.7 (prompts 22–24).
- **Moved the text into the group's Google Doc** and noticed that the figures did not transfer, so I asked for PNG images and captions (prompts 26–27).
- **Brought the team's review into the work** (prompt 46) and set the rule that co-authors' content is not rewritten: the AI could only reformat Parts 1–3 and list, in comments, what each author still has to change. Later I allowed only those fixes that need no decision by the author (prompt 50).
- **Decided what goes to GitHub** and when (prompts 45, 57).

**Changed the research design**

- With the group, I moved the whole study to a new design: Ukraine as the main case and Europe as a control group, to tell a common European trend from an effect of the war (prompts 28, 36). I told the AI not to copy Part 1 fully (prompt 29) and to keep the introduction structure of our Google Doc (prompt 30).
- The control group was aligned with Part 1 (10 countries, without the United Kingdom), so all ESS figures were recalculated.
- I asked for a general conclusion for the whole paper (prompts 40–41), which became the Synthesis.

**Challenged a conclusion or checked the AI's work**

- The AI wrote that "membership organisations" decline in Ukraine as in Europe. I objected that the war increased volunteer organisations and political involvement, and that fewer young people may mean fewer youth organisations (prompt 32). Result: the claim was narrowed to trade unions (the only membership item in the ESS for all years); rows for contacting politicians and volunteering were added; the 74% growth in registered charities was added to the discussion; and the limitations now say that the ESS gives shares, not the number of young people or youth organisations.
- I asked the AI to confirm that it had changed nothing in my co-authors' parts beyond what it had reported (prompt 51). It compared Parts 1–3 with the Google Doc paragraph by paragraph and listed every difference, including three it had mentioned only in passing: the H1–H3 → G1–G3 relabelling, one typo fix and the figure titles in Part 1 moved into caption lines.

**Errors noticed during the work**

- The AI proposed a new age chart that already existed in the document, and corrected itself.
- A chart showed +3.7 pp where the table said +3.6 pp, because the chart computed from rounded numbers; it was fixed.
- From Part 1 it emerged that Ukraine's ESS round 11 was fielded in 2024, not 2023; all parts now give the same dates, 30 April – 3 July 2024.
- The source search found two conflicting figures for youth volunteering in 2021 (6% vs 20%), and different counts of charitable organisations in Opendatabot and the State Statistics Service. These are flagged so that only one consistent source is cited.
- The team review found inconsistencies that the AI then fixed in the shared parts: the general hypotheses H1–H3 clashed with part hypotheses such as H1.1 (renamed G1–G3), two different reports were both cited as «OECD, 2025» (now 2025a and 2025b), and the paper's title still promised «global trends».
- Several source websites block automated access, so the AI could not read their dates; those entries say «n.d.» until the author adds the date. Two titles from thepage.ua were translated from the page address because the page itself could not be opened.
- On the slides, the first phone screenshots were cut off inside the frame and two quiz cards were captured mid-animation; both were re-captured.
- Noticed while writing this log: in the unified paper the AI removed the phrase «built on ess_participation.R from Part 4» from Part 1, assuming that Part 4 had no such script. The script did exist: the AI wrote it in Chat A for the October version of Part 4. *[to be restored, or confirmed with Solomiia]*

## 4. One claim I checked

**Claim:** the AI's first draft of Part 4 called Ukraine's ESS round 11 data "2023", as if it had been collected at the same time as in the European control countries. The group's Part 1 instead says that Ukraine's round 11 fieldwork took place in 2024.

**Source checked against:** a note on the Ukrainian ESS by an author at the University of Bergen (12 January 2026): [ESS-notat_Ukraine_12.01.26.pdf](https://ekstern.filer.uib.no/svf/ess/ESS-notat_Ukraine_12.01.26.pdf). Also the ESS round 11 survey specification, which sets the official fieldwork window as 1 February – 31 December 2023: [ESS11 survey specification](https://www.europeansocialsurvey.org/sites/default/files/2023-06/ESS11_survey_specification.pdf).

**Result:** the first draft was wrong, and the Part 1 date is correct. The note says that fieldwork in Ukraine ran from April to June 2024 and finished in July 2024, which is outside the official 2023 window. The Introduction and Part 4 now say "round 11, labelled 2023; fieldwork in Ukraine 30 April – 3 July 2024", the exact dates also used in Part 1.

*[open both links yourself before submitting, so that the check is your own]*
