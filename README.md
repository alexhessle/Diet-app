# Sourceplate

A food and training tracker that shows its working. You enter your body, your everyday activity and how you train, and
Sourceplate works out calories and macros from published formulas. The targets and advice link to the studies and guidelines behind them.

![Four screens from Sourceplate: Home, the food log, weight trend and training](docs/screens.png)

*Screens show made-up sample data.*

## What it does

- **Home.** The app opens on one screen for the day: the next step (a meal or today's workout) with a button that starts it,
  what is left to eat, the day as a checklist, weight, the last seven days and a link to every other page.
- **Daily targets.** Resting energy by Mifflin–St Jeor, plus activity and training by MET values, adjusted for cutting,
  maintaining or building. Optional calorie cycling between training days and rest days.
- **Meals.** Type what you ate, like `2 eggs, 100 g bread and 2 dl milk`, and add it all at once. Plain text matching, no AI.
  Or search about 7,000 foods, your own foods, recipes and earlier meals. Your usual meals for the time of day are one tap
  away, and the app shows what is left today and suggests foods that fill the gap.
- **Weight.** A seven-day trend instead of the daily noise, and a weekly check-in that compares your real pace with the
  target and suggests a change.
- **Measured expenditure.** After two weeks of weigh-ins and at least ten logged days, it works out what you actually
  burn from intake and weight change.
- **Training.** Programs, sets and reps, and progression per exercise. Paste a program as text, one exercise per line. A
  workout you have started is kept if the phone closes the app.
- **Sources.** 53 numbered references, listed in the app.
- **A way in.** The first visit says what the app does. Add `?sample` to the address to look around four weeks of made-up
  data. Nothing is read from or saved to the browser in that mode.

## Try it

Open it at [sourceplate.netlify.app](https://sourceplate.netlify.app), or go straight to
[four weeks of sample data](https://sourceplate.netlify.app/?sample).

To run it locally there is nothing to install or build. Serve the folder and open it in a browser:

```bash
git clone https://github.com/alexhessle/Diet-app.git
cd Diet-app
python3 -m http.server 8000   # then open http://localhost:8000, or http://localhost:8000/?sample
```

On a phone it can be added to the home screen, and it keeps working offline after the first visit.

## How it is built

- One HTML file with plain JavaScript and CSS. No framework, no dependencies, no build step.
- A service worker (`sw.js`) and a web manifest make it installable and usable offline.
- Small animations show what changed: a saved meal shrinks into its row or into the day's ring, the numbers roll to their new
  value, and the ring draws a tick when the day's target is met. They use CSS and the Web Animations API, and are off when
  the device asks for reduced motion.
- Data stays in the browser's local storage, with export and import for backup and a reminder when a backup is due. There is
  no account and no server.
- The food table (`foods.json`) is an extract of the German food composition table Bundeslebensmittelschlüssel (BLS) 4.0 by the
  Max Rubner-Institut, [blsdb.de](https://www.blsdb.de), licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Values are rounded to 0.1 g and calories are recalculated with the
  EU conversion factors. `tools/build_foods.py` makes the file from the npm package `@thereforejs/foods`.
- The app was first written in Swedish. Data and backups from that version still load: meal types and built-in food and
  exercise names are translated when they are read, and the numbers stay the same.
- The code also has a photo-based meal analysis, which only works when the app runs inside Claude. It is switched off in
  this version.

## Good to know

- Built by Alex Hessle with AI coding tools.
- There are no automated tests yet.
- Sourceplate does not replace a dietitian or a doctor.

No license is granted for reuse at the moment.
