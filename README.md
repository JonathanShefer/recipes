<h1 align="center">My Recipes</h1>

<p align="center">
  A personal recipe app that answers one question: <b>what can I cook today with what I have?</b>
</p>

<p align="center">
  <a href="https://jonathanshefer.github.io/recipes/"><b>Open the app</b></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/JavaScript-vanilla-F7DF1E?logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/PWA-works_offline-5A0FC8" alt="PWA">
  <img src="https://img.shields.io/badge/Python-data_build-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GitHub_Pages-hosted-222222?logo=github&logoColor=white" alt="GitHub Pages">
</p>

![Recipe app home screen](docs/home.jpg)

## What it does

- **76 recipes** with ingredients, steps, preparation and cooking time, difficulty, calories and protein per serving.
- **"Tell it what is in the fridge."** Type the ingredients you have and the app ranks the recipes you can make.
  Each ingredient has a commonness rank (basic, common, special, rare) and a role (main or flavor), and
  interchangeable ingredients are grouped, so a recipe is still offered when a substitute is available.
- **Search and filters** by name, ingredient, category and cooking method.
- **Favorites and a shopping list.**
- **Installable and offline.** A web app with a service worker, so it opens like a native app on a phone.

The interface is in Hebrew.

## How it is built

| Part | Content |
| --- | --- |
| `index.html` | The whole app: one page, plain JavaScript, no framework and no backend |
| `rank.js` | Ingredient commonness ranks and substitution groups used by the fridge matcher |
| `data/recipes.json` | The recipe database (source of truth) |
| `build.py` | Builds `data.js` from the JSON |
| `merge.py` | Merges and validates new recipes into the database |
| `sw.js`, `manifest.webmanifest` | Offline support and install |

## Run locally

```bash
python3 build.py              # rebuild data.js after editing data/recipes.json
python3 -m http.server 8000   # then open http://localhost:8000
```

## How it was built

A personal project built with AI-assisted development (Claude Code), used daily in my own kitchen.

## Contact

Jonathan Shefer - [jonathan.shefer@gmail.com](mailto:jonathan.shefer@gmail.com) |
[LinkedIn](https://www.linkedin.com/in/jonathan-shefer-5720033b9)
