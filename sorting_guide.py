"""A general 100-item waste sorting reference; local rules can differ."""

GROUPS = {
    "Paper and cardboard": (
        "newspaper", "magazine", "office paper", "envelope", "paper bag",
        "cardboard box", "cereal box", "egg carton", "paper tube", "paper mailer",
        "paperboard packaging", "catalog", "phone book", "paper cup sleeve", "wrapping paper",
    ),
    "Plastic": (
        "plastic bottle", "plastic jug", "plastic food tub", "plastic yogurt cup",
        "plastic takeout container", "plastic clamshell", "plastic tray", "plastic lid",
        "plastic cap", "plastic shopping bag", "plastic film", "bubble wrap",
        "plastic bucket", "plastic crate", "foam packaging",
    ),
    "Glass": (
        "glass bottle", "glass jar", "glass food container", "glass beverage bottle",
        "glass sauce bottle", "glass cosmetic jar", "glass perfume bottle", "broken glass",
    ),
    "Metal": (
        "aluminum drink can", "steel food can", "metal lid", "aluminum foil",
        "clean foil tray", "steel jar lid", "metal food tin", "empty aerosol can",
        "metal pot", "metal pan",
    ),
    "Food and garden scraps": (
        "apple core", "banana peel", "orange peel", "vegetable scraps", "coffee grounds",
        "tea leaves", "tea bag", "eggshells", "bread", "rice", "pasta", "leftover fruit",
        "leftover vegetables", "yard leaves", "small branches",
    ),
    "Electronics": (
        "mobile phone", "tablet", "laptop", "desktop computer", "computer monitor",
        "keyboard", "computer mouse", "printer", "charging cable", "headphones",
    ),
    "Batteries and lamps": (
        "AA battery", "AAA battery", "button battery", "rechargeable battery", "car battery",
    ),
    "Clothing and textiles": (
        "cotton shirt", "jeans", "sweater", "jacket", "pair of socks", "towel", "bedsheet",
    ),
    "Special household waste": (
        "paint can with leftover paint", "motor oil", "cleaning chemical", "pesticide container",
        "medicine", "syringe", "fluorescent tube", "smoke detector",
    ),
    "Reuse or donate first": (
        "book", "toy", "backpack", "working small appliance", "usable furniture",
        "clean glassware", "reusable water bottle",
    ),
}

GROUP_HINTS = {
    "Paper and cardboard": "Keep clean and dry; recycle where accepted. Greasy or food-soiled paper may need composting or trash, depending on local rules.",
    "Plastic": "Check the resin/type and local collection rules. Empty and rinse when required; bags and film often need a separate drop-off.",
    "Glass": "Reuse if possible. Empty containers and use local glass collection; broken glass often has special handling.",
    "Metal": "Empty containers and check local metal recycling rules. Aerosols must be fully empty; never puncture them.",
    "Food and garden scraps": "Compost only where a home or municipal program accepts this material. Meat, dairy, liquids, and yard waste rules vary.",
    "Electronics": "Use an electronics take-back or e-waste collection point. Remove personal data from phones and computers first.",
    "Batteries and lamps": "Take to a battery or hazardous-waste collection point. Do not put loose batteries in regular recycling or trash where prohibited.",
    "Clothing and textiles": "Donate or repair clean, usable items. Use a textile collection program for worn items; do not assume curbside recycling accepts them.",
    "Special household waste": "Do not pour into drains or put in regular recycling. Follow local hazardous-waste or pharmacy collection guidance.",
    "Reuse or donate first": "If clean and usable, consider reuse, repair, donation, or a take-back program before disposal.",
}

SORTING_GUIDE = {
    item: {"group": group, "hint": GROUP_HINTS[group]}
    for group, items in GROUPS.items()
    for item in items
}

