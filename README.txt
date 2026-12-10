My Vegan Kitchen — Version 4.9 update

Changes:
- Renamed the stock section throughout the app from “Already In” to “Inventory”. Your existing inventory data is preserved; the local storage key and data structure are unchanged.
- Improved the shopping pack summary spacing so “Packs required: 2” is clearly readable.
- Retains Version 4.8 automatic pack calculations, ingredient unit handling, shopping checklist, purchase confirmation, weekly planning and recipe bank.
- Marking a planned meal as cooked deducts its recipe quantities from Inventory once. If recorded stock is insufficient, the app asks for confirmation and deducts only the available recorded amount.

Install:
Upload index.html, app.js, sw.js and README.txt to the root of your existing GitHub repository, replacing those files, then commit to main. Keep styles.css, recipe-bank.json, manifest.json and icons unchanged. Do not clear browser storage or uninstall the app.
