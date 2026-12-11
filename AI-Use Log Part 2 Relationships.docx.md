# **AI-Use Log: Part 2 Relationships, Sociology final project**

Dec 11, 2026 · Mariia Skalska

Assignment: Part 2 (Relationships) of the group project "Easy In, Easy Out: Is Long-Term Commitment Disappearing or Changing Form?" (Sociology, Kyiv School of Economics, 2026/2027): research question, literature, data and methods, results, discussion, limitations and conclusions on romantic commitment in wartime Ukraine, compared with Europe.

*One continuous chat over several days, so item 2 lists every prompt in order rather than a single exchange. Prompts 6 and 7 were comments I left in the Claude Doc, not chat messages.*

## **1\. Tool / tier / date**

Claude (claude.ai, model Claude Opus 5.5), \[plan: Pro Paid\]. One conversation from 5 to 11 December 2026 (5 December from about 22:00; 6 December about 10:50–17:20; 7 December about 12:50–15:00; 11 December for this log; Kyiv time). Claude worked in its cloud workspace: it searched the web (Opendatabot, Ministry of Justice and Eurostat figures, surveys, news), ran Python on my Google Trends exports and on ESS round 6 and 11 microdata, wrote the text, tables and charts of Part 2 in a Claude Doc, and exported it as a Word file. It also wrote a CSV that recomputes every derived figure and wrote this log, using my earlier AI-use log as the template.

## **2\. Exact prompts used (verbatim, in order)**

Typos are left as typed. Uploaded files are named in square brackets; prompts 18 and 20 were uploads with no text.

