MY VEGAN KITCHEN — VERSION 5.0.0

VERSION 5.0.0 — RECIPE INTELLIGENCE FOUNDATION
- Recipe adjustment prompts now use a structured recipe-engineering brief covering complete substitutions, sauce balance, moisture, ingredient behaviour, cooking order/timings, UK quantities and a final consistency check.
- Targeted adjustment imports validate the selected planner slot, meal type, portions, ingredient list, method and ingredient-preparation list before changing anything.
- Each adjusted recipe is saved as a personal version in a recipe family. The original recipe remains available and unchanged.
- Recipe details show the version history. An older version can be viewed or applied to the currently selected uncooked planner meal. Applying a version recalculates shopping needs and clears stale shopping ticks and price research.
- Added full JSON backup and restore for recipes, meal plan, Inventory, favourites, shopping settings, cooked history and leftovers. Restore requires confirmation because it replaces the current on-device data.
- Kept the existing localStorage key myVeganKitchen_v1 so existing installations retain their data.
- Updated the service-worker cache name to v5.0.0 so installed PWAs fetch the new build.

IMPORTANT LIMITATION
- Recipe intelligence remains ChatGPT-assisted: the app creates a detailed prompt, ChatGPT returns the adapted recipe JSON, and the app validates and imports it. The app does not run an AI model locally or silently research recipes in the background.
- Shopping list and Inventory continue to use the app's existing ingredient quantity parser. Ingredients with free-text or unsupported units may still need manual review.

INSTALL
Replace app.js, index.html, styles.css and sw.js in the repository root. Keep recipe-bank.json, manifest.json, icons, weekly-plan.json and recipe-history.json unless you have separately changed them. Commit to main.

MY VEGAN KITCHEN — VERSION 4.25 PATCH

VERSION 4.25 — ADJUST PLANNED RECIPES
- Each uncooked planned meal now has an Adjust recipe button.
- The adjustment form creates a ChatGPT prompt containing the selected recipe, its current planned portions, and any saved preparation-quantity overrides.
- The prompt requests one adjusted recipe in a targeted JSON format, rather than a new weekly plan.
- Importing the adjustment replaces only the targeted meal slot, preserves its portion count and leaves other planned meals untouched.
- The adjusted recipe is saved as a separate recipe, so other uses of the original recipe are not changed.
- The app clears that slot's old preparation overrides and recalculates the combined shopping list against current Inventory. Price research and shopping ticks are reset because quantities may have changed.
- Adjustments are disabled after a meal is marked cooked, preventing an already-made Inventory deduction from being silently changed.
- Existing local storage key myVeganKitchen_v1 and all saved data are preserved.

INSTALL
Replace app.js, index.html, styles.css and sw.js in the repository root. README.txt is for reference only. Commit to main.

MY VEGAN KITCHEN — VERSION 4.24 PATCH

VERSION 4.24 — PREPARATION QUANTITY ADJUSTMENTS
- The Prepare Ingredients checklist now lets you edit the quantity for each ingredient with a recognised numeric amount.
- For a meal opened from the weekly plan, adjusted quantities are saved against that individual meal slot.
- The combined shopping list uses saved adjusted quantities for planned, not-yet-cooked meals.
- Marking a meal cooked deducts the adjusted quantities from Inventory rather than the original recipe quantities.
- Unrecognised/free-text ingredient quantities remain visible but cannot be numerically adjusted.
- Existing local storage key and saved data are preserved.

MY VEGAN KITCHEN — VERSION 4.23 PATCH

Included files: app.js, index.html, styles.css, sw.js, README.txt

NEW IN 4.13
1. Cook Along now offers a Keep screen awake toggle. It uses the browser Screen Wake Lock API where supported and releases the lock when Cook Along closes or finishes. Android/browser restrictions may still prevent it in some circumstances.
2. Prepare ingredients first opens a scaled ingredient checklist for the selected portion count. Tick off ingredients as you measure, wash, peel and chop them, then start Cook Along when ready.
3. Weekly meal prompts now use the entered weekly shopping budget to adjust how strongly Inventory influences the meal choices. A tight budget gives Inventory greater priority; a comfortable or unset budget prioritises variety and new discoveries. Inventory never dictates every meal.
4. Preparation mode now shows a specific advance-preparation instruction beside each ingredient (for example, peel and grate, finely dice, slice, drain and rinse). New weekly prompts request a matching ingredientPrep entry for every ingredient. Older recipes without these details remain usable and show a note to check the recipe steps.

INSTALL
Upload and replace app.js, index.html, styles.css and sw.js in the root of your GitHub Pages repository. README.txt is for reference and does not need to be uploaded. Commit the changes to main.

DATA SAFETY
This update keeps the existing localStorage key myVeganKitchen_v1 and does not clear or migrate your saved recipes, weekly plan, Inventory, favourites or leftovers. Do not clear browser storage or uninstall the app.


