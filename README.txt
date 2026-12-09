MY VEGAN KITCHEN — VERSION 4

WHAT'S NEW
- Already In kitchen inventory with quantities and measurements.
- Shopping list automatically subtracts matching stock.
- Add bought lets you record the actual quantity or pack size purchased.
- Mark cooked deducts the planned recipe quantities from stock once.
- Surplus remains in Already In. Example: buy 400g mushrooms, cook a meal using 200g, and 200g remains.
- Inventory suggests saved recipes that use ingredients you have.
- Find recipes with AI and Search online buttons use your current inventory as the starting point.
- Online recipe source links are retained when sourceUrl is included in imported JSON.
- Weekly menus are now created in the ChatGPT conversation and imported manually. The app no longer depends on the Sunday GitHub automation.

UPDATING YOUR EXISTING APP
1. Keep the same GitHub repository and upload the contents of this folder to its root (the same place as index.html).
2. Choose to replace/overwrite the existing files when GitHub asks.
3. Do NOT delete browser data, clear Chrome site storage, or uninstall/reset the app. Existing recipes and weekly data are kept under the same localStorage key: myVeganKitchen_v1.
4. The service worker cache is updated to v4 so the new app files replace the old cached version.
5. If the old GitHub Actions Sunday workflow is still in your repository, delete .github/workflows/weekly-menu.yml to stop that unused automation. The app itself no longer uses it.
6. Open the installed app while online. If it still shows the old version, fully close it and reopen it once more.

WEEKLY MENUS FROM CHATGPT
- In This week, tap Copy weekly menu prompt.
- Paste the prompt into this ChatGPT conversation. We can research fresh online recipes and create original AI recipes, then return seven dinners in the app's JSON format.
- Copy the JSON response, tap Import weekly plan, paste it and import.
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


VERSION 4.1 — AI DISCOVERY IMPORT FIX
- Find recipes with AI now requests four complete recipes in a strict JSON recipes[] format, including two researched online recipes with source URLs and two original recipes.
- In Already In, use “Import discovered recipes from ChatGPT” to paste the complete JSON response.
- “Save recipes to My Recipes” stores discoveries in the cookbook only. It does not overwrite or change the weekly plan.
- Existing localStorage key and user data remain unchanged.
