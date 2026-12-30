"""Ep 198-209 (late Jan / early Feb 2027): the STYLE.md mix — aliens & first contact (our best Shorts),
'easy to ask, hard to digest' questions, what-ifs and body-in-space, and insane numbers.
105-140 words each, most surprising fact in the first 10 s, debate question + follow at the end.
Run once from the repo root; re-running overwrites the 'Next stop' teasers set afterwards."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen128 as g
from gen128 import T, I, C, E

g.EPS.clear()
ep = g.ep
HUDF = "Hubble ultra deep field high rez edit1"
EARTH = "The Earth seen from Apollo 17"
MW = "A Dark Sky Full of Light (horalek-vst-milky-way)"
CMB = "Cosmic Microwave Background (CMB)"
LANI = "Laniakea Supercluster (Cropped)"
ANDRO = "Andromeda Galaxy (with h-alpha)"
M13 = "Heart of M13 Hercules Globular Cluster"
ARECIBO = "Arecibo Observatory Aerial View"
ISSVIEW = "ISS043-E-143486 - View of Earth"
GALCEN = "Center of the Milky Way Galaxy IV – Composite"
CUPOLA = "ISS-68 NASA astronaut Frank Rubio peers through a window in the cupola"
ISSDRAGON = "The station pictured from the SpaceX Crew Dragon 5"
ISSMORN = "Good Morning From the International Space Station"
MEIR = "NASA astronaut Jessica Meir’s reflection is captured in a spacesuit helmet visor (iss074e0336282)"
AURORA = "Aurora Australis From ISS"
SLEEP = "Temporary Sleep Station"
COMA = "Coma Cluster (noirlab2420a)"
SHAPLEY = "More Galaxies of the Shapley Supercluster (28330672719)"
COSMICWEB = "Cosmic Web and Slime Mold (2020-11-4635)"
SATURN = "Saturn global view from Cassini, rings open Better Colour"
VESTA = "Vesta in natural color"
BENNU = "Bennu mosaic OSIRIS-REx (square)"
JUPITER = "Jupiter OPAL 2024"
JUNO = "Jupiter and the Great Red Spot - Juno Perijove 7"
JUPCASSINI = "Portrait of Jupiter from Cassini"
PARKES = "CSIRO ScienceImage 4350 CSIROs Parkes Radio Telescope with moon in the background"
JETS = "Artist’s illustration of galaxy with jets from a supermassive black hole"
BHDISK = "Artist's impression of a black hole and accretion disk (Black-Hole-5K)"
PPDISK = "HD 163296 protoplanetary disk by ALMA (16CB25B)"
PULSAR = "PIA21085 - Pulsar Artist's Concept"
TREX = "Tyrannosaurus Rex (Zhengzhou)"
CHIX = "Chicxulub impact - artist impression"
CITY = "Earth's City Lights by DMSP, 1994-1995 (large)"
SPITZER = "Milky Way IR Spitzer"
OMEGA = "Omega Centauri by ESO"
BUBBLE = "Leptonic event in Gargamelle bubble chamber"
CERN = "CERN Collider, France-Switzerland (ASTER)"
ORION = "Orion Nebula - Hubble 2006 mosaic 18000"

ep(198, "arecibo-message", "Message to the Stars", "We Sent Aliens a Message in 1974. What Did It Say?", "📡",
   "On November 16, 1974, the Arecibo telescope beamed 1,679 bits toward the star cluster M13: numbers, DNA, a human figure and our solar system. It will arrive in about 25,000 years.",
   ["arecibo message", "message to aliens", "m13", "seti", "first contact", "aliens"], "#aliens #seti #space",
   [T("In 1974, we sent a message to aliens. It's still flying through space right now.", commons=[M13]),
    I("It was beamed from the giant Arecibo radio telescope in Puerto Rico, on November sixteenth, nineteen seventy-four.", "Arecibo, 1974", commons=[ARECIBO]),
    C("The whole message was just one thousand six hundred and seventy-nine ones and zeros. It took less than three minutes to send.", "1,679", "ones and zeros"),
    I("Arranged in a grid, they draw a picture: numbers, the chemistry of DNA, a little human, our solar system, and the telescope itself.", "A picture of us", wiki="Arecibo message"),
    I("It was aimed at M13, a cluster of hundreds of thousands of stars.", "Target: M13", commons=[M13]),
    C("It will get there in about twenty-five thousand years. Any reply would take another twenty-five thousand to come back.", "25,000", "years to arrive"),
    E("Should we have sent it? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(199, "how-fast-are-you-moving", "Full Speed", "How Fast Are You Moving Right Now?", "🚀",
   "Sitting still, you spin with Earth at up to 1,670 km/h, orbit the Sun at about 107,000 km/h, and circle the galaxy at about 800,000 km/h, while the Milky Way itself races through the universe.",
   ["how fast are you moving", "earth speed", "earth orbit", "milky way", "galactic year", "insane space facts"], "#space #earth #mindblown",
   [T("You're sitting still, right? Actually, you're moving faster than a bullet. Much faster.", commons=[EARTH]),
    C("First, Earth spins. At the equator, you're carried around at about one thousand six hundred and seventy kilometers per hour.", "1,670 km/h", "Earth's spin"),
    C("Second, Earth races around the Sun at about one hundred and seven thousand kilometers per hour.", "107,000 km/h", "around the Sun"),
    I("Third, the Sun drags all of us around the Milky Way at roughly eight hundred thousand kilometers per hour. One lap takes about two hundred and thirty million years.", "Around the galaxy", commons=[GALCEN]),
    I("And the whole galaxy is rushing through the universe at more than two million kilometers per hour.", "Through the universe", commons=[LANI]),
    I("You don't feel any of it, because everything around you moves with you, smoothly, at the same speed.", "So why can't you feel it?", commons=[ISSVIEW]),
    E("Did you feel dizzy just now? Yes or no in the comments, and follow for the next stop.", commons=[MW])])

ep(200, "why-does-anything-exist", "Why Anything?", "Why Does Anything Exist at All?", "❓",
   "The Big Bang should have made equal amounts of matter and antimatter, which destroy each other. About one particle in a billion survived, and nobody knows why. Everything you see is the leftover.",
   ["why does anything exist", "antimatter", "matter antimatter asymmetry", "big bang", "cern", "mind blowing space"], "#universe #antimatter #mindblown",
   [T("By the rules of physics, you shouldn't exist. Nothing should.", commons=[ORION]),
    I("The Big Bang should have made two things in exactly equal amounts: matter, and its mirror twin, antimatter.", "Matter and antimatter", commons=[CMB]),
    I("When matter meets antimatter, both vanish in a flash of energy. So the whole universe should have wiped itself out.", "They destroy each other", commons=[BUBBLE]),
    C("But it didn't. For every billion particles that were destroyed, about one particle of matter survived.", "1 in a billion", "survived"),
    I("Every star, every planet, and every atom in you is made from those leftovers.", "You are the leftovers", commons=[HUDF]),
    I("Why matter won is still one of the biggest unsolved mysteries in physics. Scientists at CERN are still hunting for the answer.", "Still unsolved", commons=[CERN]),
    E("Does it feel lucky, or strange, that anything exists? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(201, "heart-in-space", "Round Heart", "What Happens to Your Heart in Space?", "❤️",
   "A NASA-backed study of 12 astronauts found the heart becomes about 9.4% more spherical in space, because it no longer has to pump against gravity. It returns to its normal shape back on Earth.",
   ["heart in space", "astronaut heart", "effects of spaceflight", "iss", "astronaut life", "human body in space"], "#astronaut #space #science",
   [T("Go to space, and your heart starts to change shape. It becomes rounder.", commons=[MEIR]),
    I("On Earth, your heart is always fighting gravity, pushing blood up to your brain.", "Fighting gravity", commons=[EARTH]),
    I("In orbit, there's nothing to fight. Blood floats up toward your head, and the heart's job suddenly gets easier.", "No more uphill", commons=[ISSMORN]),
    C("Scientists scanned the hearts of twelve astronauts. In space, their hearts became about nine percent more round.", "9.4%", "rounder in space"),
    I("A heart that works less can also lose strength, like any muscle you don't use. That's why astronauts exercise for about two hours a day.", "Use it or lose it", commons=[CUPOLA]),
    I("The good news: back on Earth, the heart returns to its normal shape.", "Back to normal", commons=[ISSDRAGON]),
    E("Would you risk a rounder heart for a trip to space? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(202, "aliens-watching-dinosaurs", "Dinosaur TV", "Could Aliens Be Watching Dinosaurs Right Now?", "🦖",
   "Light from Earth takes time to travel. To someone about 66 million light-years away with a powerful enough telescope, Earth would look as it did on the day the dinosaurs' asteroid hit.",
   ["aliens watching earth", "speed of light", "dinosaurs", "chicxulub", "looking back in time", "aliens"], "#aliens #dinosaurs #space",
   [T("Somewhere out there, aliens could be watching dinosaurs on Earth, live.", commons=[ANDRO]),
    I("Light takes time to travel. So the farther away you are, the older the Earth you see.", "Old light", commons=[EARTH]),
    I("From about four and a half thousand light-years away, you'd see people building the pyramids of Egypt.", "Pyramids under construction", wiki="Giza pyramid complex"),
    I("Go farther, and you'd see dinosaurs walking across the land.", "Dinosaurs", commons=[TREX]),
    C("And from about sixty-six million light-years away, you'd see the giant asteroid hit, right now.", "66 million", "light-years away"),
    I("You'd need a telescope far bigger than anything we can build. But the light is out there, flying away from us, carrying our whole history.", "Our history, flying away", commons=[CHIX]),
    E("What moment in history would you want to watch? Tell me in the comments, and follow for the next stop.", commons=[CITY])])

ep(203, "biggest-thing-in-the-universe", "The Biggest Thing", "What's the Biggest Thing in the Universe?", "🔭",
   "In 2025 astronomers described Quipu, a chain of galaxy clusters about 1.3 billion light-years long with the mass of some 200 quadrillion Suns, one of the largest structures ever found.",
   ["biggest thing in the universe", "quipu", "largest structure", "superclusters", "cosmic web", "scale of the universe"], "#universe #space #mindblown",
   [T("What's the biggest thing in the universe? It's so big, light needs over a billion years to cross it.", commons=[COMA]),
    I("Galaxies aren't scattered randomly. They clump into clusters, and clusters link into giant threads, like a cosmic web.", "The cosmic web", commons=[COSMICWEB]),
    I("In twenty twenty-five, astronomers mapped one of the biggest threads ever found. They named it Quipu, after the knotted strings the Inca used for counting.", "Quipu", commons=[SHAPLEY]),
    C("It's about one point three billion light-years long. You could line up more than ten thousand Milky Ways along it.", "1.3 billion", "light-years long"),
    C("It weighs as much as about two hundred quadrillion Suns.", "200 quadrillion", "Suns"),
    I("And our own galaxy is a tiny speck, on the edge of a web just like it.", "We are a speck", commons=[LANI]),
    E("Does that make you feel tiny, or special? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(204, "why-is-everything-round", "Why So Round?", "Why Is Everything in Space Round?", "🪐",
   "Anything big enough is pulled into a ball by its own gravity. Small asteroids stay lumpy; Saturn's fast spin squashes it about 10% wider at the equator.",
   ["why are planets round", "hydrostatic equilibrium", "gravity", "mimas", "saturn", "space facts"], "#planets #gravity #space",
   [T("Planets, stars, moons. Why is almost everything big in space a perfect ball?", commons=[SATURN]),
    I("It's gravity. Every bit of a planet pulls on every other bit, toward the middle.", "Gravity pulls inward", commons=[EARTH]),
    I("A ball is the shape where every part is as close to the center as it can get. So gravity squeezes big things round.", "The only shape that fits", commons=[JUNO]),
    I("Small things don't have enough gravity to win. That's why little asteroids look like potatoes.", "Too small to be round", commons=[BENNU]),
    I("The magic size is a few hundred kilometers. Saturn's moon Mimas, about four hundred kilometers wide, is one of the smallest round worlds.", "Just big enough", wiki="Mimas (moon)"),
    C("And spinning squashes them. Saturn spins so fast, it's about ten percent wider at its middle than from top to bottom.", "10%", "wider at the middle"),
    E("Did you ever notice Saturn isn't perfectly round? Yes or no in the comments, and follow for the next stop.", commons=[SATURN])])

ep(205, "if-jupiter-became-a-star", "Jupiter the Star", "What If Jupiter Became a Star?", "⭐",
   "Jupiter would need about 80 times more mass to start fusing hydrogen as a small red dwarf; about 13 times its mass makes a brown dwarf. Our solar system would have two suns.",
   ["jupiter star", "failed star", "red dwarf", "brown dwarf", "what if", "jupiter"], "#jupiter #whatif #space",
   [T("What if Jupiter switched on, and we had two suns in the sky?", commons=[JUPITER]),
    I("Jupiter is made of the same stuff as the Sun: mostly hydrogen and helium.", "Made like a star", commons=[JUNO]),
    I("It's already huge. It has more than twice the mass of all the other planets combined.", "A giant already", commons=[JUPCASSINI]),
    C("But to become a real star, it would need about eighty times more mass. Only then would its core get hot enough to fuse hydrogen.", "80x", "more mass needed"),
    I("At about thirteen times its mass, it would become a brown dwarf. Something between a planet and a star, glowing faintly.", "A brown dwarf", wiki="Brown dwarf"),
    I("Even then, it would be a tiny red star, far dimmer than the Sun. But from Earth, it would outshine every other star at night.", "A second sun", wiki="Red dwarf"),
    E("Would you want two suns? Yes or no in the comments, and follow for the next stop.", commons=[JUPITER])])

ep(206, "odd-radio-circles", "Ghost Circles", "What Are These Giant Circles in Space?", "⭕",
   "In 2019 the ASKAP radio telescope in Australia found 'odd radio circles': rings about a million light-years across that are invisible to ordinary telescopes. Nobody is sure what makes them.",
   ["odd radio circles", "orcs", "askap", "meerkat", "space mystery", "unsolved mysteries"], "#spacemystery #universe #space",
   [T("Astronomers found giant rings in space. Each one is ten times wider than our galaxy, and nobody knows what they are.", wiki="Odd radio circle", commons=[JETS]),
    I("In twenty nineteen, a radio telescope in the Australian outback spotted faint, perfect circles in the sky.", "Found in 2019", wiki="Australian Square Kilometre Array Pathfinder"),
    I("Ordinary telescopes see nothing there. The rings only show up in radio waves.", "Invisible to your eyes", commons=[PARKES]),
    C("They're about a million light-years across, and most have a galaxy right in the middle.", "1,000,000", "light-years wide"),
    I("Scientists call them odd radio circles. Maybe giant shock waves from colliding black holes. Maybe a sudden burst of star birth. Nobody knows yet.", "Odd radio circles", commons=[BHDISK]),
    C("Only a handful have ever been found.", "Rare", "only a handful known"),
    E("What do you think made them? Tell me in the comments, and follow for the next stop.", commons=[HUDF])])

ep(207, "how-astronauts-sleep", "Sleeping in Space", "How Do Astronauts Sleep in Space?", "😴",
   "On the space station astronauts sleep in sleeping bags fixed to the wall of a tiny cabin. With 16 sunrises a day they use eye masks, and fans stop exhaled carbon dioxide gathering around their heads.",
   ["sleeping in space", "astronaut sleep", "iss", "astronaut life", "carbon dioxide", "space facts"], "#astronaut #iss #space",
   [T("In space there's no up, no down, and no bed. So how do you sleep?", commons=[AURORA]),
    I("Astronauts zip themselves into sleeping bags, tied to the wall of a cabin about the size of a phone booth.", "Bags on the wall", commons=[SLEEP]),
    I("Without straps, you'd drift around in your sleep and bump into things.", "No straps, no rest", commons=[ISSMORN]),
    I("And there's a hidden danger. With no gravity, the air you breathe out doesn't rise away. It can form a bubble of carbon dioxide around your head. So fans keep the air moving.", "A bubble of your own breath", commons=[CUPOLA]),
    C("The station sees about sixteen sunrises a day, so astronauts wear eye masks to fool their bodies into night.", "16", "sunrises a day"),
    I("Some even wake up with their arms floating in front of them, like a sleepwalker.", "Floating arms", commons=[ISSDRAGON]),
    E("Could you sleep strapped to a wall? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(208, "count-the-stars", "Count Them All", "How Long Would It Take to Count Every Star in Our Galaxy?", "✨",
   "The Milky Way holds roughly 100 to 400 billion stars. Counting one per second without a break would take about 3,000 to 12,700 years.",
   ["how many stars", "milky way stars", "count the stars", "scale of the universe", "insane space facts", "milky way"], "#milkyway #stars #mindblown",
   [T("If you counted one star every second, nonstop, how long until you counted the whole Milky Way?", commons=[MW]),
    C("Our galaxy holds somewhere between one hundred and four hundred billion stars.", "100-400 billion", "stars"),
    C("Counting one per second, with no sleep and no breaks, one hundred billion takes about three thousand two hundred years.", "3,200 years", "for 100 billion"),
    C("If there are four hundred billion, it's almost thirteen thousand years. Longer than all of recorded history.", "12,700 years", "for 400 billion"),
    I("Most of them you'll never see. Dust hides much of the galaxy, and your eyes can only pick out a few thousand stars on a dark night.", "Hidden by dust", commons=[SPITZER]),
    I("And the Milky Way is just one galaxy among hundreds of billions.", "One of many", commons=[HUDF]),
    E("How far do you think you'd get? Tell me in the comments, and follow for the next stop.", commons=[OMEGA])])

ep(209, "why-does-everything-spin", "Why Spin?", "Why Does Everything in Space Spin?", "🌀",
   "Planets, stars and galaxies form from collapsing clouds, and as a cloud shrinks it spins faster, like a skater pulling in their arms. A pulsar called PSR J1748-2446ad spins 716 times a second.",
   ["why does everything spin", "angular momentum", "pulsar", "protoplanetary disk", "venus", "space facts"], "#space #physics #mindblown",
   [T("Earth spins. The Sun spins. Galaxies spin. But why does everything in space spin?", commons=[BHDISK]),
    I("Every star and planet was born from a giant cloud of gas and dust, and those clouds always swirl a little.", "Born spinning", commons=[ORION]),
    I("As gravity pulls a cloud smaller, the swirl speeds up, like a skater pulling in their arms. It flattens into a spinning disk, and planets form inside it.", "The skater trick", commons=[PPDISK]),
    I("And in space, almost nothing slows it down. So it keeps spinning for billions of years.", "Nothing to stop it", commons=[SATURN]),
    C("Squeeze a star down to the size of a city, and you get a pulsar. The fastest known spins seven hundred and sixteen times a second.", "716", "spins per second"),
    I("And Venus spins backward, so slowly that its day lasts longer than its year.", "Venus spins backward", wiki="Venus"),
    E("Would you ride a planet that spins backward? Yes or no in the comments, and follow for the next stop.", commons=[PULSAR])])

if __name__ == "__main__":
    for r in g.build():
        print(r)
