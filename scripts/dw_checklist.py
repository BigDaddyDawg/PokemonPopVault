"""Curated Doctor Who Funko Pop checklist (numbered boxed Pops only, so no
Pocket Pop keychains or Pez).

PriceCharting files Doctor Who inside its general Television list, so, like the
How to Train Your Dragon gallery, a hand-built list seeds the catalogue and
refresh_dw_data.py adds anything new from Funko's shop on top.

Each row: (number, variant, name, version, line, exclusive, story, image, funko_pid)
  variant   — tells apart Pops that share a number. Number + variant make the
              id that owned/wishlist marks are stored under, so never change
              either on an existing row; give a new row the next free variant.
  funko_pid — Funko shop item number, so the shop listing isn't added twice
"""
from __future__ import annotations

CC = "https://cconnect.s3.amazonaws.com/wp-content/uploads/"
SG = "https://www.sweetsandgeeks.com/cdn/shop/"
NO_IMAGE = "icon-512.png"  # app icon, until a picture that loads on phones turns up
FK = (
    "https://funko.com/on/demandware.static/-/Sites-funko-master-catalog/default/"
)

CHECKLIST: list[tuple[int, int, str, str, str, str, str, str, str]] = [
    # --- Series 1 (2015) ---
    (219, 0, "Twelfth Doctor", "", "DOC", "", "Twelfth Doctor", CC + "2015/03/2015-Funko-Pop-Doctor-Who-219-Twelfth-Doctor.jpg", ""),
    (220, 0, "Eleventh Doctor", "", "DOC", "", "Eleventh Doctor", CC + "2015/03/2015-Funko-Pop-Doctor-Who-Eleventh-Doctor.jpg", ""),
    (221, 0, "Tenth Doctor", "", "DOC", "", "Tenth Doctor", CC + "2015/03/2015-Funko-Pop-Doctor-Who-221-Tenth-Doctor.jpg", ""),
    (222, 0, "Fourth Doctor", "", "DOC", "", "Fourth Doctor", CC + "2015/03/2015-Funko-Pop-Doctor-Who-222-Fourth-Doctor.jpg", ""),
    (223, 0, "Dalek", "", "FOE", "", "Daleks", CC + "2015/03/2015-Funko-Pop-Doctor-Who-223-Dalek.jpg", ""),
    (224, 0, "Cyberman", "", "FOE", "", "Cyberman", CC + "2015/03/2015-Funko-Pop-Doctor-Who-224-Cyberman.jpg", ""),
    (225, 0, "Adipose", "", "FOE", "", "Adipose", CC + "2015/03/2015-Funko-Pop-Doctor-Who-225-Adipose.jpg", ""),
    (226, 0, "Weeping Angel", "", "FOE", "", "Weeping Angel", CC + "2015/03/2015-Funko-Pop-Doctor-Who-226-Weeping-Angel.jpg", ""),
    (227, 0, "TARDIS", "6 inch", "TARDIS", "", "TARDIS", CC + "2015/03/2015-Funko-Pop-Doctor-Who-227-Tardis.jpg", ""),
    (227, 1, "TARDIS", "Materialising, 6 inch", "TARDIS", "Underground Toys (UK)", "TARDIS", CC + "2016/01/Funko-Pop-Doctor-Who-Materialising-TARDIS-.jpg", ""),
    (227, 2, "TARDIS", "Clara Tribute, 6 inch", "TARDIS", "", "TARDIS", CC + "2018/11/Funko-Pop-Doctor-Who-227-TARDIS-Clara-Tribute.jpg", ""),
    (232, 0, "Fourth Doctor", "Jelly Babies", "DOC", "Barnes & Noble", "Fourth Doctor", SG + "files/OIP_e2858420-89a8-408f-abf4-3aa307efbd96_800x.jpg", ""),
    (233, 0, "Tenth Doctor", "3D Glasses", "DOC", "Hot Topic", "Tenth Doctor", CC + "2015/07/2015-Funko-Pop-Doctor-Who-233-Tenth-Doctor-3D-Glasses.jpg", ""),
    (234, 0, "Tenth Doctor", "Spacesuit", "DOC", "2015 New York Comic Con", "Tenth Doctor", CC + "2015/09/2015-Funko-NYCC-Pop-TV-Doctor-Who-Tenth-Doctor-in-Spacesuit.jpg", ""),
    (235, 0, "Eleventh Doctor", "Cyberman Head", "DOC", "2015 San Diego Comic-Con", "Eleventh Doctor", CC + "2015/06/Funko-Pop-Doctor-WHo-Eleventh-Doctor-with-Cyberman-Head.jpg", ""),
    (236, 0, "Eleventh Doctor", "Mop and Fez", "DOC", "Hot Topic", "Eleventh Doctor", SG + "products/EleventhDoctor_Fez_Mop_800x.jpg", ""),
    (237, 0, "Eleventh Doctor", "Spacesuit", "DOC", "BGV Toys", "Eleventh Doctor", SG + "files/s-l500_c67410a4-2d99-4ff1-a4b8-f893c57e72e6_800x.jpg", ""),
    (238, 0, "Twelfth Doctor", "Spoon", "DOC", "Hot Topic", "Twelfth Doctor", "https://i.ebayimg.com/images/g/6woAAOSwkMRmQnV6/s-l1600.jpg", ""),
    (239, 0, "Twelfth Doctor", "Spacesuit", "DOC", "2015 San Diego Comic-Con", "Twelfth Doctor", CC + "2015/06/2015-Funko-SDCC-Doctor-Who-Pop-Spacesuit-Twelfth-Doctor.jpg", ""),
    (240, 0, "Adipose", "Glow in the Dark", "FOE", "Hot Topic", "Adipose", SG + "products/Adipose_GlowintheDark_800x.jpg", ""),
    (259, 0, "Dalek Sec", "", "FOE", "Barnes & Noble", "Daleks", SG + "files/s-l500_e27285a0-299c-4f52-ba49-4dec64c0411e_800x.webp", ""),
    (275, 0, "Evolving Dalek Sec", "", "FOE", "GameStop", "Daleks", "https://i.ebayimg.com/images/g/VjoAAOSwPSVkrXJ8/s-l1200.jpg", ""),
    # --- Series 2 (2016) ---
    (294, 0, "Ninth Doctor", "", "DOC", "", "Ninth Doctor", CC + "2016/01/Doctor-Who-Funko-Pop-Ninth-Doctor-294.jpg", ""),
    (295, 0, "Rose Tyler", "", "ALLY", "", "Rose Tyler", CC + "2016/01/Doctor-Who-Funko-Pop-Rose-Tyler-295.jpg", ""),
    (296, 0, "River Song", "", "ALLY", "", "River Song", CC + "2016/01/Doctor-Who-Funko-Pop-River-Song-296.jpg", ""),
    (297, 0, "Jack Harkness", "", "ALLY", "", "Jack Harkness", CC + "2016/01/Doctor-Who-Funko-Pop-Jack-Harkness-297.jpg", ""),
    (298, 0, "Sarah Jane", "", "ALLY", "", "Sarah Jane", CC + "2016/01/Doctor-Who-Funko-Pop-Sarah-Jane-298.jpg", ""),
    (299, 0, "The Silence", "", "FOE", "", "The Silence", CC + "2016/01/Doctor-Who-Funko-Pop-The-Silence-299.jpg", ""),
    (300, 0, "K-9", "", "ALLY", "GameStop", "K-9", CC + "2016/01/Doctor-Who-Funko-Pop-K9-300-Exclusive-.jpg", ""),
    (301, 0, "Ninth Doctor", "Banana", "DOC", "Hot Topic", "Ninth Doctor", SG + "products/NinthDoctorwithBanana_800x.jpg", ""),
    (302, 0, "Jack Harkness", "Vortex Manipulator", "ALLY", "FYE", "Jack Harkness", "https://i.ebayimg.com/images/g/jRAAAOSwoBRkrXQA/s-l1200.jpg", ""),
    (319, 0, "Tenth Doctor", "Regeneration, Glow in the Dark", "DOC", "ThinkGeek", "Tenth Doctor", SG + "files/Tenth_Doctor_29_Vinyl_Art_Toys_large_fa01427e-9678-4845-8a41-2aef6080a65f_800x.jpg", ""),
    # --- Series 3 and convention Pops (2016-2018) ---
    (45, 0, "Freddy Funko", "as Fourth Doctor", "DOC", "2016 San Diego Comic-Con", "Fourth Doctor", CC + "2016/07/Funko-Pop-45-Freddy-as-Fourth-Doctor-Who-.jpg", ""),
    (355, 0, "Tenth Doctor", "with Hand", "DOC", "", "Tenth Doctor", CC + "2016/07/2016-Funko-Pop-Doctor-Who-355-Tenth-Doctor-with-Hand-e1469713679334.jpg", ""),
    (356, 0, "Eleventh Doctor", "Mr Clever", "DOC", "", "Eleventh Doctor", CC + "2016/07/2016-Funko-Pop-Doctor-Who-356-Eleventh-Doctor-Mr-Clever-e1469713742265.jpg", ""),
    (357, 0, "Twelfth Doctor", "with Guitar", "DOC", "", "Twelfth Doctor", CC + "2016/07/2016-Funko-Pop-Doctor-Who-357-Twelfth-Doctor-with-Guitar-e1469713267103.jpg", ""),
    (358, 0, "War Doctor", "", "DOC", "", "War Doctor", CC + "2016/07/2016-Funko-Pop-Doctor-Who-358-War-Doctor-e1469713313561.jpg", ""),
    (359, 0, "Davros", "6 inch", "FOE", "", "Davros", SG + "products/Davros_Vinyl_Art_Toys_14b47e67-6408-4dac-b1ca-d325db6c4e9c_800x.jpg", ""),
    (483, 0, "Rory", "Centurion", "ALLY", "Hot Topic", "Rory", CC + "2017/04/Funko-Pop-Doctor-Who-483-Rory-Centurion-Hot-Topic.jpg", ""),
    (496, 0, "Clara", "", "ALLY", "2017 San Diego Comic-Con", "Clara", CC + "2017/06/2017-Funko-San-Diego-Comic-Con-Exclusives-Funko-Pop-Doctor-Who-496-Clara.jpg", ""),
    (508, 0, "First Doctor", "", "DOC", "2017 New York Comic Con", "First Doctor", CC + "2017/09/2017-Funko-New-York-Comic-Con-Exclusives-Funko-Pop-Doctor-Who-508-First-Doctor.jpg", ""),
    (600, 0, "Amy Pond", "", "ALLY", "2018 Emerald City Comic Con", "Amy Pond", CC + "2018/02/2018-Funko-Emerald-City-Comic-Con-Exclusives-Funko-Pop-Doctor-Who-600-Amy-Pond.jpg", ""),
    (619, 0, "Thirteenth Doctor", "First to Market", "DOC", "2018 San Diego Comic-Con", "Thirteenth Doctor", CC + "2018/07/2018-Funko-San-Diego-Comic-Con-Exclusives-Funko-Pop-Doctor-Who-619-Thirteenth-Doctor-First-to-Market.jpg", ""),
    (686, 0, "Thirteenth Doctor", "", "DOC", "", "Thirteenth Doctor", CC + "2018/11/Funko-Pop-Doctor-Who-686-Thirteenth-Doctor.jpg", ""),
    (709, 0, "Vashta Nerada", "Glow in the Dark", "FOE", "2018 New York Comic Con", "Vashta Nerada", CC + "2018/09/2018-Funko-New-York-Comic-Con-Exclusives-Funko-Pop-Pop-Doctor-Who-709-Vashta-Nerada-Glow-in-the-Dark-GITD.jpg", ""),
    (711, 0, "Missy", "", "FOE", "", "Missy", CC + "2018/11/Funko-Pop-Doctor-Who-711-Missy.jpg", ""),
    # --- Series 4 (2019-2020) ---
    (831, 0, "Pting", "", "FOE", "2019 San Diego Comic-Con", "Pting", CC + "2019/06/2019-Funko-San-Diego-Comic-Con-Exclusives-Figures-Funko-Pop-Doctor-Who-831-Pting.jpg", ""),
    (893, 0, "Tzim-Sha", "", "FOE", "2019 New York Comic Con", "Tzim-Sha", CC + "2019/10/2019-Funko-New-York-Comic-Con-Exclusives-Funko-Pop-Doctor-Who-893-Tzim-Sha-NYCC-Exclusive-Figure.jpg", ""),
    (899, 0, "Thirteenth Doctor", "with Goggles", "DOC", "", "Thirteenth Doctor", CC + "2020/11/Funko-Pop-Doctor-Who-Figures-899-Thirteenth-Doctor-with-Goggles.jpg", ""),
    (900, 0, "Kerblam Man", "", "FOE", "", "Kerblam Man", CC + "2020/11/Funko-Pop-Doctor-Who-Figures-900-Kerblam-Man.jpg", ""),
    (901, 0, "Reconnaissance Dalek", "", "FOE", "", "Daleks", CC + "2020/11/Funko-Pop-Doctor-Who-Figures-901-Reconnaissance-Dalek.jpg", ""),
    # --- Series 5 (2026) ---
    (1963, 0, "Ninth Doctor", "2026", "DOC", "", "Ninth Doctor", FK + "dwe35fe546/images/funko/upload/1/93137a_POPTV_DoctorWho_S5_NinthDoctor_Renders-glam-WEB.png", "93137"),
    (1964, 0, "River Song", "2026", "ALLY", "", "River Song", FK + "dw27e03a03/images/funko/upload/1/94733_DrWho_RiverSong_render-glam-WEB.png", "94733"),
    (1965, 0, "Tenth Doctor", "2026", "DOC", "", "Tenth Doctor", FK + "dw9086e9d7/images/funko/upload/1/93134a_POPTV_DoctorWho_S5_TenthDoctor_Renders-glam-WEB.png", "93134"),
    (1966, 0, "Eleventh Doctor", "2026", "DOC", "", "Eleventh Doctor", FK + "dw8b3988b5/images/funko/upload/1/93135a_POPTV_DoctorWho_S5_11thDoctor_Renders-glam-WEB.png", "93135"),
    (1967, 0, "Fifteenth Doctor", "", "DOC", "", "Fifteenth Doctor", FK + "dw79e9ccbb/images/funko/upload/1/93136a_POPTV_DoctorWho_S5_FifteenthDoctor_Renders_Rev2-glam-WEB.png", "93136"),
    (1968, 0, "Bronze Dalek", "Metallic", "FOE", "Funko Shop", "Daleks", FK + "dwf83114e8/images/funko/upload/1/94197a_POPTV_DoctorWho_S5_DalekMt_renders_Rev2-glam-WEB.png", "94197"),
    (1968, 1, "Silver Dalek", "Chase, Metallic", "FOE", "Funko Shop", "Daleks", NO_IMAGE, ""),
    (1969, 0, "TARDIS", "Diamond Collection, 6 inch", "TARDIS", "Funko Hollywood", "TARDIS", NO_IMAGE, ""),
    (318, 0, "TARDIS with Tenth Doctor", "Deluxe Pop! Rides", "TARDIS", "", "TARDIS", FK + "dw3586e63c/images/funko/upload/1/93133a_POPRIDES_DLX_DoctorWho_S5_10thDoctorwTardis_Renders-glam-WEB.png", "93133"),
]

LINE_NAMES = {
    "DOC": "The Doctors",
    "ALLY": "Companions & Friends",
    "FOE": "Monsters & Villains",
    "TARDIS": "TARDIS",
}

LINE_ORDER = {"DOC": 1, "ALLY": 2, "FOE": 3, "TARDIS": 4}
