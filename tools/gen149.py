"""Ep 149-155: Shorts for the empty 07:00 slots (Dec 4-15, 2026). Same formula as gen128: hook question first, 45-60 s, debate question at the end."""
import json, os, re

OUT = "/home/claude/next-stop-universe/episodes"
DESC_TAIL = ("\n\nFollow for daily trips through the universe. 🚀\n\nImages: NASA, ESA, ESO and Wikimedia Commons "
             "(free licenses, credited in the video file's notes)\nNarration: AI voice\n\n")
BASE_TAGS = ["space", "universe", "astronomy", "space facts", "science shorts", "space mystery",
             "astronomy for beginners", "next stop universe"]


def I(text, headline=None, wiki=None, commons=None, query=None):
    v = {"type": "image", "query": query or (commons or [wiki or ""])[0] if isinstance(commons, list) else (query or commons or wiki)}
    if wiki: v["wiki"] = wiki if isinstance(wiki, list) else [wiki]
    if commons: v["commons"] = commons if isinstance(commons, list) else [commons]
    s = {"text": text, "visual": v}
    if headline: s["headline"] = headline
    return s


def C(text, big, label):
    return {"text": text, "visual": {"type": "card", "big": big, "label": label}}


def T(text, wiki=None, commons=None):
    v = {"type": "title", "query": (commons or [wiki])[0] if isinstance(commons, list) else (commons or wiki)}
    if wiki: v["wiki"] = wiki if isinstance(wiki, list) else [wiki]
    if commons: v["commons"] = commons if isinstance(commons, list) else [commons]
    return {"text": text, "visual": v}


def E(text, wiki=None, commons=None, warm=False):
    v = {"type": "end", "query": (commons or [wiki])[0] if isinstance(commons, list) else (commons or wiki), "warm": warm}
    v["wiki"] = ([wiki] if isinstance(wiki, str) else (wiki or []))
    v["commons"] = ([commons] if isinstance(commons, str) else (commons or []))
    return {"text": text, "visual": v}


EPS = []
def ep(n, slug, title, question, emoji, summary, tags, hashtags, segs):
    EPS.append(dict(n=n, slug=slug, title=title, question=question, emoji=emoji, summary=summary,
                    tags=tags, hashtags=hashtags, segs=segs))


ep(149, "aliens-watching-dinosaurs", "Light From the Past", "Could Aliens See Dinosaurs on Earth Right Now?", "🦖",
   "Light takes time to travel. An alien 66 million light-years away looking at Earth today would see dinosaurs, and the asteroid that ended them.",
   ["aliens", "dinosaurs", "speed of light", "looking back in time", "light years", "space facts"], "#aliens #dinosaurs #space",
   [T("If aliens looked at Earth right now, they might see dinosaurs.", wiki="Andromeda Galaxy", commons=["Andromeda Galaxy (with h-alpha).jpg"]),
    I("Here's why. Light is fast, but it isn't instant. It needs time to cross space.", "Light takes time", commons=["Milky Way over Big Prairie (16631110890).jpg"]),
    C("When you look at a star, you see the light that left it long ago. You're looking into the past.", "The past", "is all you ever see"),
    C("So imagine an alien, sixty-six million light-years away, with an impossibly powerful telescope, pointed at us.", "66 million", "light-years away"),
    I("The light reaching them today left Earth sixty-six million years ago. They'd see dinosaurs walking around.", "Dinosaurs, live", commons=["Tyrannosaurus rex skeleton", "Tyrannosaurus rex"]),
    I("And if they kept watching, they'd see the asteroid hit, and the dinosaurs disappear. Happening now, for them.", "The asteroid hits", commons=["Chicxulub impact - artist impression.jpg"]),
    C("From the Andromeda galaxy, two and a half million light-years away, they'd see our early human ancestors.", "2.5 million", "years into our past"),
    E("Next stop: The Biggest Stars. What would you want aliens to see first? Tell me in the comments, and follow for the next stop.", wiki="Earth", commons=["Blue Marble Western Hemisphere.jpg"])])

