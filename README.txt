MY VEGAN KITCHEN — FREE ANDROID-FRIENDLY APP (PWA)

FEATURES
- Personal vegan recipe library saved in this browser on this device.
- Search saved recipes and mark favourites.
- Discover online recipe ideas through web search.
- Create new recipes using ChatGPT (opens ChatGPT; no paid API key required).
- Cook-along mode: one step at a time, progress bar and suggested timers.
- Import a weekly meal plan, save all recipes and build a grouped shopping list.
- Installable on Android once hosted on an HTTPS website.

IMPORTANT
This is a free-first starter app. It does not automatically connect to ChatGPT or synchronise across devices. Your existing Sunday ChatGPT plan remains the source of the weekly recipes. Import the plan using the JSON format below. Ingredient lines are grouped into categories but not intelligently quantity-merged, so review the list before ordering. Browser data can be lost if site data is cleared; a backup/export feature is a sensible next addition.

INSTALL ON ANDROID
The app needs to be hosted at an HTTPS address for PWA installation. One free option is GitHub Pages:
1. Sign in or create a GitHub account.
2. Create a new public repository called my-vegan-kitchen.
3. Upload every file in this folder to the repository root.
4. Open repository Settings > Pages.
5. Under Build and deployment, select Deploy from a branch, choose main and /(root), then Save.
6. Wait for GitHub Pages to publish your site. Open the HTTPS address in Chrome on your Android phone.
7. In Chrome's three-dot menu choose Install app or Add to Home screen.

WEEKLY IMPORT
In this ChatGPT conversation, ask:
“Give me this week's seven vegan dinners in My Vegan Kitchen import JSON format. Include exact ingredients as an array of strings and numbered cooking steps as an array of strings. Each recipe must have title, servings, time, description, category, ingredients and steps. Return valid JSON only.”
Copy the JSON answer. In the app choose This week > Import weekly plan, paste it and tap Import plan.

EXPECTED JSON SHAPE
{
  "meals": [
    {
      "day": "Monday",
      "recipe": {
        "title": "Creamy chickpea curry",
        "servings": 4,
        "time": "30 minutes",
        "description": "A comforting coconut curry.",
        "category": "Curry",
        "ingredients": ["2 tins chickpeas, drained", "1 onion, diced", "400ml coconut milk"],
        "steps": ["Fry the onion for 5 minutes (5 min).", "Add chickpeas and coconut milk, then simmer for 15 minutes (15 min)."]
      }
    }
  ]
}

UPDATE EXISTING GITHUB PAGES APP
1. Unzip the updated package.
2. Open your GitHub repository in a browser.
3. Choose Add file > Upload files.
4. Upload/replace all files from the unzipped folder, including app.js, index.html, styles.css, sw.js, manifest.json and icons.
5. Commit the changes to the main branch.
6. Wait a minute, then close and reopen the installed app. The service worker cache version has been updated to v2.
