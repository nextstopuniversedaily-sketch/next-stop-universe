"""Generate 'Why You'd Never…' long-form scripts (longform/<slug>.json). Run from the repo root."""
import json

COMMON_TAGS = ["space documentary", "space facts", "science explained", "astronomy for beginners",
               "space", "universe", "astronomy", "nasa", "next stop universe"]


def img(text, files=None, query=None, wiki=None, headline=None, chapter=None, **kw):
    v = {"type": "image"}
    if files: v["files"] = files
    if wiki: v["wiki"] = wiki
    v["query"] = query or (files[0].rsplit(".", 1)[0] if files else "space")
    s = {"text": text, "visual": v}
    if chapter: s = {"chapter": chapter, **s}
    if headline: s["headline"] = headline
    s.update(kw)
    return s


def card(text, big, label, sub=None, chapter=None):
    v = {"type": "card", "big": big, "label": label}
    if sub: v["sub"] = sub
    s = {"text": text, "visual": v}
    if chapter: s = {"chapter": chapter, **s}
    return s


def question(text, q, sub="Tell us in the comments."):
    return {"text": text, "visual": {"type": "question", "q": q, "sub": sub}}


def title(text, files, query, chapter):
    return {"chapter": chapter, "text": text, "visual": {"type": "title", "files": files, "query": query}}


def end(text, files, query):
    return {"text": text, "visual": {"type": "end", "files": files, "query": query, "big": "THANKS FOR WATCHING"}}


SUB_LINE = ("Welcome to Next Stop: Universe. If you enjoy calm, easy-to-follow journeys through space, "
            "tap subscribe. ")
OUTRO = ("If you enjoyed this journey, please give it a like, and share it with someone who loves space, "
         "maybe a grandchild, or an old friend. Subscribe for more in this series. And tell us in the comments "
         "what we should never get close to next. See you there.")

SUN = "The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819.jpg"
SUN2 = "Full disk of the Sun (eso1703e-comparisona).jpg"
SUNHI = "Highest resolution photo of Sun (NSF) as of January 20, 2020.jpg"
FLARE = "X Class Solar Flare Sends ‘Shockwaves’ on The Sun (6819094556).jpg"
FLARE4 = "X3.2 Solar flare on 2013-05-14 at four wavelengths.jpg"
CME = "05 Coronal Mass Ejection (2819895025).jpg"
PARKER = "Parker Solar Probe.jpg"
ECLIPSE = "Total solar eclipse of March 20, 2015 by Damien Deltenre (licensed for free use). (32844461616).jpg"
ISON = "Comet ISON Approaching the Sun (still) (11088251783).jpg"
EARTH = "Blue Marble Western Hemisphere.jpg"
EARTHMOON = "Earth, Moon and Lunar Module, AS11-44-6643.jpg"
AURORA = "Aurora Australis From ISS.JPG"
ISSMORN = "Good Morning From the International Space Station.jpg"
MW = "Milky Way over Big Prairie (16631110890).jpg"
MW2 = "A Dark Sky Full of Light (horalek-vst-milky-way).jpg"
MW3 = "Guisard - Milky Way.jpg"
SOLSYS = "The Solar System Montage - GPN-2000-000454.jpg"
SCALE = "Solar system scale edit.jpg"
MARSSUNSET = "MarsSunset.jpg"
SUNSET = "View of sunset over Eyjafjörður in Svalbarðsstrandarhreppur commune, Iceland, 20240715 2237 1028.jpg"
LADEE = "LADEE Above Lunar Sunset Artist's Concept (9674483648).jpg"
RING = "Hubble reveals the Ring Nebula’s true shape.jpg"
EDWHITE = "Ed White First American Spacewalker - GPN-2000-001180.jpg"
STARGAZE = "A Dark Sky Full of Light (horalek-vst-milky-way).jpg"

NS = "Artist's Illustration of Neutron Star (2009-cassio-more-2 - neutron).jpg"
PULSAR = "PIA21085 - Pulsar Artist's Concept.jpg"
PULSARPLANET = "Artist's impression of pulsar planet B1620-26c.jpg"
MAGNETAR = "Magnetar (artist’s impression) (heic2504a).jpg"
MAGNETAR2 = "Artist’s impression of the magnetar in the star cluster Westerlund 1.jpg"
CRAB = "Crab Nebula.jpg"
CRABX = "Chandra X-ray Observations of the Crab Nebula (2011-crab-more-2 - 154).jpg"
CRABHEART = "Moving heart of the Crab Nebula.jpg"
KILONOVA = "Artist's impression of a kilonova explosion.jpg"
MERGE = "Eso1733s Artist's impression of merging neutron stars.jpg"
VELA = "Vela Supernova Remnant - Noirlab2406a.jpg"
KEPLER_SN = "Keplers supernova.jpg"
TYCHO = "Tycho-supernova-xray.jpg"
SN1987 = "New Hubble Observations of Supernova 1987A Trace Shock Wave (4954621859).jpg"
R136 = "Grand star-forming region R136 in NGC 2070 (captured by the Hubble Space Telescope).jpg"
GC = "Center of the Milky Way Galaxy IV – Composite.jpg"
CITY = "Earth's City Lights by DMSP, 1994-1995 (large).jpg"

