"""Curated How to Train Your Dragon Funko Pop checklist.

Funko's own shop search barely carries this line any more (most of these
figures are older or sold through third parties), so — same idea as the
Pokémon checklist — a hand-built list seeds the catalogue with a known-good
image for each Pop. refresh_htyd_data.py still checks Funko's shop search on
top of this, so a new release can still show up without a checklist edit.

Each row: (number, name, version, line, exclusive, story, image)
  number    — Pop! number, or None for an unnumbered item
  name      — display name
  version   — extra detail for fullName, or "" for none
  line      — "ANIM" (animated trilogy) or "LIVE" (2025 live action)
  exclusive — retailer/store exclusive label, or "" for a general release
  story     — character bucket for the Character filter
  image     — full-size product image URL
"""
from __future__ import annotations

CHECKLIST: list[tuple[int | None, str, str, str, str, str, str]] = [
    # --- How to Train Your Dragon (2010) / How to Train Your Dragon 2 ---
    (95, "Hiccup", "", "ANIM", "", "Hiccup",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-95-Hiccup.jpg"),
    (96, "Astrid", "", "ANIM", "", "Astrid",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-96-Astrid.jpg"),
    (97, "Stormfly", "", "ANIM", "", "Stormfly",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-97-Stormfly.jpg"),
    (98, "Hookfang", "", "ANIM", "", "Hookfang",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-98-Hookfang.jpg"),
    (99, "Barf and Belch", "", "ANIM", "", "Barf and Belch",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-99-Barf-and-Belch.jpg"),
    (100, "Toothless", "", "ANIM", "", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-100-Toothless.jpg"),
    (100, "Toothless", "Metallic", "ANIM", "Hot Topic", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-100-Toothless-Metallic-Hot-Topic-Exclusive.jpg"),
    (100, "Toothless", "Racing Stripes", "ANIM", "Walmart", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-100-Toothless-Racing-Stripes-Walmart-Exclusive.jpg"),
    (232, "Toothless", "Holiday", "ANIM", "", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2017/08/Funko-Pop-How-to-Train-Your-Dragon-232-Holiday-Toothless.jpg"),
    # --- How to Train Your Dragon: The Hidden World (2019) ---
    (686, "Toothless", "", "ANIM", "", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2018/12/Funko-Pop-How-to-Train-Your-Dragon-The-Hidden-World-686-Toothless.jpg"),
    (686, "Toothless", "10 inch Super-Sized", "ANIM", "Target", "Toothless",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2018/12/Funko-Pop-How-to-Train-Your-Dragon-The-Hidden-World-686-Toothless-10-Super-Sized-Target-Exclusive.jpg"),
    (687, "Light Fury", "", "ANIM", "", "Light Fury",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2018/12/Funko-Pop-How-to-Train-Your-Dragon-The-Hidden-World-687-Light-Fury.jpg"),
    (687, "Light Fury", "Glitter", "ANIM", "Funko Shop", "Light Fury",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2018/12/Funko-Pop-How-to-Train-Your-Dragon-The-Hidden-World-687-Light-Fury-Glitter-FunkoShop-Exclusive.jpg"),
    (726, "Night Lights", "Pouncer", "ANIM", "", "Night Lights",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2019/02/Funko-Pop-How-to-Train-Your-Dragon-Hidden-World-726-Night-Lights.jpg"),
    (727, "Night Lights", "Dart", "ANIM", "", "Night Lights",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2019/02/Funko-Pop-How-to-Train-Your-Dragon-Hidden-World-727-Night-Lights.jpg"),
    (728, "Night Lights", "Bam", "ANIM", "", "Night Lights",
     "https://cconnect.s3.amazonaws.com/wp-content/uploads/2019/02/Funko-Pop-How-to-Train-Your-Dragon-Hidden-World-728-Night-Lights.jpg"),
    (123, "Hiccup with Toothless", "Deluxe Pop! Rides", "ANIM", "", "Hiccup & Toothless",
     "https://www.pro-bems.com/IMAGES/images_1/FIGFUN81181/m/FIGFUN81181_1.png"),
    # --- How to Train Your Dragon (2025 live action) ---
    (1790, "Hiccup", "", "LIVE", "", "Hiccup",
     "https://funko.com/on/demandware.static/-/Sites-funko-master-catalog/default/dwb3e9f31c/images/funko/upload/83454_HTTYDLA_Hiccup_POP_GLAM-WEB.png"),
    (1791, "Astrid", "with Axe", "LIVE", "", "Astrid",
     "https://funko.com/on/demandware.static/-/Sites-funko-master-catalog/default/dwa9aae80b/images/funko/upload/83455_HTTYDLA_Astrid_POP_GLAM-WEB.png"),
    (1792, "Toothless", "Deluxe", "LIVE", "", "Toothless",
     "https://funko.com/on/demandware.static/-/Sites-funko-master-catalog/default/dwb36986b0/images/funko/upload/1/86140_HTTYDLA_Toothless_POP_DELUXE_GLAM-WEB.png"),
]

LINE_NAMES = {
    "ANIM": "Animated Trilogy",
    "LIVE": "Live Action (2025)",
}

LINE_ORDER = {"ANIM": 1, "LIVE": 2}
