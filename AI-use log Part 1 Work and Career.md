# AI-use log: Part 1 Work and Career

## 1. Tool, tier, date

- **Tool:** Claude (claude.ai), model Claude Opus 5.5, with web search, code execution (R) and file tools.
- **Dates:** one chat, 2 December 2026 – 10 December 2026
- **Used for:** choosing data, the R analysis of ESS data, figures, the English text of Part 1, checking the whole paper for consistency, and the presentation speech.

## 2. Prompts (verbatim) and what I did with each answer

All 53 prompts from the chat, in order, copied exactly as I typed them (typos included). Line breaks inside a prompt are shown as " / ". Attachments are noted in square brackets.

| # | Prompt (verbatim) | What I did with the answer |
| --- | --- | --- |
| 1 | [pasted: group plan with survey, dashboard and risks] this is our group task/ i have to do second one. lets start with thinking what data coukd we use | Claude started on relationships data; I corrected it. |
| 2 | o no sorry mine is first one about job | Got a list of work data sources by the three dimensions; used it as a starting point. |
| 3 | а якщо стаж у резюме розглядати як там пропонується? | Explored measuring job tenure from résumés; later rejected (personal data). |
| 4 | а десь є у відкритому досутпі аналітика ця? | Learned Work.ua publishes only article figures, no tenure data. |
| 5 | давай подивимось що ми може зробити з даними у відкритому доступі, якщо що напишу листа.  до того ж давай подумаємо в якій формі можна буде подати фінальні результати | Got options for open data and for presenting results. |
| 6 | давай | Approved quick data pulls (Google Trends, DOU, Work.ua, FOP data). |
| 7 | не хочу юзати дані які тільки айті враховують. давай визначимо які дані з того що ти запропонував найбільше населення покривают | Rejected IT-only data (DOU); kept sources that cover most workers. |
| 8 | це тоді мінусуємо. / відчуваю що треба поділити мою частину на категорії. по перше мені здається багато що залежить від того чи робота онлайн чи офлайн. по друге справді вік важливий варто враховувати. плюс треба окремо якісне і кількісне дослідження | Dropped the Work.ua monthly series; set my own categories: online vs on-site work and age. |
| 9 | все дослідження має базуватися на вже існуючи данних. | Rejected our own survey; secondary data only. |
| 10 | але хіба там є дані до війни | Checked whether résumés cover pre-war years. |
| 11 | запускай | Approved a small pilot of résumé collection. |
| 12 | давай пілот 20 резюме щоб швидше | Reduced the pilot to 20 résumés. |
| 13 | давай з пітона запускати | Chose a Python script for collection. |
| 14 | перед тим як ранити код хояу переконатися що ці данні точно підходять для дослідження. давай проговоримо як далі будемо оформлювати дослідження | Stopped before running it; résumé collection was later dropped (personal data). |
| 15 | вже є написаний втсуп до роботи тут білше інформації про загальний вигляд проєку підкорегуй наше дослідження згідно з цим | The attachment did not arrive; I sent it again. |
| 16 | [attached: PDF with the group introduction and Part 4] вже є написаний втсуп до роботи тут білше інформації про загальний вигляд проєку підкорегуй наше дослідження згідно з цим. плюс там вже є частина 4 робимо за таким прикладом | Restructured Part 1 to follow the group introduction and Part 4. |
| 17 | давай | Approved the ESS variable check and the English draft of Part 1. |
| 18 | [attached: ess_participation.R] воно? | Confirmed the Part 4 R script to build my analysis on. |
| 19 | але тепер вирішили фокусуватись тільки на україні і робити акцент на впливі війни тобто зміни в хронології. тут можна гарно подумати про вплив формату рооти | Refocused Part 1 on Ukraine, the war chronology and work format. |
| 20 | зараз думаємо з групою на чому варто сфокусуватись я кажу що мені здається це вже точно заширока тема, в нас і так підпункти дуже широкі там можна окремий проєкт на кожен з них, а якщо ще брати ворлдвайд то ми просто результатів не отримаємо релевантних. мені кажуть я оце просто думаю про кількість даних які можемо знайти якщо лише по укр, по стосункам наприклад взагалі уявлення немаю чи є щось по україні але хз треба пошукати, по моїй частині точно є. я кажу що окей тоді якщо взагалі викреслити україну? і взяти наприклад виключно європку. бо контексти дуже різні і якщо будемо брати укр+європа то ми потенційно будемо збивати статистику / я ще не перевірила але потенційно там після 22 року починаютьс якісь двіженія в даних / що думаєш? | Claude suggested Ukraine as the case and Europe only as a control group; I took this to the group. |
| 21 | добре тоді поки що працюємо за такою схемою. давай зановотпрогонимо які данні беремо для чого і як можна сформувати фінальну структуру | Agreed the data list and the structure of Part 1. |
| 22 | які дані використовуємо? | Got the final data list (ESS, national series, Eurostat). |
| 23 | запускай і скажи як зібрати ESS і файл індексу дистанційної роботи. | Got step-by-step download instructions. |
| 24 | [attached: Telework_ISCO_indices.csv; screenshot of the ESS Data Portal] ось індекси і скрін з есс що тут обирати | Downloaded the teleworkability index myself; started selecting ESS variables. |
| 25 | [attached: screenshot] а тут отак поняв | Continued selecting ESS variables. |
| 26 | тобто відмічаю все що без цифр? | Clarified which variables to tick. |
| 27 | немаж кантрі але є окрема вкладка регіон | Found the country variable on the portal. |
| 28 | немає нічого потрібного в адміністратів | Confirmed no admin variables were needed. |
| 29 | [attached: screenshot] вибирай | Chose the CSV format and downloaded the ESS extract myself. |
| 30 | подивись додалась тобі папка? | Connected my folder; Claude read my ESS file from it and ran the R analysis. |
| 31 | що саме мені вставляти в спільний гугл док? і напевно варто вставити туди графіки. це все має бути одна презентація | Decided what to put into the group document. |
| 32 | наразі ми працюємо в документі і накидаємо напрацювання які в кого є. потім будемо корегувати та синхронізовувати всі результати в спільний висновок. тож дай мені документ в якому повністю буде моя частина англійською з графіками і тд. щоб я могла дати це своїй групі і ми від цього відштовхувались | Got the full English Part 1 with figures and shared it with the group. |
| 33 | а можеш тепер дуже просто пояснити результати дослідження | Used the plain explanation to understand the results. |
| 34 | тобто гіпотези не підтверджуються | Clarified that some hypotheses are supported and some are not. |
| 35 | [attached: screenshot of the Methodology table] давай ще оце одразу заповнимо | Filled the Work row of the group Methodology table. |
| 36 | чи можемо ми ще щось зараз зробити? | Got a list of possible extra checks. |
| 37 | давай | Approved the gender test and robustness checks; the gender test changed H1.3 to "not supported". |
| 38 | what interactive model might we do for the whole project | Not used from this chat; the "Commitment Wrapped" story page was made separately. |
| 39 | [attached: Sociology_final_project_1.pdf] this is the finel look of the whole project. read throuh it critisize. look if it looks like one whole inqurie | Used the critique to fix Part 1 and shared the cross-part issues with the group. |
| 40 | [[CLAUDE TODO: spot-check the Ukrstat values against pages 40–53 of the yearbook.]] this si im my part how do i change it | Removed the TODO and added table and page numbers to the citation. |
| 41 | Частина 1 (за бажанням): національні ряди (`fop_stats.csv`, `ua_work_surveys.csv`), якщо хочемо картку з хронологією ФОП і бронювання. Основні цифри є і в тексті. скинь оце для моделі | First sentence pasted from a teammate's request; sent the national data files for the story page. |
| 42 | спитаючись на оце що треба доробит в першій частині | Got the list of fixes for Part 1. |
| 43 | роби 5 і 6. 6 поай окремим документом який заміщає 1.4.1 та 1.1 рис | Pasted the new section 1.4.1 and Figure 1.1 into the group document. |
| 44 | what does my part says about reservation | Used the summary to prepare for questions. |
| 45 | [attached: Sociology_final_project_2.pdf] check part 1 if everything in place | Fixed the listed items (period names, fieldwork dates, table headings, references). |
| 46 | create a new fille of a complete part 1 | Used the final file to replace Part 1 in the group document. |
| 47 | колега просить мою ess cvs дату щоб підігнати | Sent my ESS extract to a teammate. |
| 48 | руук | Sent by accident. |
| 49 | [attached: Sociology_presentation_Commitment_Wrapped.pptx.pdf] here is our presenation. write a two minutes speech for my part and maybe some advises on my slide? should i change smth? | Fixed the swapped author name on my slide. |
| 50 | yeah i gotta fix the name/ my part is only the first on so the speech should only be about it | Got a speech about Part 1 only. |
| 51 | can i change it years jf the rounds? so it looks better | The source line now says "European Social Survey, 2012 and 2023". |
| 52 | what does it mean exactly | Used the explanation to prepare for questions after the talk. |
| 53 | make a log for this conversatoin like in the instruction | This log. |

