MY VEGAN KITCHEN — VERSION 4.5 PATCH

WHAT'S NEW
- Removed the Discover tab and its separate search/create tools to simplify the app.
- The This week page now has one clear button: Generate weekly meal prompt.
- The prompt button opens a small customisation form. Choose 3–7 meals, servings, preferred cooking time, recipe mix, and optional weekly notes.
- The generated prompt includes the current Already In stock quantities and the existing cookbook titles.
- The prompt asks ChatGPT to create mostly fresh recipes (online discoveries and/or original recipes), avoid repeating the built-in cookbook, and return import-ready JSON.
- The existing import flow remains. After importing, the app automatically calculates the shopping list and deducts stock already in Already In.
- My Recipes and the built-in cookbook remain available as backup/replacement meals.
- Existing recipes, favourites, weekly plan and inventory remain in the same localStorage key. Do not clear browser/app data.

INSTALL / UPDATE
1. Extract this ZIP.
2. Upload the five files in this ZIP to the root of your existing GitHub Pages repository, replacing files with the same names:
   index.html
   app.js
   sw.js
   recipe-bank.json
   README.txt
3. Commit the changes to the main branch.
4. Open or refresh My Vegan Kitchen. If the old screen remains, fully close and reopen the installed app, or open the website in Chrome and reload it. Do not clear site data.

IMPORTANT
- Keep your existing styles.css, manifest.json and icon files in the repository; they are not replaced by this patch.
- This patch preserves the existing storage key: myVeganKitchen_v1.
- The weekly prompt is copied to your clipboard where permitted. If clipboard access is blocked, the prompt appears in a text box so you can copy it manually.
