MY VEGAN KITCHEN — VERSION 4.8 PATCH

WHAT'S NEW
- The app now calculates packs required automatically from the shortfall and pack size. The user can adjust pack size (for example, 3 limes per pack), but can no longer manually enter a number of packs.
- Example: 2 limes needed and pack size set to 3 automatically means 1 pack to buy; confirming the purchase adds all 3 limes to Already In.
- Shopping list pack labels now describe the contents of each pack more clearly.
- Dried herbs and spices measured in teaspoons/tablespoons are converted to estimated grams for shopping and stock tracking, rather than being shown as ml. Existing ml-based stock entries for recognised herbs and spices are migrated to grams automatically.
- Fresh coriander, parsley, basil, mint and dill measured by spoon are also estimated in grams.
- Conversion factors are practical kitchen estimates; actual product weights vary by grind, brand and how tightly a spoon is filled.

INSTALL / UPDATE
1. Extract this ZIP.
2. Upload the three files in this ZIP to the root of your existing GitHub Pages repository, replacing files with the same names: app.js, sw.js, README.txt.
3. Commit the changes to the main branch.
4. Fully close and reopen My Vegan Kitchen, or open the website in Chrome and reload it. Do not clear site data.

IMPORTANT
- Keep all other app files, styles.css, manifest.json, recipe-bank.json and icon files unchanged.
- Existing recipes, favourites, weekly plan, shopping ticks and stock are preserved. Recognised herb/spice stock quantities previously stored in ml are converted to estimated grams automatically.
