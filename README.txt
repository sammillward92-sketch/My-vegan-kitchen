MY VEGAN KITCHEN — VERSION 4.6 PATCH

WHAT'S NEW
- Shopping list items can be ticked off as you shop; tick state is saved.
- A single Confirm ingredients purchased button adds all ticked, quantified items to Already In. Ticking alone never changes stock.
- The shopping list suggests practical store purchase units: whole packs, tins, bottles, cartons or individual items.
- Pack size and number of packs can be adjusted before confirming, so the stock added reflects what was actually purchased. For example, buying two 280g packs adds 560g to stock.
- Weekly meal customisation now includes an optional food budget and checkboxes for Morrisons, Asda, Tesco and Sainsbury's. All four are selected by default; choose any combination.
- The generated ChatGPT prompt asks for active price research on the selected supermarkets' official online grocery sites, including product pages, pack sizes, loyalty pricing, URLs and basket totals. It instructs ChatGPT not to invent prices and to mark inaccessible or unverified prices clearly.
- Imported price research appears above the shopping list, with expandable store comparisons and direct product links.
- The app continues to subtract Already In stock before calculating what needs buying.

PRICE RESEARCH LIMITATIONS
- The app itself does not log into supermarket accounts or fetch live prices in the background. The weekly prompt asks ChatGPT to browse selected retailer websites when generating the plan.
- Retailer websites may require a postcode, account or loyalty card and may block public access. Prices and stock vary by postcode, branch, delivery/collection and date. Unavailable prices must remain unverified, not guessed.
- Suggested pack sizes are editable estimates. Check the actual pack size in store and adjust before confirming purchases.

INSTALL / UPDATE
1. Extract this ZIP.
2. Upload all six files in this ZIP to the root of your existing GitHub Pages repository, replacing files with the same names:
   index.html
   app.js
   sw.js
   styles.css
   recipe-bank.json
   README.txt
3. Commit the changes to the main branch.
4. Open or refresh My Vegan Kitchen. If the old screen remains, fully close and reopen the installed app, or open the website in Chrome and reload it. Do not clear site data.

IMPORTANT
- Keep your existing manifest.json and icon files in the repository; they are not replaced by this patch.
- The existing storage key remains myVeganKitchen_v1. Existing recipes, favourites, weekly plan and inventory are preserved.
- The weekly prompt is copied to your clipboard where permitted. If clipboard access is blocked, the prompt appears in a text box so you can copy it manually.