CHICX = "Chicxulub impact - artist impression.jpg"
TUNG = "Tunguska Ereignis-1.jpg"
METEORS = "Meteor Shower (NHQ202508030001).jpg"
METEORS2 = "Meteor showers, First Place (ann21047j).jpg"
ORIONIDS = "Orionid Meteor Shower Composite (50521737888).jpg"
WILLAMETTE = "Willamette meteorite at Dorothy and Lewis B. Cullman Hall of the Universe.jpg"
IRONMET = "Iron meteorite (Museum für Natur und Umwelt Lübeck).jpg"
ALLENDE = "Allende meteorite (52803099125).jpg"
DART = "DART and MUBLCOM.jpg"
DIDY = "Didymos dimorphos 2309 092622.png"
DIMO = "Dimorphos North-Up Image Composition reduced bloom.png"
TWINTAIL = "Twin Tail Revealed in New Hubble Image of Didymos-Dimorphos System Following DART Impact (opo22056a).jpg"
BOULDERS = "Hubble sees boulders escaping from asteroid Dimorphos (heic2307a).jpg"
BENNU = "Bennu mosaic OSIRIS-REx (square).png"
EROS = "PIA02475 Eros' Bland Butterscotch Colors.jpg"
VESTA = "Vesta Full-Frame.jpg"
KW4 = "Artist’s Impression of Asteroid 1999 KW4 (eso1910c).jpg"
BINARY = "The binary asteroid 288P (artist’s impression).jpg"
HAYABUSA = "Hayabusa2 approaching asteroid.jpg"
OCEAN = "Blue Marble Western Hemisphere.jpg"
THUNDER = "ISS-20 Thunderstorms on the Brazilian Horizon.jpg"

VIDEOS = []