Version 4.14 – Multiple kitchen timers
Cook Along now supports multiple independent timers at once. Start the suggested timer for a timed recipe step, or add named timers such as rice, vegetables and tofu with your own durations. Timers continue while you move between recipe steps, show separate countdowns, vibrate when finished where Android/browser support is available, and can be removed individually. Existing recipes, inventory and settings remain stored under the same myVeganKitchen_v1 localStorage key.


Version 4.15 – Isle of Wight supermarket and loyalty-price research
The weekly meal prompt now targets only the user's selected regular branches: Asda Newport, Morrisons Newport and Sainsbury's Newport (Isle of Wight), plus Tesco Extra Ryde (Isle of Wight). The store picker labels show the branch and loyalty scheme. The prompt asks the researcher to check official local/online listings and distinguish standard prices from Asda Rewards, Morrisons More, Nectar and Clubcard prices. It separates immediate member discounts from points, rewards, multibuys and personalised vouchers, and asks for standard and loyalty basket totals plus item-level comparisons where verifiable. It explicitly forbids guessing local stock, prices, URLs or postcode-dependent availability. The price display shows standard and loyalty totals and item comparisons when supplied by the imported research.

DATA SAFETY
This update retains the existing myVeganKitchen_v1 localStorage key. Existing recipes, Inventory, weekly plans, favourites, shopping selections and other saved data are not cleared.


Version 4.16 – Evidence-based supermarket price verification
The weekly prompt now requires the researcher to open current official retailer product pages and provide direct product links and item-level evidence notes. It distinguishes local online prices confirmed with the relevant Isle of Wight area/store from national online prices where local pricing or availability could not be confirmed, and from fully unverified items. National-only and unverified prices must not be included in local basket totals. A full local basket total must be null if any required item lacks local verification; a separately labelled subtotal may show only confirmed lines. The price display now shows each item's verification status and evidence note. This deliberately favours honest incomplete results over plausible but unsupported prices.

DATA SAFETY
This update retains the existing myVeganKitchen_v1 localStorage key. Existing recipes, Inventory, weekly plans, favourites, shopping selections and other saved data are not cleared.


Version 4.17 – More accurate local supermarket pricing and budget optimisation
The weekly prompt now includes an optional delivery postcode field and a shopping-method preference (compare online/in-store, mainly online, or mainly in-store). The postcode is saved locally in the existing app data under pricePrefs and inserted into the copied prompt only when supplied; it is not displayed in the price research results. The user can leave it blank.

Price research is more rigorous: it distinguishes local online, local in-store, national-only and unverified prices; requires official product-page evidence, current checked dates, fulfilment type and availability; checks pack size, unit price, vegan suitability, loyalty eligibility, offer limits/expiry and delivery charges; and forbids national or unverified prices from local basket totals. It compares complete single-store baskets with an optional split basket, while keeping delivery/service fees separate unless verified.

Budget optimisation now requires the researcher to calculate the shopping shortfall after exact Inventory deductions, price the proposed meals, and revise the menu toward the budget if the complete locally verified basket is too expensive. It must never claim the budget is met when prices are incomplete; it reports not_confirmable instead. It prioritises economical equivalent vegan products, suitable seasonal ingredients and sensible ingredient reuse without sacrificing meal variety.

DATA SAFETY
This update retains the existing myVeganKitchen_v1 localStorage key. Existing recipes, Inventory, weekly plans, favourites, shopping selections, leftovers and saved research remain intact. The optional postcode is stored locally only; it is never sent automatically. It is included only in the prompt you explicitly copy and paste into ChatGPT. Do not clear browser storage or uninstall the app.


Version 4.18 – Respect selected supermarkets in price research
The weekly prompt now builds its supermarket branch list, loyalty schemes, price-research JSON example and basket-comparison instructions dynamically from the boxes actually ticked when the prompt is generated. Unselected supermarkets are not named in the research instructions or output example, and the prompt explicitly forbids searching or including them. If no supermarket is selected, the prompt instructs ChatGPT to omit priceResearch entirely and perform no supermarket price search. The planner's helper text now makes clear that only ticked stores are included.

DATA SAFETY
This update retains the existing myVeganKitchen_v1 localStorage key. Existing recipes, Inventory, weekly plans, favourites, shopping selections, leftovers, postcode and saved research remain intact. No reset or reinstall is required.


Version 4.19 – Fallback market-reference estimates for missing supermarket prices
For any shopping-list item without a locally verified price at a selected store, the weekly research prompt now searches other UK grocery retailers for current exact or genuinely equivalent vegan products. These other retailers are reference sources only: they are not added as shopping choices or to the selected-store results. The prompt aims for at least three independent comparable sources, normalises prices by weight/volume/item before calculating an arithmetic mean, records retailer/product/pack size/price/date/source URL, and labels confidence based on source count and match quality. Loyalty-only and promotional prices are excluded from the ordinary reference average.

