# Commitment Wrapped: Easy in, easy out?

**Is long-term commitment in Ukraine disappearing or changing form, and is it a European trend or an effect of the war?**

An interactive companion to our sociology course project at the Kyiv School of Economics (2026/27). The findings are told as a phone story in the style of a year-end "Wrapped", with a longer research brief for readers who want the method and the charts.

**[Open the story →](https://nelsiiaa.github.io/commitment-wrapped/)** · **[Read the research brief →](https://nelsiiaa.github.io/commitment-wrapped/brief.html)**

![Five cards from the story: the opening card, work, a quiz about divorces, party attachment and the summary](assets/preview.png)

## The answer in one line

Not "easy in, easy out". Ukrainians commit quickly and in new forms, and are often held in place by circumstances. Commitment did not disappear during the war. It moved to shorter, more personal and more portable ties.

## What we found

| Sphere | Commitment moved from → to | Mainly |
|---|---|---|
| Work | the employer → one's own skills | war |
| Relationships | children → the partner | war and trend |
| Hobbies and learning | place-bound → portable | war and trend |
| Civic life | membership → personal action | war |

- **Work.** Unlimited contracts held up (81.7% → 87.8%, slightly above Europe), and remote-capable workers raised job-related training by 11.9 percentage points while Europe did not change.
- **Relationships.** A wedding boom in 2022 was followed by a divorce peak in 2024. Births kept falling, and far more married couples lived apart.
- **Hobbies and learning.** Sport searches fell by a third in Ukraine while they rose 14% in Poland. Interest in courses fell in both countries, and those who kept learning finished courses more often.
- **Civic life.** Volunteering rose 9.3 percentage points beyond Europe and then faded. Closeness to a party fell from 42% to 10% while Europe stayed near 46%. Help moved to personal fundraising.

Where age groups could be compared, the wartime change was the same for young and old: a period effect of the war, not a new generation.

## How we measured it

The core tool is the **difference in change**: the change in Ukraine minus the change in a European control over the same years. A similar change means a common trend. A larger Ukrainian change, timed with the war, points to the war.

| Part | Ukrainian data | European control |
|---|---|---|
| 1. Work | ESS rounds 6 and 11, national series | 10 ESS countries |
| 2. Relationships | registry and court data, ESS, surveys | EU-27 (registry), 10 ESS countries |
| 3. Hobbies and learning | Google Trends, reading survey, Prometheus | Poland |
| 4. Civic life | ESS rounds 6, 10 and 11, giving surveys | 10 ESS countries |

The ten ESS control countries are Belgium, Switzerland, Finland, France, Hungary, Ireland, the Netherlands, Norway, Portugal and Slovenia. We tested three explanations: values shift everywhere (G1), the war creates instability (G2), and commitment changes form (G3).

## What's in this repository

```
index.html                  the Wrapped story: 13 cards, two of them quizzes
brief.html                  the research brief with interactive charts and data tables
data/ess_part4.json         ESS figures used in Part 4 (Ukraine and the 10-country mean, rounds 6, 10 and 11)
data/part3_google_trends.*  Google Trends series behind Part 3 (Ukraine vs Poland, 2019–2025), with a note on terms
AI-use log Part 1–4 *.md    AI-use logs of the authors, as the course requires
assets/                     images for this README
```

Both pages are single HTML files with no build step and no JavaScript libraries. The only thing loaded from outside is the Archivo font from Google Fonts.

**Using the story.** Cards advance on their own. Tap or swipe to move, use the arrow keys on a computer, and answer the quiz cards to reveal the result.

**Running it locally.** Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

Then go to <http://localhost:8000>.

## Team

| Part | Author |
|---|---|
| Introduction, Part 4 (civic life), synthesis | Anastasiia Mostova |
| Part 1 (work and career) | Solomiia Polunets |
| Part 2 (relationships) | Mariia Skalska |
| Part 3 (hobbies and learning) | Mykola Sukhinin |

## Data and limitations

The European Social Survey is available from the [ESS Data Portal](https://ess.sikt.no/). Other sources (Eurostat, the Ministry of Justice via Opendatabot, Google Trends, national surveys) are listed in the brief and in the paper.

Each sphere uses a different control and data type, so the numbers are compared within a sphere, not across spheres. Ukrainian surveys do not cover refugees abroad, soldiers or occupied territories. Search interest measures attention, not behaviour.