# ============================================================== THE SUN
VIDEOS.append(dict(
    slug="never-survive-trip-to-sun", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Survive a Trip to the Sun",
    screen_title="Why You'd Never Survive a Trip to the Sun",
    subtitle="From Earth to the core of our star",
    yt_title="Why You'd Never Survive a Trip to the Sun",
    intro=("What would actually happen if you flew straight toward the Sun? We leave Earth and travel 150 million kilometers, "
           "past Venus and Mercury, through the solar wind and the impossibly hot corona, down to the boiling surface and all "
           "the way into the core, and find out what would get you first, and how one spacecraft is surviving the trip right now."),
    questions=["Did you know the Sun's atmosphere is hundreds of times hotter than its surface?",
               "If you could send one thing to touch the Sun, what would it be?",
               "What should we never get close to next?"],
    hashtags="#sun #space #astronomy #solarsystem #science",
    tags=["why you'd never survive", "trip to the sun", "what if you went to the sun", "how hot is the sun",
          "parker solar probe", "solar corona", "solar flares", "inside the sun", "the sun", "our star",
          "solar system"] + COMMON_TAGS,
    thumbnail={"files": [SUN], "query": "Sun SDO", "white": "IT MELTS", "accent": "YOU..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Imagine pointing a spaceship straight at the Sun, and flying. No stops, no turning back. How close could you get "
              "before something got you? A million kilometers? Ten million? The answer is stranger than you think.",
              [SUN], "Sun SDO", "Pointing at the Sun"),
        img(SUB_LINE + "Today we fly from Earth all the way to the heart of our star. So, let's go.", [ISSMORN], subscribe=True),
        img("Here's our starting point. Earth, about one hundred fifty million kilometers from the Sun. At this distance, "
            "sunlight is just right. It warms the oceans, grows our food, and lets us live.", [EARTH], headline="Starting at home"),
        card("How far is that? Driving a car nonstop at one hundred kilometers an hour, you'd need about one hundred seventy years "
             "to get there.", "171 years", "to drive to the Sun", "at 100 km/h, without stopping"),
        card("Even light, the fastest thing in the universe, needs about eight minutes and twenty seconds to make the trip.",
             "8 min 20 s", "for sunlight to reach Earth"),
        img("And here's something surprising. Even here, near Earth, space is a dangerous place to sit in the Sun. With no air "
            "to spread the heat around, the sunny side of a spacecraft can climb above one hundred twenty degrees Celsius, "
            "while its shady side freezes.", [EDWHITE], headline="Hot and cold at once"),
        img("That's why astronauts wear white suits with golden visors. Without them, they'd cook on one side and freeze on "
            "the other.", [EDWHITE]),

        img("Here's the first surprise. Flying to the Sun is incredibly hard. Much harder than leaving the solar system.",
            [SCALE], chapter="Harder than it looks", headline="Harder than it looks"),
        card("Earth races around the Sun at about thirty kilometers every second. And so does everything we launch.",
             "30 km/s", "Earth's speed around the Sun", "and every rocket starts with it"),
        img("To fall into the Sun, you'd have to cancel almost all of that sideways speed. Otherwise you just keep missing "
            "it, swinging around and around, like a ball on a string.", [SOLSYS], headline="You keep missing"),
        card("If Earth suddenly stopped in its orbit, it would take about sixty-five days to fall into the Sun.", "65 days",
             "for a stopped Earth to fall into the Sun"),
        img("That's why the Parker Solar Probe used Venus seven times, like a brake, to slowly shrink its orbit. It took "
            "years to get close.", [PARKER], headline="Using Venus as a brake"),
        img("Let's start the engines. The first world we pass is Venus, the hottest planet, about forty million kilometers "
            "closer to the Sun.", [SOLSYS], chapter="Past Venus and Mercury", headline="Passing Venus"),
        img("Here the sunlight is already twice as strong as at home. We keep going, toward the little planet Mercury.",
            [SCALE]),
        img("At Mercury's distance, the Sun looks up to three times wider than it does from Earth, and its light is about "
            "seven times stronger. The ground below reaches four hundred thirty degrees Celsius. Hot enough to melt lead.",
            [SUN2], headline="Mercury's sky"),
        card("Without heavy shielding, your spacecraft would already be in trouble here.", "7×", "stronger sunlight at Mercury"),

        img("Beyond Mercury, there are no more planets. Just us, and a wind blowing from the Sun.", [CME],
            chapter="Into the solar wind", headline="The solar wind"),
        card("The Sun constantly blows out a stream of charged particles called the solar wind. It rushes past at around four "
             "hundred kilometers every second.", "400 km/s", "speed of the solar wind", "about 1.4 million km/h"),
        img("On Earth, our magnetic field shields us from it. Where the particles leak in near the poles, they make the "
            "northern and southern lights.", [AURORA], headline="Our invisible shield"),
        img("But out here, you have no shield. The particles would slam through your body, damaging your cells and your DNA. "
            "And every so often, things get much worse.", [FLARE]),
        img("A solar flare can release more energy in minutes than all of humanity uses in many thousands of years. And a "
            "coronal mass ejection can throw billions of tons of glowing gas into space at millions of kilometers an hour.",
            [CME], headline="Storms on the Sun"),
        img("Caught in one of those this close to the Sun, an unprotected astronaut could get a deadly dose of radiation in a "
            "very short time.", [FLARE4]),
        question("So here's my first question for you. Did you know that the Sun has weather, and storms that can reach all "
                 "the way to Earth? Tell us in the comments.",
                 "Did you know the Sun has storms that can reach Earth?"),

        img("Now we reach the corona, the Sun's outer atmosphere. You can only see it from Earth during a total solar eclipse, "
            "as a pale glowing crown around the dark Moon.", [ECLIPSE], chapter="The corona mystery", headline="The corona"),
        card("And here's one of the biggest mysteries in science. The corona is over a million degrees Celsius. That's hundreds "
             "of times hotter than the Sun's surface below it.", "1,000,000 °C", "in the Sun's outer atmosphere",
             "hundreds of times hotter than the surface"),
        img("How can the air get hotter the farther you go from the fire? Scientists still aren't completely sure. Magnetic "
            "fields twisting and snapping are probably part of the answer.", [SUN]),
        img("So, would that million-degree heat cook you instantly? Surprisingly, no. The corona is so thin that it barely "
            "touches you. It's the sunlight that would destroy you.", [SUNHI]),
        img("And we know this because one spacecraft is flying through the corona right now. It's NASA's Parker Solar Probe.",
            [PARKER], headline="Parker Solar Probe"),
        card("On December twenty-fourth, twenty twenty-four, it passed just six point one million kilometers above the Sun's "
             "surface. The closest any human-made object has ever been.", "6.1 million km", "Parker's closest pass",
             "December 24, 2024"),
        card("It was also moving at about six hundred ninety thousand kilometers an hour. The fastest object humans have ever "
             "built.", "692,000 km/h", "the fastest human-made object"),
        img("The probe is named after Eugene Parker, the scientist who predicted the solar wind in the nineteen fifties. "
            "Many experts doubted him at first. He lived to watch his spacecraft launch, in twenty eighteen.", [PARKER],
            headline="Named for Eugene Parker"),
        img("Its secret is a shield of carbon foam, just about eleven centimeters thick. The front faces about fourteen hundred "
            "degrees Celsius. Behind it, the instruments stay close to room temperature.", [PARKER],
            headline="A shield of foam"),
        img("At that distance, sunlight is about five hundred times stronger than at Earth. Without its shield, Parker would "
            "be destroyed. And so would you, in seconds.", [ISON], headline="Like this comet"),
        img("Comets that dive this close to the Sun often don't survive. Comet ISON, in twenty thirteen, fell apart as it "
            "swung past.", [ISON]),

        img("Let's say you had a magic shield and kept going. Below the corona is the part of the Sun we can see: its "
            "surface, called the photosphere.", [SUNHI], chapter="The boiling surface", headline="The surface"),
        card("It's about five thousand five hundred degrees Celsius. Every metal on Earth would melt and boil away here.",
             "5,500 °C", "the Sun's surface", "iron melts at about 1,500 °C"),
        img("Up close, the surface isn't smooth. It looks like a pot of boiling rice. Each of those cells is a bubble of hot "
            "gas, rising and sinking, and many are about the size of Texas.", [SUNHI], headline="Bubbles the size of Texas"),
        img("Here and there are dark sunspots, cooler patches held down by tangled magnetic fields. A single sunspot can be "
            "bigger than the whole Earth.", [SUN2], headline="Sunspots"),
        card("And there's no ground to land on. The Sun is a ball of hot gas, called plasma. You would just keep sinking.",
             "0", "solid ground on the Sun"),
        card("Its gravity is also about twenty-eight times stronger than Earth's. A person who weighs seventy kilograms at "
             "home would feel almost two tons heavy.", "28×", "Earth's gravity", "70 kg would feel like 2 tons"),
        question("So here's my second question. If you could send one thing to touch the surface of the Sun, what would you "
                 "send, and why?", "If you could send one thing to touch the Sun, what would it be?"),

        img("Now let's dive inside. Below the surface, hot gas boils up and sinks down in giant loops. This layer is called "
            "the convection zone.", [SUN], chapter="Inside the Sun", headline="The boiling layer"),
        img("Deeper still, the gas is so crowded that light can't travel freely. A ray of light bounces from atom to atom, "
            "in random directions.", [SUN2], headline="A maze for light"),
        card("Light made in the core may take tens of thousands of years, maybe even more than a hundred thousand years, to "
             "find its way out. Then just eight minutes to reach you.", "100,000+ years", "for light to escape the Sun",
             "then 8 minutes to Earth"),
        img("So the sunlight warming your face today started its journey long before the first cities were built.",
            [SUNSET]),

        img("Finally, the core. The heart of the Sun.", [SUN], chapter="The core", headline="The core"),
        card("It's about fifteen million degrees Celsius, and the gas is packed so tightly that it's about one hundred fifty "
             "times denser than water.", "15 million °C", "the Sun's core", "about 150× denser than water"),
        img("Here, hydrogen atoms smash together and fuse into helium. That's nuclear fusion, and it's what makes the Sun shine.",
            [FLARE4], headline="Nuclear fusion"),
        card("Every second, the Sun turns about four million tons of itself into pure energy.", "4 million tons",
             "turned into energy every second"),
        img("It has been doing this for about four and a half billion years. And it has enough fuel to keep going for about "
            "five billion more.", [SUN2]),
        img("So, how far would you really get? Without protection, a few million kilometers from home. With the best shield "
            "humans have ever built, a few million kilometers from the Sun. Nothing can go further. Not yet.",
            [PARKER], headline="The verdict"),

        img("And here's the beautiful part. Earth sits at just the right distance. A little closer, and our oceans would "
            "boil away, like on Venus. A little farther, and they'd freeze.", [EARTH], chapter="The perfect distance",
            headline="Just right"),
        img("Our atmosphere and magnetic field catch the dangerous particles and turn them into the northern lights.",
            [AURORA]),
        img("But the Sun won't stay the same forever. Very slowly, over hundreds of millions of years, it's getting brighter.",
            [SUN2], chapter="The Sun's future", headline="Slowly brightening"),
        card("In about a billion years, it may be bright enough to start boiling Earth's oceans away.", "~1 billion years",
             "until Earth gets too hot"),
        img("In about five billion years, the Sun will run low on fuel in its core and swell into a red giant, hundreds of "
            "times wider than today. Mercury and Venus will be swallowed.", [MARSSUNSET], headline="A red giant"),
        img("Finally, it will puff its outer layers into space as a glowing cloud, like this one, and leave behind a small, "
            "hot core called a white dwarf, about the size of Earth.", [RING], headline="A glowing farewell"),
        img("But that's an unimaginably long time away. For now, and for longer than humans can imagine, our star will "
            "keep shining just as it does today.", [LADEE]),
        img("So the star that would destroy you in seconds up close is the same star that gives you every sunrise.",
            [SUNSET]),
        question("Now my last question. What should we never get close to next? A neutron star? A supernova? Tell us in "
                 "the comments.", "What should we never get close to next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== NEUTRON STAR
VIDEOS.append(dict(
    slug="never-meet-neutron-star", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Want to Meet a Neutron Star",
    screen_title="Why You'd Never Want to Meet a Neutron Star",
    subtitle="The strangest objects in the universe",
    yt_title="Why You'd Never Want to Meet a Neutron Star",
    intro=("A neutron star is the crushed heart of a dead star: heavier than the Sun, smaller than a city, spinning hundreds "
           "of times a second. We fly to one and find out what its gravity, its radiation and its magnetic field would do to you, "
           "visit the pulsars and magnetars, and see how colliding neutron stars made the gold in your jewelry."),
    questions=["Did you know a teaspoon of a neutron star would weigh about a billion tons?",
               "Would you rather visit a pulsar or a magnetar, from a very safe distance?",
               "What should we never get close to next?"],
    hashtags="#neutronstar #space #astronomy #physics #science",
    tags=["why you'd never", "neutron star", "what if you went to a neutron star", "pulsar", "magnetar",
          "neutron star collision", "kilonova", "where does gold come from", "supernova", "crab nebula",
          "dead stars"] + COMMON_TAGS,
    thumbnail={"files": [NS], "query": "neutron star illustration", "white": "IT FLATTENS", "accent": "YOU..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Somewhere in our galaxy, there's an object heavier than the Sun, squeezed into a ball smaller than a city. "
              "It spins hundreds of times a second. And if you got close, it would flatten you thinner than a sheet of paper.",
              [NS], "neutron star illustration", "The strangest star"),
        img(SUB_LINE + "Today we visit a neutron star, and find out why you'd never want to meet one.", [MW2],
            subscribe=True),

        img("To understand a neutron star, we have to watch a giant star die. Stars much heavier than our Sun burn their fuel "
            "fast, in just a few million years.", [R136], chapter="How a neutron star is born", headline="A giant star"),
        img("When the fuel runs out, the core can no longer hold itself up against its own weight. In less than a second, "
            "it collapses.", [SN1987], headline="Collapse"),
        img("The outer layers blast away in a supernova, one of the brightest explosions in the universe. For a few weeks, "
            "a single dying star can outshine its whole galaxy.", [KEPLER_SN], headline="Supernova"),
        img("In the year ten fifty-four, astronomers in China recorded a new star so bright it was visible in daylight for "
            "weeks. Today we can still see the wreckage: the Crab Nebula.", [CRAB], headline="The Crab Nebula"),
        img("And right in its center, there's what was left behind: a neutron star, still spinning, still glowing.",
            [CRABHEART]),

        img("So what is a neutron star? Imagine squeezing a star so hard that its atoms are crushed. Electrons are pushed into "
            "protons, and they turn into neutrons.", [NS], chapter="Small but impossibly heavy",
            headline="Crushed atoms"),
        card("The result is a ball only about twenty kilometers wide. About the size of a city.", "~20 km", "wide",
             "about the size of a city"),
        card("But it weighs more than our Sun. Usually about one and a half times as much.", "1.4 Suns", "of mass",
             "squeezed into a city-sized ball"),
        card("A single teaspoon of neutron star material would weigh about a billion tons. More than every car on Earth put "
             "together.", "1 billion tons", "per teaspoon"),
        question("Here's my first question. Did you know a single teaspoon of a neutron star would weigh about a billion "
                 "tons? Tell us in the comments.", "Did you know a teaspoon of a neutron star weighs about a billion tons?"),

        img("Now let's fly closer. The nearest known neutron stars are hundreds of light-years away. That's a good thing.",
            [MW3], chapter="Getting closer", headline="Hundreds of light-years away"),
        img("From a distance, you'd see a tiny, brilliant point, glowing in X-rays. Its surface can be around a million "
            "degrees Celsius.", [CRABX], headline="Glowing in X-rays"),
        img("As you approach, the first danger is radiation. Many neutron stars blast out X-rays and gamma rays, enough to "
            "kill an unprotected astronaut long before arrival.", [PULSAR], headline="Radiation"),
        img("Then there's the gravity. The pull is so strong that it bends light around the star. From close by, you could "
            "see part of its back side.", [NS], headline="Light bends"),
        card("At the surface, gravity is about two hundred billion times stronger than on Earth.", "200 billion×",
             "Earth's gravity"),
        card("Drop something from just one meter high, and it would hit the ground at about two thousand kilometers per "
             "second. More than seven million kilometers an hour.", "2,000 km/s", "falling just 1 meter"),
        img("And long before you reached the surface, the difference in pull between your feet and your head would stretch "
            "you apart. Then you'd be flattened into a layer thinner than a sheet of paper.", [NS],
            headline="Flattened"),
        img("Its surface is the smoothest thing we know. The tallest mountains are thought to be less than a millimeter high. "
            "Gravity pulls everything flat.", [NS], headline="The smoothest ball"),

        img("So what's inside? Nobody has ever seen. But physicists have some amazing ideas.", [NS],
            chapter="Inside a neutron star", headline="What's inside?"),
        img("The outer crust is thought to be a solid shell of iron nuclei, under a thin, hot atmosphere just centimeters "
            "thick.", [CRABX], headline="An iron crust"),
        img("Deeper down, the nuclei may be squeezed into strange shapes, like spaghetti and lasagna sheets. Physicists "
            "really call it nuclear pasta.", [VELA], headline="Nuclear pasta"),
        card("Computer models suggest nuclear pasta could be the strongest material in the universe, about ten billion times "
             "stronger than steel.", "10 billion×", "stronger than steel", "according to computer models"),
        img("And at the very center? Maybe a soup of neutrons. Maybe something even stranger, made of quarks, the building "
            "blocks inside protons and neutrons. It's one of the great open questions in physics.", [PULSAR],
            headline="The deepest mystery"),
        img("To find out, an instrument on the International Space Station called NICER watches neutron stars in X-rays, "
            "measuring their size and weight very precisely.", [ISSMORN], headline="NICER on the ISS"),
        img("Sometimes the crust cracks under the strain. These starquakes can make a pulsar suddenly change its spin, a "
            "little glitch in its cosmic clock.", [CRABHEART], headline="Starquakes"),
        card("And there's a limit. If a neutron star gains too much mass, around two to three times our Sun, nothing can "
             "hold it up anymore. It collapses into a black hole.", "2–3 Suns", "the limit before a black hole"),

        img("Many neutron stars spin incredibly fast. When a star collapses, it spins faster, like an ice skater pulling in "
            "her arms.", [PULSAR], chapter="Cosmic lighthouses", headline="Spinning faster"),
        img("Some sweep beams of radio waves across space, like a lighthouse. Each time the beam passes Earth, we see a pulse. "
            "We call them pulsars.", [PULSAR], headline="Pulsars"),
        img("In nineteen sixty-seven, a young astronomer named Jocelyn Bell Burnell noticed a strange, perfectly regular "
            "signal. It was so regular that her team jokingly labeled it L G M one: little green men.", [MW2],
            headline="Little green men?"),
        img("It wasn't aliens. It was the first pulsar ever found. A spinning dead star.", [CRABHEART]),
        card("The fastest pulsar known spins seven hundred sixteen times every second. Its surface moves at about a quarter "
             "of the speed of light.", "716", "spins per second"),
        img("Pulsars keep time almost as well as atomic clocks. Scientists use them to search for ripples in space itself. "
            "And some even have planets, worlds bathed in deadly radiation.", [PULSARPLANET], headline="Pulsar planets"),

        img("But the most terrifying neutron stars are called magnetars.", [MAGNETAR], chapter="Magnetars",
            headline="Magnetars"),
        card("Their magnetic fields can be about a thousand trillion times stronger than Earth's. The strongest magnets in "
             "the universe.", "1,000 trillion×", "Earth's magnetic field"),
        img("From halfway to the Moon, a magnetar would wipe every credit card on Earth. And from about a thousand kilometers "
            "away, its field would pull apart the atoms in your body.", [MAGNETAR2], headline="It pulls atoms apart"),
        img("In two thousand four, a magnetar about fifty thousand light-years away released a giant flare. It was so "
            "powerful that it disturbed Earth's upper atmosphere, from the other side of the galaxy.", [MAGNETAR],
            headline="A flare felt on Earth"),
        question("Here's my second question. If you had to visit one, from a very safe distance: a pulsar, or a magnetar? "
                 "Tell us which one, and why.", "Pulsar or magnetar: which would you visit, from a safe distance?"),

        img("And sometimes, two neutron stars orbit each other. Slowly, over millions of years, they spiral closer.",
            [MERGE], chapter="When neutron stars collide", headline="A deadly dance"),
        img("In the final seconds, they whirl around each other hundreds of times a second, and crash.", [MERGE]),
        img("On August seventeenth, twenty seventeen, detectors on Earth felt the ripples in space from one of these crashes, "
            "a hundred thirty million light-years away. Then telescopes around the world saw the flash.", [KILONOVA],
            headline="August 17, 2017"),
        img("The explosion, called a kilonova, forged heavy elements: gold, platinum, and more. Enough to outweigh Earth many "
            "times over.", [KILONOVA], headline="A gold factory"),
        img("Much of the gold on Earth was probably made this way, long before our solar system was born. The gold in a ring "
            "or a necklace may have come from neutron stars colliding.", [CITY], headline="The gold in your jewelry"),

        img("How many neutron stars are out there? Astronomers think our galaxy may hold around a hundred million of them. "
            "Most are old, cold and dark, and we'll never see them.", [GC], chapter="How many are out there?",
            headline="About 100 million"),
        card("So far, we've found more than three thousand pulsars, mostly with radio telescopes.", "3,000+",
             "pulsars discovered"),
        img("What if one wandered into our solar system? Even passing far beyond Neptune, its gravity could scramble the "
            "orbits of the planets. Thankfully, no known neutron star is headed our way.", [SOLSYS],
            headline="A wandering dead star?"),
        img("So, would you ever want to meet a neutron star? Not up close. The radiation, the gravity, and the magnetism would "
            "each destroy you long before you reached it.", [NS], chapter="The verdict", headline="The verdict"),
        img("But from far away, they are some of the most useful objects in the universe. They test Einstein's theories, keep "
            "cosmic time, and they made some of the atoms around you.", [VELA]),
        img("Every time you see something golden, remember. It might be a souvenir from two dead stars.", [TYCHO]),
        question("Now my last question. What should we never get close to next? Tell us in the comments.",
                 "What should we never get close to next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== ASTEROID
VIDEOS.append(dict(
    slug="never-survive-asteroid-impact", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Survive a Giant Asteroid Impact",
    screen_title="Why You'd Never Survive an Asteroid Impact",
    subtitle="And how we're learning to stop one",
    yt_title="Why You'd Never Survive a Giant Asteroid Impact",
    intro=("What would actually happen if a giant asteroid hit Earth? We look at the rocks that hit us every day, the "
           "Tunguska blast that flattened 80 million trees, the asteroid that ended the dinosaurs near Mexico, and the moment "
           "humans first pushed an asteroid off course. Could we stop the next one?"),
    questions=["Did you know dozens of tons of space dust fall on Earth every day?",
               "Do you think we would spot a dangerous asteroid in time?",
               "What should we never get close to next?"],
    hashtags="#asteroid #space #astronomy #planetarydefense #science",
    tags=["why you'd never survive", "asteroid impact", "what if an asteroid hit earth", "chicxulub",
          "tunguska event", "dart mission", "planetary defense", "asteroid", "meteor", "dinosaurs extinction",
          "apophis"] + COMMON_TAGS,
    thumbnail={"files": [CHICX], "query": "asteroid impact Earth", "white": "IT'S", "accent": "COMING..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Sixty-six million years ago, a mountain-sized rock fell out of the sky. In a single day, the world changed "
              "forever. Could it happen again? And what would it be like to be there?",
              [CHICX], "asteroid impact Earth", "Rocks from the sky"),
        img(SUB_LINE + "Today we find out why you'd never survive a giant asteroid impact, and how humans are learning to "
            "stop one.", [MW], subscribe=True),

        img("Our solar system is full of leftover rubble from when the planets formed: asteroids, mostly orbiting between "
            "Mars and Jupiter.", [VESTA], chapter="Rubble from the beginning", headline="Leftover rubble"),
        img("Some are huge. Vesta, one of the biggest, is over five hundred kilometers wide.", [VESTA], headline="Vesta"),
        img("Some are piles of loose rubble, barely holding together, like the asteroid Bennu, visited by NASA's OSIRIS-REx "
            "spacecraft.", [BENNU], headline="Bennu"),
        img("Others come in pairs, two rocks orbiting each other, like this one.", [KW4], headline="Double asteroids"),
        img("And some cross Earth's orbit. These are called near-Earth asteroids.", [EROS], headline="Near-Earth asteroids"),

        img("In fact, Earth gets hit every single day. Not by big rocks, but by dust and pebbles.", [METEORS],
            chapter="Earth gets hit every day", headline="Every day"),
        card("Scientists estimate that dozens of tons of space material fall on Earth every day. Most of it as tiny "
             "dust.", "dozens of tons", "of space dust every day"),
        img("When a small grain burns up in our atmosphere, we see a shooting star.", [ORIONIDS], headline="Shooting stars"),
        img("Bigger pieces sometimes survive and land as meteorites. This one, the Willamette meteorite, weighs over "
            "fifteen tons.", [WILLAMETTE], headline="Meteorites"),
        img("Some meteorites are older than the Earth itself. Holding one is like holding a piece of the birth of the solar "
            "system.", [ALLENDE]),
        question("So here's my first question. Did you know that dozens of tons of space dust land on Earth every day? "
                 "Tell us in the comments.", "Did you know dozens of tons of space dust fall on Earth every day?"),

        img("Sometimes, a bigger rock arrives. On the morning of February fifteenth, twenty thirteen, a space rock about "
            "twenty meters wide streaked over the city of Chelyabinsk, in Russia.", [METEORS2], chapter="Chelyabinsk, 2013",
            headline="Chelyabinsk"),
        img("For a moment, it shone brighter than the Sun. Then it exploded high in the air, about thirty kilometers up.",
            [METEORS], headline="Brighter than the Sun"),
        card("The shock wave arrived over a minute later. It shattered windows across the city, and around fifteen hundred "
             "people were injured, mostly by flying glass.", "~1,500", "people injured", "mostly by broken windows"),
        img("Many people had walked to their windows to look at the bright flash. That's why scientists now say: if you ever "
            "see a huge fireball, stay away from windows for a couple of minutes.", [CITY], headline="A life-saving tip"),
        img("But every century or so, something much bigger arrives. On June thirtieth, nineteen oh eight, a space rock "
            "exploded over Siberia, near the Tunguska river.", [TUNG], chapter="Tunguska, 1908", headline="Tunguska"),
        card("It was probably only about fifty or sixty meters wide. It exploded in the air, several kilometers up.",
             "~50 m", "rock", "exploded in the air"),
        card("The blast flattened around eighty million trees over more than two thousand square kilometers.",
             "80 million", "trees flattened"),
        img("It was so remote that, as far as we know, no one was killed. If it had exploded over a city, it could have "
            "destroyed it.", [TUNG], headline="If it hit a city"),

        img("Now let's imagine the real monster. Sixty-six million years ago, an asteroid about ten kilometers wide headed "
            "straight for Earth.", [CHICX], chapter="The day the dinosaurs ended", headline="10 km wide"),
        card("It was traveling at about twenty kilometers per second. It crossed our whole atmosphere in just a few seconds.",
             "20 km/s", "impact speed", "through the atmosphere in a few seconds"),
        img("It hit near what is now the Yucatán Peninsula, in Mexico, and left a crater about one hundred eighty kilometers "
            "wide, now buried underground.", [CHICX], headline="Yucatán, Mexico"),
        card("The energy released was billions of times greater than the bomb dropped on Hiroshima.", "billions ×",
             "the Hiroshima bomb"),
        img("What would it have been like to be there? If you stood within hundreds of kilometers, the fireball would reach "
            "you first. Then the blast wave, then a rain of molten rock falling from the sky.", [CHICX],
            headline="The first minutes"),
        img("Along the coasts, giant tsunamis swept inland. Earthquakes shook the whole planet.", [OCEAN],
            headline="Tsunamis"),
        img("And then, darkness. Dust and soot filled the sky. For months, maybe years, the Sun was dimmed, plants struggled, "
            "and the planet cooled.", [THUNDER], headline="Darkness"),
        card("About three out of every four species on Earth disappeared, including all the big dinosaurs.", "~75%",
             "of species lost"),
        img("But small creatures survived. Among them were tiny mammals, our distant ancestors. And some dinosaurs survived "
            "too. We call them birds.", [EARTH], headline="The survivors"),
        question("Here's my second question. Do you think we would spot a dangerous asteroid in time to stop it? Tell us "
                 "in the comments.", "Do you think we'd spot a dangerous asteroid in time?"),

        img("So, are we in danger today? Astronomers watch the sky every night, searching for near-Earth asteroids.", [STARGAZE],
            chapter="Are we in danger?", headline="Watching the sky"),
        card("More than thirty-five thousand near-Earth asteroids have been found so far.", "35,000+",
             "near-Earth asteroids found"),
        img("The good news: astronomers believe they've found more than nine out of ten of the giant ones, a kilometer or "
            "bigger. None of them is on course to hit us in the next hundred years.", [EROS],
            headline="The giants are tracked"),
        img("The harder part is the smaller ones, the size of a stadium or a city block. Many of those are still out there, "
            "unseen.", [BINARY]),
        img("Why do we miss them? Many approach from the direction of the Sun, where its glare hides them, just like "
            "Chelyabinsk did.", [SUN2], headline="Hidden in the glare"),
        img("That's why NASA is building a new space telescope called NEO Surveyor. It will hunt for asteroids in infrared "
            "light, where even dark rocks glow with warmth.", [EROS], headline="NEO Surveyor"),
        img("Look at our Moon to see what we're dealing with. With no air and no weather to erase them, its craters record "
            "billions of years of impacts.", [EARTHMOON], headline="The Moon remembers"),
        img("In early twenty twenty-five, a newly found asteroid, twenty twenty-four Y R four, briefly had about a three "
            "percent chance of hitting Earth in twenty thirty-two. More observations ruled that out.", [KW4],
            headline="A close call on paper"),
        img("And on April thirteenth, twenty twenty-nine, the asteroid Apophis will pass closer to Earth than some of our "
            "satellites. Millions of people will see it with their own eyes. But it will miss.", [EROS],
            headline="Apophis, 2029"),

        img("But what if one was coming? In twenty twenty-two, humans tried something for the very first time.", [DART],
            chapter="Pushing an asteroid", headline="The DART mission"),
        img("NASA's DART spacecraft flew straight into a small asteroid called Dimorphos, which orbits a bigger one, "
            "Didymos.", [DIDY], headline="Target: Dimorphos"),
        card("On September twenty-sixth, twenty twenty-two, it hit at about twenty-two thousand kilometers per hour.",
             "Sept 26, 2022", "DART hits Dimorphos"),
        img("The impact blasted out a huge trail of debris, like a comet's tail. Hubble even spotted boulders drifting away.",
            [TWINTAIL], headline="A tail of debris"),
        card("And it worked. Dimorphos's orbit got shorter by about thirty-two minutes. Humans had changed the path of a "
             "celestial body for the first time.", "32 min", "shorter orbit after DART"),
        img("Europe's Hera spacecraft is on its way to inspect the crater up close, to learn exactly how hard we pushed.",
            [BOULDERS], headline="Hera: the follow-up"),

        img("Asteroids aren't only dangerous. They may also have helped make life possible.", [BENNU],
            chapter="Messengers from the past", headline="Not only dangerous"),
        img("Japan's Hayabusa two brought pieces of the asteroid Ryugu back to Earth in twenty twenty. NASA's OSIRIS-REx "
            "returned samples of Bennu in twenty twenty-three.", [HAYABUSA], headline="Samples brought home"),
        img("Inside the Bennu samples, scientists found amino acids, the building blocks of proteins, and all five of the "
            "bases used in DNA and RNA.", [BENNU], headline="Building blocks of life"),
        img("So long ago, rocks from space may have delivered some of the ingredients of life to the young Earth. The same "
            "kind of rocks that, much later, ended the age of dinosaurs.", [EARTHMOON], headline="Givers and takers"),
        img("So, would you survive a giant asteroid impact? Not if you were anywhere near it. But the most important lesson "
            "is this: for the first time in Earth's history, a species can see them coming.", [EARTH],
            chapter="The verdict", headline="The verdict"),
        img("The dinosaurs had no telescopes and no space program. We do. If we find a dangerous asteroid years in advance, "
            "a small push may be all it takes.", [STARGAZE]),
        question("Now my last question. What should we never get close to next? Tell us in the comments.",
                 "What should we never get close to next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))


if __name__ == "__main__":
    for v in VIDEOS:
        json.dump(v, open(f"longform/{v['slug']}.json", "w"), ensure_ascii=False, indent=1)
        words = sum(len(s["text"].split()) for s in v["segments"])
        print(v["slug"], len(v["segments"]), "segments", words, "words", f"~{words/140:.1f} min")