Confirmed selected-store totals remain separate and are never filled with fallback estimates. Each selected store can additionally show a clearly labelled budget planning estimate combining verified local lines with sourced fallback estimates for missing lines. This is not a checkout quote; it helps estimate the likely shopping budget while preserving the distinction between confirmed and estimated prices. Items with no defensible source remain unpriced. The price display shows fallback estimate, source count, confidence and links to the reference sources.

DATA SAFETY
This update retains the existing myVeganKitchen_v1 localStorage key. Existing recipes, Inventory, weekly plans, favourites, shopping selections, leftovers, postcode and saved research remain intact. No reset or reinstall is required.


VERSION 4.20 — EVERY-ITEM BUDGET ESTIMATES
- Selected-store prices remain first priority and only locally confirmed prices enter confirmed totals.
- Missing prices now trigger wider UK product-price comparison research using MyGroceryPal, HelloSupermarket, Trolley and other retailer product pages.
- If product-level prices cannot be found, the prompt directs research to the ONS Shopping Prices Comparison Tool and its average-price data for the closest matching grocery category.
- If no direct source is available, a cautious modelled proxy is required so the user still receives a numeric budget estimate; it must be labelled very low confidence and not represented as a verified store price.
- The price display shows the estimate in the item price column instead of simply saying Unverified. Confirmed store totals remain separate from estimated planning totals.
- Selected-store filtering and existing localStorage key myVeganKitchen_v1 are unchanged.


VERSION 4.21 — BREAKFAST, LUNCH AND DINNER PLANNING
- The weekly prompt form now has independent breakfast, lunch and dinner counts. Each can be zero; at least one meal is required.
- Meal plans are no longer assigned to weekdays. Imported meals are labelled Breakfast, Lunch or Dinner in an unscheduled list.
- The JSON import accepts mealType and retains compatibility with older weekday-based plans, treating legacy weekday entries as dinners.
- Breakfast, lunch and dinner ingredients all use the existing combined shopping list, Inventory deductions, purchase confirmation, price research, cook-along, preparation checklist, timers, favourites and replacement features.
- The existing myVeganKitchen_v1 localStorage key and stored recipes/Inventory are preserved. Do not clear browser storage or uninstall the app.


Version 4.22 – Per-meal portion settings
The weekly plan prompt now lets you choose separate default portion counts for breakfasts, lunches and dinners (defaulting to 2, 2 and 4). Imported meals keep their portion count individually. Each meal in the weekly plan also has its own portion selector, so you can change one meal without changing the others. The combined shopping list scales every ingredient to that meal's selected portions before subtracting Inventory. Mark Cooked also deducts the scaled quantities and limits leftover portions to the selected meal size. Opening a meal from the weekly plan starts its ingredient view at that meal's selected portion count. Existing saved plans without a portion setting continue to use the recipe's serving count. The existing myVeganKitchen_v1 storage key is unchanged.


VERSION 4.23 — MEAL PLAN TIDY-UP
- Breakfast, lunch and dinner counts are now grouped with their portions-per-meal setting in the prompt form.
- The weekly plan is split into collapsible Breakfast, Lunch and Dinner sections; each section remembers whether it was open or collapsed while the plan refreshes.
- Each planned meal now has a Remove button. Removing an uncooked meal immediately recalculates the combined shopping list and clears stale price research/checkmarks. Removing an already-cooked meal warns that consumed stock is not restored; saved leftovers remain available.
- The removed recipe stays in the cookbook.


VERSION 5.1.0 — INVENTORY 2.0
- Inventory items can now have an optional low-stock alert threshold. Alerts appear when the recorded quantity reaches or falls below that threshold.
- Low-stock thresholds can be added when stock is first recorded or changed later using Adjust. Existing items remain valid and simply have alerts switched off until a threshold is set.
- Added a recent stock activity log for additions, confirmed shopping purchases, recipe-use deductions, manual quantity changes and removals. The latest 150 events are retained; the screen shows the latest 12.
- Existing expiry-date reminders, partial quantities, shopping-list deductions, pack-size calculations and cooked-meal Inventory deductions remain in place.
- The activity log is included in normal app data and backup/restore. The existing myVeganKitchen_v1 localStorage key is unchanged. Existing stock is not reset or rewritten.

DATA SAFETY
This release preserves existing recipes, Inventory, meal plans, favourites, recipe versions, leftovers and settings. It adds optional low-stock thresholds and an inventoryHistory array without changing existing stock quantities. Export a backup before upgrading as a sensible precaution; do not clear browser storage or uninstall the app.


Version 5.1.1 — Adjust favourite recipes
- Favourite recipe cards now include an Adjust recipe action.
- Generates a ChatGPT prompt from the saved favourite and its current serving count.
- Imports the result as a new favourited recipe version, preserving the original.
- Favourite adjustments do not change planner meals, Inventory, shopping list, or shopping research.
- Planner-based recipe adjustments continue to work as before.
