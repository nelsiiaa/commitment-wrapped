// How the Google Trends series in trends_annual.csv were extracted (6 December 2026).
// Run in the browser console on any https://trends.google.com/trends/explore page.
// For each query it requests the monthly index 2019-01 .. 2026-11 for one country and
// returns the annual mean of the SUM of the terms (terms in one query share one 0-100 scale).
async function series(terms, geo) {
  const req = {comparisonItem: terms.map(k => ({keyword: k, geo: geo, time: "2019-01-01 2026-11-30"})), category: 0, property: ""};
  const r = await fetch('/trends/api/explore?hl=uk&tz=-120&req=' + encodeURIComponent(JSON.stringify(req)));
  const w = JSON.parse((await r.text()).slice(5)).widgets.find(x => x.id === 'TIMESERIES');
  const r2 = await fetch('/trends/api/widgetdata/multiline?hl=uk&tz=-120&req=' + encodeURIComponent(JSON.stringify(w.request)) + '&token=' + w.token);
  const d = JSON.parse((await r2.text()).slice(5)).default.timelineData;
  const out = {};
  for (const p of d) { const y = new Date(p.time * 1000).getUTCFullYear(); const s = p.value.reduce((a, b) => a + b, 0); (out[y] = out[y] || []).push(s); }
  const res = {}; for (const y in out) res[y] = Math.round(10 * out[y].reduce((a, b) => a + b, 0) / out[y].length) / 10;
  return {terms, geo, annual: res};
}
// Queries used:
//  sport   UA: ["тренування","тренировки","фітнес","фитнес"]      PL: ["trening","fitness"]
//  courses UA: ["курси англійської","курсы английского","курси програмування","курсы программирования"]
//          PL: ["kurs angielskiego","kurs programowania"]
//  brands  UA and PL, one query each: ["Duolingo","Coursera","Prometheus"]  (each brand is its own column;
//          Prometheus is reported for Ukraine only, because in Poland the word refers mainly to the myth and the film)
// Example: await series(["trening","fitness"], "PL")
