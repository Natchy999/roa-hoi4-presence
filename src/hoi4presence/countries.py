"""Mapping from HOI4 country tags to a display name and a Discord image.

Two styles of image reference live in this table:

* a short key such as ``"ger"`` names an asset uploaded to the Discord developer
  portal. Every one of those is mirrored as a PNG under ``assets/initialCountries/``
  so the set stays reviewable; ``tests/test_countries_data.py`` enforces that the
  two sides stay in sync.
* a full ``https://`` URL points straight at an image the portal does not host,
  mostly Wikimedia Commons. Released (non-starting) countries use these.

Add new countries to :data:`countries` below. See AGENTS.md for the rules.
"""

from __future__ import annotations

from dataclasses import dataclass

# Shown when a tag is unknown, or when its entry has no usable image.
DEFAULT_LARGE_IMAGE = "hoi4-logo2"

# List of countries, add more if you want
countries: dict[str, tuple[str, str]] = {
    # Countries that have more than one tag:
    # ITA, SOV, FRA, SPR, BUL, D##
    # especial case for the civil war:
    # handling the special cases
    # Idk why they have more tags, since the game only uses the first one. But I'll add them anyway.
    ## REMNANTS OF THE APOCALYPSE BOYS
    "ACE": (
        "Vengeful Spirit Passage",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ACE.png",
    ),
    "AKI": (
        "Divine Faith Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/AKI.png",
    ),
    "AKO": ("Red Oni Tribe", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/AKO.png"),
    "ALI": ("Doll Homeland", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ALI.png"),
    "AOO": (
        "Blue Oni Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/AOO.png",
    ),
    "BYA": (
        "Bamboo Forest Youkai Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/BYA.png",
    ),
    "CCA": (
        "Celestial Court",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CCA.png",
    ),
    "CFA": ("Fairy Heaven", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CFA.png"),
    "CHE": (
        "House of the Lost",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CHE.png",
    ),
    "CIR": (
        "Misty Lake Fairy Collective",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CIR.png",
    ),
    "CJK": (
        "Blood Pool Hell Administration",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CJK.png",
    ),
    "CLO": (
        "Hell Fairy Collective",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/CLO.png",
    ),
    "EET": ("Eientei", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/EET.png"),
    "ELL": ("Witch’s House", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ELL.png"),
    "EMB": (
        "United Embassy",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/EMB.png",
    ),
    "GH1": (
        "Ghost Revolutionary Movement",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GH1.png",
    ),
    "GH2": (
        "Ghost Autonomy Movement",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GH2.png",
    ),
    "GH3": (
        "Ghost Rights Movement",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GH3.png",
    ),
    "GOL": (
        "Underground Alchemical Works",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GOL.png",
    ),
    "GRS": (
        "Kappa Genbu Ravine",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GRS.png",
    ),
    "GYK": (
        "Gouyoku Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/GYK.png",
    ),
    "HB2": ("Hui znaet", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HB2.png"),
    "HCT": ("Hell Shrine", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HCT.png"),
    "HGH": (
        "Hell Brotherhood",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HGH.png",
    ),
    "HKM": (
        "Great Barrier Quarantine Zone",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HKM.png",
    ),
    "HKR": (
        "Hakurei Shrine",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HKR.png",
    ),
    "HU1": (
        "Harvest Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU1.png",
    ),
    "HU2": ("Forge Village", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU2.png"),
    "HU3": (
        "Blessed Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU3.png",
    ),
    "HU4": (
        "Spirit-Exorcising Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU4.png",
    ),
    "HU5": (
        "Hermit Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU5.png",
    ),
    "HU6": (
        "Kirisame Exiles",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU6.png",
    ),
    "HU7": (
        "Prairie Exiles",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU7.png",
    ),
    "HU8": (
        "Bamboo Forest Exiles",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HU8.png",
    ),
    "HUB": (
        "Netherworld Transit Station",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HUB.png",
    ),
    "HUM": ("Human Village", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/HUM.png"),
    "ICR": (
        "Youkai Bishopric",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ICR.png",
    ),
    "IKU": (
        "Sea of Mysterious Clouds",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/IKU.png",
    ),
    "INB": (
        "Youkai Rabbit Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/INB.png",
    ),
    "KAG": (
        "Moonshadow Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KAG.png",
    ),
    "KAP": (
        "Kappa Council of Elders",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KAP.png",
    ),
    "KAS": (
        "Beast-and-Youkai Immortal Realm",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KAS.png",
    ),
    "KEK": (
        "Primate Spirit Garden",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KEK.png",
    ),
    "KMC": (
        "Shinigami Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KMC.png",
    ),
    "KRD": (
        "Rainbow Dragon Cave",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KRD.png",
    ),
    "KYK": (
        "Youkai-Human Peace Organization",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/KYK.png",
    ),
    "LIL": (
        "Fairy Paradise",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/LIL.png",
    ),
    "MAM": (
        "Tanuki Council of Elders",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MAM.png",
    ),
    "MEL": (
        "Lily-of-the-Valley Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MEL.png",
    ),
    "MFA": ("Fairy Forest", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MFA.png"),
    "MMA": ("Hui znaet", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MMA.png"),
    "MNM": (
        "Youkai National Front",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MNM.png",
    ),
    "MOK": (
        "Fujiwara Guard",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MOK.png",
    ),
    "MRS": (
        "Kirisame Magic Shop",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MRS.png",
    ),
    "MRY": ("Moriya Shrine", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MRY.png"),
    "MSD": (
        "Beast Trail Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MSD.png",
    ),
    "MTM": (
        "Magical Item Autonomous Community",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MTM.png",
    ),
    "MYK": ("Youkai Swamp", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/MYK.png"),
    "NAR": ("Jizou Tribe", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NAR.png"),
    "NG1": (
        "Lonely Mountain Town",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NG1.png",
    ),
    "NG2": (
        "Pan-Ghostist Assembly",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NG2.png",
    ),
    "NG3": (
        "Netherworld Cherry Blossom Viewing Society",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NG3.png",
    ),
    "NG4": (
        "Netherworld Open Society",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NG4.png",
    ),
    "NIB": (
        "Candlelight Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NIB.png",
    ),
    "NMN": ("Yamamba Tribe", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NMN.png"),
    "NMS": (
        "Myouren Temple",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NMS.png",
    ),
    "NTR": (
        "Kappa Republic",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NTR.png",
    ),
    "NUC": (
        "Geyser Reactor",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NUC.png",
    ),
    "NUE": (
        "Youkai Purist Front",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/NUE.png",
    ),
    "OIL": (
        "Sea of Petroleum",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/OIL.png",
    ),
    "OKI": (
        "Land of the Hidden Door",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/OKI.png",
    ),
    "ONI": ("Oni Tribe", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ONI.png"),
    "ONS": ("Ghost Geyser", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ONS.png"),
    "OTG": ("Tengu Empire", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/OTG.png"),
    "PRI": (
        "Ghost–Poltergeist Collective",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/PRI.png",
    ),
    "PRS": (
        "Passage Defense Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/PRS.png",
    ),
    "RGO": (
        "Moon Rabbit Mochi Factory",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/RGO.png",
    ),
    "RMI": (
        "Lightless Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/RMI.png",
    ),
    "RNS": (
        "Kourindou Corporation",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/RNS.png",
    ),
    "SAK": (
        "Keen-Toothed Gang",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SAK.png",
    ),
    "SAT": (
        "Palace of the Earth Spirits",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SAT.png",
    ),
    "SBK": ("Youkai Town", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SBK.png"),
    "SC1": (
        "Outer Genbu Ravine Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SC1.png",
    ),
    "SC2": ("Fairy Prairie", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SC2.png"),
    "SC3": ("Prairie Tribe", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SC3.png"),
    "SCA": (
        "Misty Lake Republic",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SCA.png",
    ),
    "SEJ": (
        "Rebel Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SEJ.png",
    ),
    "SGS": (
        "Southwestern Fairy Union",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SGS.png",
    ),
    "SKI": (
        "Four Seasons Tribunal",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SKI.png",
    ),
    "SRB": (
        "Divine Spirit Mausoleum",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/SRB.png",
    ),
    "TBA": (
        "Rainbow Moon Market",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/TBA.png",
    ),
    "TEG": (
        "Tengu Republic",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/TEG.png",
    ),
    "TES": (
        "Hinanawi House",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/TES.png",
    ),
    "TKM": (
        "Tsukumo Industries",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/TKM.png",
    ),
    "TUZ": (
        "Hui znaet kakoi nahui tuz",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/TUZ.png",
    ),
    "UDG": (
        "Underground Ghost Administrative Zone",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UDG.png",
    ),
    "UDO": (
        "Moon Rabbit Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UDO.png",
    ),
    "UFA": (
        "Zombie Fairy Tribe",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UFA.png",
    ),
    "UNA": (
        "Fantasy Wind Cave",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UNA.png",
    ),
    "UNL": ("No-Man’s Land", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UNL.png"),
    "URM": (
        "Sanzu River Republic",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/URM.png",
    ),
    "UTH": ("Blazing Hell", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UTH.png"),
    "UUG": (
        "Vengeful Spirit Brotherhood",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/UUG.png",
    ),
    "WAK": (
        "Southern Misty Lake Youkai Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/WAK.png",
    ),
    "WHR": ("Frost Forest", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/WHR.png"),
    "XXX": ("Hui znaet", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/XXX.png"),
    "YAW": (
        "Yamawaro Commercial Association",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YAW.png",
    ),
    "YCE": (
        "Group of the Oni Chiefs",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YCE.png",
    ),
    "YKR": ("Gap World", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YKR.png"),
    "YKV": (
        "Youkai Village",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YKV.png",
    ),
    "YMM": (
        "Spider Wind Cave",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YMM.png",
    ),
    "YS1": (
        "Fairy Revolutionary Army",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YS1.png",
    ),
    "YUG": (
        "Old Capital Autonomous Territory",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YUG.png",
    ),
    "YUK": (
        "Garden of the Sunflowers",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YUK.png",
    ),
    "YYG": ("Netherworld", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YYG.png"),
    "YYH": ("Netherworld", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YYH.png"),
    "YYK": ("Hakugyokurou", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/YYK.png"),
    "ZBT": (
        "Human Zaibatsu Alliance",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ZBT.png",
    ),
    "ZON": ("Hidden Space", "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ZON.png"),
    "ZYD": (
        "Trade Zone of the Road of Liminality",
        "https://raw.githubusercontent.com/Natchy999/roa-hoi4-countries-flags/main/Flags/ZYD.png",
    ),
}


@dataclass(frozen=True)
class Country:
    """A country as the presence displays it."""

    name: str
    flag: str

    def __str__(self) -> str:
        return f"{self.name}, {self.flag}"


def getCountry(country: str) -> Country:
    """Return the :class:`Country` for a tag, falling back to the default image.

    Unknown tags resolve to the tag itself plus the default logo rather than
    being written back into :data:`countries` -- that mutation used to grow the
    table for the lifetime of the process and leak state between callers.
    """
    if not country:
        raise ValueError("Country code cannot be empty.")

    code = country.upper()
    name, flag = countries.get(code, (code, DEFAULT_LARGE_IMAGE))

    return Country(name, flag or DEFAULT_LARGE_IMAGE)


def withOverrides(country: Country, name: str | None = None, flag: str | None = None) -> Country:
    return Country(name or country.name, flag or country.flag)