1. “\[uploaded attachment.txt: our group's project plan, in Ukrainian\] Detailed info for the second part(relationships) Ukraine ONLY, with sources, good data analysis  
   SHOULD BE IN ENGLISH, Can find data in open data bot (as an example)”  
2. “I want you to include data from ESS, if there’s any. Compare the main findings to Europe, add limitations, discussion and conclusions”  
3. “\[uploaded Онлайн-знайомства\_під\_звуки\_сирен.pdf\] This is a very small study that I did for another course, related to dating cultures online, could be added to this project, I think”  
4. “\[uploaded Google Trends export time\_series\_UA\_20211206-1050\_20261206-1050.csv\] here's the csv from google trends, that includes dating, online marriage, online divorce, ghosting, situationship. can you add these to the doc as well”  
5. “\[uploaded Google Trends export time\_series\_UA\_20211206-1100\_20261206-1100.csv\] here's another csv that i want you to add, it has marriage, divorce, relationships”  
6. *(doc comment on the heading “Proposed survey module: relationships”)* “@Claude remove this part”  
7. *(doc comment on the November 2026 search spike)* “@Claude could be either that widows were allowed to marry online in Sep 2026 or that sign language interpreters were added to the services in Oct 2026”  
8. “change all of the spelling to US standart”  
9. “create a separate csv, where you validate all of the calculations you did for this doc”  
10. “\[uploaded Sociology\_final\_project.pdf\] format the main doc, so that it looks similar to this one”  
11. “https\://www\.bbc.com/ukrainian/articles/c15zx1d4v2ko can you add this article as one of the possible explanations for high divorce numbers in 2024”  
12. “are there any big outliers that I should know about”  
13. *(answering the AI’s offer to add an outlier note and soften the ghosting wording)* “yep”  
14. “can you export the main doc for me”  
15. “\[uploaded Sociology\_final\_project\_1.pdf\] can you fix part 2, so that it matches other parts  
    ONLY PART 2  
    Coherence problems in the design  
    The periods don't match. Parts 2 and 4 use P1 \= 2022, P2 \= 2023–24, P3 \= 2025–26, and Part 4 even says "Periods follow the logic of Parts 1–2". Part 1 uses P1 \= Feb–Jun 2022 and P3 \= from May 2024\. Part 3 has no periods at all (it only compares 2021 with 2025). Part 1 is the outlier, so I'd change our part to match.  
    "H1" is tested in two different ways:  
    Part 1 tests it as a generational (age) effect.  
    Parts 2–4 count "Ukraine moves together with Europe" as support for H1.  
    A shared European trend isn't the same as a cultural or generational shift. The Synthesis mixes the two. Either define H1 once in the Introduction, or say openly that Parts 2–4 test only its "common trend" side.  
    "Difference in change" means different things in different parts:  
    Parts 1 and 4: 10 ESS countries.  
    Part 2: EU-27, and it compares levels, not changes (Ukraine 2025 vs EU 2023).  
    Part 3: Poland, from Google Trends.  
    The "Against Europe" column in Table S.1 puts these side by side as if they were comparable. Add a column naming the control and data type for each sphere, or a footnote.  
    Interviews vs "open secondary data only". Part 2 uses 9 pilot interviews (Stetsenko et al., 2026). That is acceptable as an existing study, but the general Methodology and ethics statement must mention it. Also disclose that Skalska is a co-author of that study.  
    H1.1 vs H1 naming. "H1.1" looks like a sub-hypothesis of general H1, but it actually means Part 1, hypothesis 1\. Rename the general hypotheses (e.g. G1–G3 or HC/HS/HT).  
    The title promises "Global Trends" that the paper no longer delivers. Change it to something like "…Evidence from Wartime Ukraine against European Trends".  
    Smaller analytical issues  
    Part 3, reading. The "doubled" claim (8% → 17%) uses 2020 as the baseline, but Part 3 itself calls 2020 distorted by COVID. Measured from 2018, daily reading went from 11% to 17%.  
    Part 3, Table 3.1. The "difference in change" column subtracts percentage changes but labels them "pp". The Coursera value of −129 comes from a base of 4.3, so it is meaningless. Drop it or mark it n/a.  
    Synthesis overgeneralises Part 1\. "Workers invest more in their skills" holds only for remote-capable workers. The overall training effect is not significant (OR 1.15).  
    Formatting differs by part. Heading levels, table fonts (Part 4 uses smaller ones), caption placement, "Status" vs "Status (preliminary)", and Part 4's italic lead paragraph all vary. Figure 4.1 is hard to read.  
    Check the course AI-use log requirement. There is an AI-Log guide among the project files, and the TODO markers show AI was used.  
    What I can do now  
    Part 1: I can fix it in the doc: align the periods with Parts 2 and 4, correct the round 10 wording and the 2012/2013 label, and remove "(draft)" and the TODO.  
    Part 2: I can try to run the missing ESS analysis (marital status and social contacts, same control group). That works only if those variables are in our extract; otherwise someone needs to re-download them.”  
16. “Can you analyze the ESS data in part 2 (previously CLAUDE TODO)”  
17. “\[uploaded ESS\_part4\_civic\_participation.csv\] Here's the ESS data”  
18. “\[uploaded ESS\_work\_extract.zip\]”  
19. “you need ess6 and ess11, right?”  
20. “\[uploaded ESS6e02\_7.zip and ESS11e04\_2.zip\]”  
21. “@https\://claude.ai/artifact/6WBPcFYiVfMHhRc2qQCyRN Create an AI log using this one as a template, and then let me export it as a document”

## **3\. What I did with the output**

Not a single accept/reject. Each follow-up prompt extended or tested the first draft, and three of them changed the headline findings.

* **Accepted the first draft as a base, then widened it (prompt 2).** The first draft used only Ukrainian data. I asked for the ESS, a comparison with Europe and the closing sections, so that Part 2 answers the paper's question of trend versus war.  
* **Added my own data (prompts 3–5).** I gave the AI a pilot interview study I co-authored for another course and two Google Trends exports I extracted myself. The AI coded the interviews into a findings table and analyzed the search series.  
* **Corrected the AI's reading of the search data (prompt 7).** The AI could not explain the November 2026 spike in marriage searches; I suggested two Diia service changes, and the doc now lists them as unconfirmed candidates.  
* **Removed what I did not need (prompt 6).** I deleted the AI's proposed survey questionnaire from Part 2\.  
* **Required a check of every calculation (prompt 9).** The checks file recomputed 70 figures and found three small errors (court divorces −8% not −9%, the EU COVID dip −26% not −25%, and the share of empty months for "situationship"). All three were corrected in the doc; the file now holds 82 checks.  
* **Asked about outliers before trusting the numbers (prompts 12–13).** This showed that the jump in Kyiv marriages is probably an artifact of online registration and that one month inflated the ghosting figure, so "tripled" became "more than doubled".  
* **Made Part 2 consistent with the rest of the paper (prompts 10, 15).** After our group's review, the Europe comparison became a true difference in change (2021→2023) instead of a comparison of levels. This changed a finding: on World Bank figures, Ukrainian fertility fell about as much as the EU's, so part of the fall in births reflects the emigration of women. I also added the ethics note and the disclosure that I co-authored the interview study.  
* **Caught an invented citation.** During the coherence fix, the AI found that it had cited an author ("Verdoes, 2026") that it had not verified; it replaced the citation with the University of Bergen note the figure came from.  
* **Added a journalistic source (prompt 11).** The AI could not open the BBC page itself and used other outlets' coverage of the same article; it is labeled as an interpretation, not a tested cause.  
* **Supplied the right ESS files (prompts 16–20).** The first two files I uploaded did not contain the relationship variables; with the full ESS round 6 and 11 files, the AI ran the same design as Parts 1 and 4\. It flagged one implausible result (never-married Ukrainians aged 60+ rising from 2.4% to 11.0%) as a likely coding difference and left it out.

I used the text, tables, charts and calculations as produced, apart from the changes above. One open point: the rest of the paper uses British spelling, while Part 2 is now in US spelling at my request (prompt 8).

## **4\. One claim I checked**

**Claim:** the AI stated that in 2023 the EU-27 had 4.0 marriages and 2.0 divorces per 1,000 people, with the highest marriage rate in Romania (5.8) and the highest divorce rate in Latvia (2.8). These are the European values in Table 2.5 of Part 2\.

**Source checked against:** Eurostat, Statistics Explained, [Marriage and divorce statistics](https://ec.europa.eu/eurostat/statistics-explained/index.php/Marriage_and_divorce_statistics) (data extracted in March 2025; datasets demo\_nind and demo\_ndivind).

**Result:** the article gives 4.0 marriages and 2.0 divorces per 1,000 persons for the EU in 2023, Romania (5.8) and Latvia (5.6) as the highest marriage rates, and Latvia (2.8), Lithuania (2.5) and Finland (2.1) as the highest divorce rates. The claim holds. The 2021 EU values in the same table (3.9 and 1.7) come from a news report of an earlier Eurostat release, not from this page, and should be checked in the Eurostat database before submission.