ep(150, "astronauts-come-home-taller", "Taller in Space", "Why Do Astronauts Come Home Taller?", "📏",
   "In space, your spine stretches out and you can grow up to 3% taller, about 5 cm for a tall person. Astronaut Scott Kelly came back about two inches taller after nearly a year in orbit.",
   ["astronauts", "taller in space", "spine", "scott kelly", "microgravity", "body in space"], "#astronaut #space #iss",
   [T("Go to space, and you'll come back taller. But not for long.", commons=["ISS-68 NASA astronaut Frank Rubio peers through a window in the cupola.jpg"]),
    C("In orbit, astronauts can grow up to three percent taller. For a tall person, that's about five centimeters.", "+3%", "taller in space"),
    I("On Earth, gravity squeezes your spine all day, pressing the soft discs between your bones flat.", "Gravity squeezes you", commons=["Blue Marble Western Hemisphere.jpg"]),
    I("In space, there's nothing pushing down. The discs relax and swell, and your spine stretches out.", "Your spine stretches", commons=["STS-116 spacewalk 1.jpg"]),
    C("Scott Kelly spent almost a year in orbit, and came home about two inches taller than his identical twin, Mark.", "2 inches", "taller than his twin"),
    I("But it doesn't last. Back on Earth, gravity squeezes you down again, and the extra height disappears.", "Gravity wins", commons=["ISS-46 Soyuz TMA-17M reentry.jpg"]),
    I("And it comes at a price. Many astronauts get back pain while their spine stretches.", "Growing pains", commons=["Volkov during Russian EVA28.jpg"]),
    E("Next stop: Gravitational Waves. Would you go to space for a few extra centimeters? Yes or no in the comments, and follow for the next stop.", wiki="Earth", commons=["ISS043-E-143486 - View of Earth.jpg"])])

ep(151, "more-stars-than-sand", "Stars and Sand", "Are There More Stars Than Grains of Sand on Earth?", "⭐",
   "Every beach and desert on Earth holds about 7.5 quintillion grains of sand. The observable universe holds roughly 70 sextillion stars, about ten thousand times more.",
   ["stars vs sand", "how many stars", "observable universe", "big numbers", "galaxies", "space facts"], "#stars #universe #space",
   [T("There are more stars in the universe than grains of sand on every beach on Earth.", wiki="Hubble Ultra-Deep Field", commons=["Hubble ultra deep field high rez edit1.jpg"]),
    I("Think about one handful of sand. Thousands of grains. Now every beach, and every desert, on the whole planet.", "Every grain of sand", commons=["Bondi Beach Aerial - panoramio.jpg"]),
    C("Scientists in Hawaii estimated it: about seven and a half quintillion grains.", "7.5 quintillion", "grains of sand on Earth"),
    I("Now the sky. Our Milky Way alone has a few hundred billion stars.", "One galaxy", commons=["ESO - Milky Way.jpg"]),
    I("And there are billions of other galaxies. Every dot of light in this picture is a galaxy, not a star.", "Every dot is a galaxy", commons=["Hubble ultra deep field.jpg"]),
    C("Add them all up, and the observable universe holds roughly seventy sextillion stars.", "70 sextillion", "stars we could see"),
    C("That's about ten thousand stars for every single grain of sand on Earth.", "10,000", "stars per grain of sand"),
    E("Next stop: How the Sun Will Die. Does that make you feel tiny, or amazed? Tell me in the comments, and follow for the next stop.", wiki="Milky Way", commons=["Milky Way over Avenue of Baobabs (ann22042n).jpg"])])

