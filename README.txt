My Vegan Kitchen — Version 4.11 update

Changes:
- Adds a Saved leftovers section to the weekly planner.
- When you mark a planned meal as cooked, the app asks how many portions you saved (0 to the recipe's stated yield). Saved portions are tracked separately from uncooked Inventory.
- Tap Use 1 as you eat a saved portion, or remove the leftover entry when it is finished.
- Recipe pages now have a Portions selector. Ingredient quantities scale automatically, with 4 portions selected by default. The saved recipe itself is not changed.
- Shopping-list calculation checked: it combines ingredients for all uncooked planned meals, subtracts matching quantities already in Inventory, and only shows the remaining shortfall. Confirmed purchases are added back to Inventory.
- Keeps the existing localStorage key and existing saved recipes, inventory, weekly plans, favourites and shopping data. No reset or data migration is performed.

Install:
Upload app.js, index.html, sw.js and README.txt to the root of your existing GitHub repository, replacing those files, then commit to main. Keep styles.css, recipe-bank.json, manifest.json, icons and all other files unchanged. Do not clear browser storage or uninstall the app.
