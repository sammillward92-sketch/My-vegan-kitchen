MY VEGAN KITCHEN — VERSION 3 (FREE AUTOMATIC WEEKLY MENU)

WHAT'S NEW
- GitHub Actions publishes a new seven-dinner menu every Sunday at 07:17 UK time.
- The app checks weekly-plan.json whenever it opens and loads a new week automatically.
- Replace any day with a recipe from your saved cookbook or the built-in recipe bank.
- Surprise me selects an alternative automatically.
- The combined shopping list is recalculated after every replacement.
- Existing saved recipes are preserved using the same localStorage key as Version 2.
- The service worker is updated to v3 and checks online for fresh files/menu data.

IMPORTANT FREE-SERVICE LIMITATION
This version does not call a paid AI API. The automatic Sunday schedule rotates through 24 complete, pre-written vegan recipes in recipe-bank.json. It avoids repeating a recipe until the bank has been used. After the pool is exhausted, it starts another rotation. To expand the pool, add more complete recipe objects to recipe-bank.json. New AI-created recipes can still be generated in ChatGPT and imported manually.

GITHUB SETUP (ONE-TIME)
1. Open your existing public repository: my-vegan-kitchen.
2. Upload and replace the files in this folder at the repository root. Keep the .github/workflows/weekly-menu.yml path exactly as shown; on GitHub, enable viewing hidden files if necessary.
3. Commit the changes to the main branch.
4. Open the repository's Actions tab. Enable workflows if GitHub asks.
5. Select "Publish weekly vegan menu" and press Run workflow once to test it immediately.
6. Wait for the run to finish successfully. It creates weekly-plan.json and recipe-history.json automatically.
7. Open your installed My Vegan Kitchen app while online. It checks for the new plan and loads it.

SCHEDULE
The workflow is set to Sunday 07:17 in Europe/London. GitHub scheduled workflows can be delayed during busy periods. The app fetches the published plan when opened; it cannot silently refresh while fully closed on Android.

MEAL REPLACEMENT
On This week, tap Replace beside any day. Choose a recipe from your saved cookbook or the built-in recipe library, or tap Surprise me. The selected recipe is saved to your cookbook and the shopping list recalculates. Your other six days are not changed.

DATA SAFETY
The app keeps the same localStorage key (myVeganKitchen_v1), so saved recipes and favourites from Version 2 remain. Do not clear Chrome site storage. Weekly plan data is stored separately from your saved cookbook.

FILES
- index.html, styles.css, app.js, manifest.json, sw.js, icons
- recipe-bank.json: the free built-in recipe collection
- generate_week.py: chooses seven recipes and updates the rotation
- .github/workflows/weekly-menu.yml: Sunday automation
- weekly-plan.json and recipe-history.json: created by the first workflow run