ep(152, "earth-with-rings", "Earth's Lost Ring", "What If Earth Had Rings Like Saturn?", "🪐",
   "Imagine a bright ring arching across the sky, day and night. And Earth may really have had one, about 466 million years ago, according to a 2024 study of ancient craters.",
   ["earth rings", "saturn rings", "what if", "ordovician", "planetary rings", "space facts"], "#saturn #earth #space",
   [T("What if Earth had rings like Saturn? It turns out, it may have had them once.", wiki="Saturn", commons=["Saturn global view from Cassini, rings open Better Colour.png"]),
    I("Picture it: a giant bright band arching across your sky, from one horizon to the other.", "A ring across the sky", commons=["Top view of the rings of Saturn by Cassini - October 10, 2013.jpg"]),
    I("Near the equator, you'd see it as a thin line. Further north or south, it becomes a huge glowing arch.", "Where you live changes it", commons=["PIA17172 Saturn eclipse mosaic bright crop.jpg"]),
    C("And in 2024, scientists found a clue: twenty-one ancient craters, all close to the equator.", "21 craters", "all near the equator"),
    C("Their idea: about four hundred and sixty-six million years ago, an asteroid broke apart near Earth and formed a ring.", "466 million", "years ago"),
    I("Over millions of years, the ring slowly rained down, hitting near the equator. It may even have helped cool the planet.", "The ring fell", commons=["Chicxulub impact - artist impression.jpg"]),
    E("Next stop: The End of the Universe. Would you want Earth to have rings? Yes or no in the comments, and follow for the next stop.", wiki="Earth", commons=["Blue Marble Western Hemisphere.jpg"])])

ep(153, "sun-atmosphere-hotter", "The Corona Mystery", "Why Is the Sun's Atmosphere Hotter Than Its Surface?", "☀️",
   "The Sun's surface is about 5,500°C, but its outer atmosphere, the corona, tops a million degrees. Nobody fully knows why. NASA's Parker Solar Probe is flying through it to find out.",
   ["sun", "corona", "coronal heating problem", "parker solar probe", "solar mystery", "unsolved mysteries"], "#sun #nasa #space",
   [T("The farther you get from the Sun, the hotter it gets. Nobody fully knows why.", commons=["The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819.jpg"]),
    C("The Sun's glowing surface is about five thousand five hundred degrees Celsius.", "5,500°C", "the Sun's surface"),
    I("But above it is a thin, ghostly atmosphere called the corona.", "The corona", commons=["Total solar eclipse of March 20, 2015 by Damien Deltenre (licensed for free use). (32844461616).jpg"]),
    C("And the corona is over a million degrees. Hundreds of times hotter.", "1,000,000°", "and hotter, in the corona"),
    I("That's like walking away from a campfire, and feeling it get hotter.", "Backwards heat", commons=["X Class Solar Flare Sends ‘Shockwaves’ on The Sun (6819094556).jpg"]),
    I("To solve it, NASA sent the Parker Solar Probe straight into the corona. On Christmas Eve 2024, it passed just six million kilometers from the surface.", "Flying into the fire", commons=["Parker Solar Probe.jpg"]),
    C("It was moving at almost seven hundred thousand kilometers an hour, faster than anything humans have ever built.", "690,000 km/h", "Parker's top speed"),
    I("Scientists suspect tiny explosions and magnetic waves. But the mystery is still open.", "Still unsolved", commons=["Highest resolution photo of Sun (NSF) as of January 20, 2020.jpg"]),
    E("Next stop: The Coldest Place. Explosions or waves, what's your guess? Comment below, and follow for the next stop.", wiki="Sun", commons=["Full disk of the Sun (eso1703e-comparisona).jpg"], warm=True)])