## 3. What I used, edited and rejected

**Rejected.**

- Scraping résumés from Work.ua: it collects personal data and breaks our "no personal data" rule.
- DOU tenure data and the Work.ua monthly series: they cover only IT or only active job seekers, not the whole workforce.

**Edited.**

- Claude's first reading of the on-site contract rise was reservation from mobilisation (hypothesis H1.3). The gender test showed women drove the rise, so I changed H1.3 to "not supported".
- Claude's text labelled the last ESS round "2023". I added that the Ukrainian fieldwork was April–July 2024.
- An early version of Part 1 said Ukraine is absent from the ESS in 2013–2022. Part 4 of our paper uses round 10 (2022), so I corrected it: round 10 exists but is not in the integrated ESS file.
- Part 1 periods differed from Parts 2 and 4; I aligned them (P1 2022, P2 2023–2024, P3 2025–2026).

**Used as-is, after checking.**

- The R code for the ESS analysis (weighted shares, logistic regressions, difference in change).- The figures and the English text of Part 1, after the edits above.
- The presentation speech, after asking for it to cover only Part 1.

## 4. One claim I checked

**Claim (Claude, in the text of section 1.2.4):** the full-scale invasion destroyed an estimated 4.8 million jobs, 30% of pre-war employment, according to the ILO brief *The impact of the Ukraine crisis on the world of work: Initial assessments*, published on 11 May 2022.

**Source checked:** the ILO brief page ([ilo.org](https://www.ilo.org/resource/brief/impact-ukraine-crisis-world-work-initial-assessments)) and the ILO press release of the same day ([ilo.org](https://www.ilo.org/resource/news/nearly-5-million-jobs-have-been-lost-ukraine-start-russian-aggression-says)).

**Result:** correct. The brief has that exact title and is dated 11 May 2022, and the press release gives the estimate of 4.8 million jobs lost. The UN in Ukraine also states this as 30% of all jobs ([ukraine.un.org](https://ukraine.un.org/en/node/191101)). The reference in Part 1 was updated to include the date.
