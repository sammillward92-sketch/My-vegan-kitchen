MY VEGAN KITCHEN — VERSION 4.13 PATCH

Included files: app.js, index.html, sw.js, README.txt

NEW IN 4.13
1. Cook Along now offers a Keep screen awake toggle. It uses the browser Screen Wake Lock API where supported and releases the lock when Cook Along closes or finishes. Android/browser restrictions may still prevent it in some circumstances.
2. Prepare ingredients first opens a scaled ingredient checklist for the selected portion count. Tick off ingredients as you measure, wash, peel and chop them, then start Cook Along when ready.
3. Weekly meal prompts now use the entered weekly shopping budget to adjust how strongly Inventory influences the meal choices. A tight budget gives Inventory greater priority; a comfortable or unset budget prioritises variety and new discoveries. Inventory never dictates every meal.
4. Preparation mode now shows a specific advance-preparation instruction beside each ingredient (for example, peel and grate, finely dice, slice, drain and rinse). New weekly prompts request a matching ingredientPrep entry for every ingredient. Older recipes without these details remain usable and show a note to check the recipe steps.

INSTALL
Upload and replace app.js, index.html and sw.js in the root of your GitHub Pages repository. README.txt is for reference and does not need to be uploaded. Commit the changes to main.

DATA SAFETY
This update keeps the existing localStorage key myVeganKitchen_v1 and does not clear or migrate your saved recipes, weekly plan, Inventory, favourites or leftovers. Do not clear browser storage or uninstall the app.


Version 4.14 – Multiple kitchen timers
Cook Along now supports multiple independent timers at once. Start the suggested timer for a timed recipe step, or add named timers such as rice, vegetables and tofu with your own durations. Timers continue while you move between recipe steps, show separate countdowns, vibrate when finished where Android/browser support is available, and can be removed individually. Existing recipes, inventory and settings remain stored under the same myVeganKitchen_v1 localStorage key.