ep(154, "webb-alien-life-k2-18b", "K2-18 b", "Did Webb Just Find a Sign of Alien Life?", "👽",
   "In 2025, scientists using the James Webb Space Telescope reported a possible hint of a gas that, on Earth, only living things make, on the planet K2-18 b, 124 light-years away. Other teams now doubt it.",
   ["k2-18b", "alien life", "james webb", "dms", "biosignature", "aliens", "exoplanet"], "#aliens #jwst #space",
   [T("Scientists may have smelled alien life on a planet one hundred twenty-four light-years away.", wiki="K2-18b", commons=["Exoplanet K2-18 b (Illustration).jpg"]),
    I("The planet is called K2-18 b. It's bigger than Earth, and might hide a deep ocean.", "A possible ocean world", commons=["Exoplanet K2-18 b (Illustration).jpg"]),
    I("The James Webb Space Telescope watched starlight pass through its air, and read which gases are there.", "Webb sniffs the air", commons=["James Webb Space Telescope Artist Conception - 50489833002.jpg"]),
    C("In 2025, a Cambridge team reported hints of a gas called DMS. On Earth, only living things make it.", "DMS", "on Earth, made by life"),
    C("But the signal was weak. Scientists want five sigma before calling it real. This was about three.", "3 of 5", "sigma: not proof yet"),
    I("Other teams checked the same data and found only faint hints, which ordinary chemistry could explain.", "Other teams doubt it", commons=["Artist’s impression of the newly-discovered rocky exoplanet, LHS 1140b (eso1712c).jpg"]),
    I("So, no proof. But we can finally sniff the air of other worlds.", "The search is on", commons=["Milky Way over Big Prairie (16631110890).jpg"]),
    E("Next stop: 51 Pegasi b. Do you think we'll find alien life in your lifetime? Yes or no in the comments, and follow for the next stop.", wiki="Milky Way", commons=["ESO - Milky Way.jpg"])])

ep(155, "planet-blacker-than-coal", "TrES-2b", "Why Is This Planet Blacker Than Coal?", "⚫",
   "TrES-2b, a giant planet about 750 light-years away, reflects less than 1% of the light that hits it. It's darker than coal and black paint, and it glows a faint red like an ember.",
   ["tres-2b", "darkest planet", "exoplanet", "kepler", "hot jupiter", "extreme planets"], "#exoplanet #space #astronomy",
   [T("There's a planet out there darker than coal. It swallows almost all the light that hits it.", wiki="TrES-2b", commons=["Artist’s impression of an ultra-hot Jupiter transiting its star.jpg"]),
    C("It's called TrES-2b, and it reflects less than one percent of the light that hits it.", "Less than 1%", "of light reflected"),
    I("That's darker than coal, darker than black paint, darker than any planet or moon in our solar system.", "Blacker than coal", commons=["Artist's impression of a free-floating planet (noirlab2131a).jpg"]),
    I("And it's not small. It's a gas giant, about the size of Jupiter.", "Jupiter-sized", commons=["Artist Impression of the exoplanet WASP-76b (noirlab2318a).jpg"]),
    C("It orbits just five million kilometers from its star, so it's scorching, over a thousand degrees.", "1,000°C+", "on a black planet"),
    I("So hot that it glows a faint red, like an ember in a fire, or a stove top.", "Glowing like an ember", commons=["Artist's concept of exoplanet with comet-like tail (opo1021a).jpg"]),
    I("Why so dark? Maybe light-eating gases, like vaporized sodium and potassium. Nobody knows for sure.", "Still a mystery", commons=["Exotic blue planet HD 189733b (artist’s impression).jpg"]),
    E("Next stop: Breakthrough Starshot. Would you want to see a black planet up close? Yes or no in the comments, and follow for the next stop.", wiki="Milky Way", commons=["Guisard - Milky Way.jpg"])])
def build():
    out = []
    for e in EPS:
        n = e["n"]
        words = sum(len(s["text"].split()) for s in e["segs"])
        d = {
            "number": n,
            "title": e["title"],
            "subtitle": e["question"],
            "next_stop": re.match(r"Next stop: ([^.]+)\.", e["segs"][-1]["text"]).group(1),
            "yt_title": f"{e['question']} {e['emoji']} #shorts",
            "description": f"{e['question']}\n\n{e['summary']}{DESC_TAIL}{e['hashtags']} #astronomy #shorts #science",
            "tags": e["tags"] + [t for t in BASE_TAGS if t not in e["tags"]],
            "segments": e["segs"],
        }
        p = os.path.join(OUT, f"ep{n:03d}-{e['slug']}.json")
        json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
        out.append((n, words, len(d["yt_title"])))
    return out


if __name__ == "__main__":
    for r in build():
        print(r)
