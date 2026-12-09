MY VEGAN KITCHEN — VERSION 4.2

WHAT'S NEW
- Already In kitchen inventory with quantities and measurements.
- Shopping list automatically subtracts matching stock.
- Add bought lets you record the actual quantity or pack size purchased.
- Mark cooked deducts the planned recipe quantities from stock once.
- Surplus remains in Already In. Example: buy 400g mushrooms, cook a meal using 200g, and 200g remains.
- Inventory suggests saved recipes that use ingredients you have.
- Find recipes with AI and Search online buttons use your current inventory as the starting point.
- Online recipe source links are retained when sourceUrl is included in imported JSON.
- Weekly menu prompt now includes the current Already In inventory quantities and saved recipe titles, with guidance to use stock naturally while protecting variety.
- Weekly menus are created in this ChatGPT conversation and imported manually. The app no longer depends on the Sunday GitHub automation.

UPDATING YOUR EXISTING APP
1. Keep the same GitHub repository and upload the contents of this folder to its root (the same place as index.html).
2. Choose to replace/overwrite the existing files when GitHub asks.
3. Do NOT delete browser data, clear Chrome site storage, or uninstall/reset the app. Existing recipes and weekly data are kept under the same localStorage key: myVeganKitchen_v1.
4. The service worker cache is updated to v4 so the new app files replace the old cached version.
5. If the old GitHub Actions Sunday workflow is still in your repository, delete .github/workflows/weekly-menu.yml to stop that unused automation. The app itself no longer uses it.
6. Open the installed app while online. If it still shows the old version, fully close it and reopen it once more.

WEEKLY MENUS FROM CHATGPT
- In This week, tap Create weekly menu prompt using my stock. The prompt includes current Already In quantities and saved recipe titles.
- Paste the prompt into this ChatGPT conversation. We can research fresh online recipes and create original AI recipes, then return seven dinners in the app's JSON format.
- Copy the JSON response, tap Import 7-meal menu from ChatGPT, paste it and tap Save menu to My Vegan Kitchen.
- The app saves the recipes in My recipes and builds a shopping list.

ALREADY IN / LEFTOVERS
- Add stock using a name, quantity and unit. Supported common units include g, kg, ml, l, tbsp, tsp, tin, pack and item. Other units can be entered as text.
- Shopping list quantities are reduced by compatible stock (g/kg, ml/l, tbsp/tsp are converted for comparisons).
- When you shop, tap Add bought and enter how much you bought in the unit shown.
- After cooking a meal in This week, tap Mark cooked. The app deducts that recipe's quantities from stock and marks the meal so it cannot be deducted twice.
- If some ingredients are not recorded in stock, the app warns you and asks before deducting only the amounts it can find.
- Stock, saved recipes and plans are stored on this device. They are not automatically synced to other devices.

IMPORTANT
- Ingredient quantities are parsed from standard recipe lines such as "400g mushrooms", "1 onion", "250ml oat milk", "2 tbsp soy sauce" and "1 tin tomatoes".
- For best stock calculations, use a quantity and unit at the start of each ingredient line. Ingredients written only as "salt to taste" cannot be automatically measured or deducted.


VERSION 4.3 UPDATE
- Optional best-before/use-by dates on stock entries.
- Use Soon section lists stock expiring or best-before within the next 7 days, with expired items first.
- When cooking a planned meal, stock is deducted once and the quantities/batches consumed are recorded.
- Stock is consumed from the earliest-dated batch first.
- Replacing an un-cooked meal leaves stock untouched and recalculates the shopping list from the new recipe and current inventory.
- Replacing a meal already marked cooked keeps its used ingredients deducted (because they have been consumed), marks the replacement as not cooked, and recalculates the shopping list.
- The weekly shopping list continues to subtract current stock, and Add bought records the amount purchased plus an optional date.

Install by uploading and overwriting index.html, app.js, sw.js and README.txt at the repository root. Do not clear site data; recipes and inventory remain in localStorage.


MEGA RECIPE COLLECTION
The built-in recipe bank now contains 115 complete vegan recipes (including the original starter collection). Most are designed for 15–35 minute weeknight cooking with common UK supermarket ingredients. Built-in recipes are copied into the local cookbook on first load, can be favourited and used in meal replacement, and are protected from accidental deletion.
