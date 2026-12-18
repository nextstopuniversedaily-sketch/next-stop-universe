"""Ep 177-197 (Jan 2027): the formats doing best on our channel and on other space channels right now —
astronaut 'why' questions about everyday life in space (our 'cry in space' Short: 973 views), hidden things
(our Planet Nine Short: 1,015 views, 95% watched), famous photos with a twist, and simple questions with
mind-bending answers. Shorter than before: 80-115 words (35-45 s).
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
CUPOLA = "ISS-68 NASA astronaut Frank Rubio peers through a window in the cupola"
ISSDRAGON = "The station pictured from the SpaceX Crew Dragon 5"
ISSMORN = "Good Morning From the International Space Station"
EARTHMOON = "Earth, Moon and Lunar Module, AS11-44-6643"
EARTHSET = "Earthset (art002e009288)"
VOYAGER = "Voyager spacecraft"
SUN = "The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819"
SUNSET = "View of sunset over Eyjafjörður in Svalbarðsstrandarhreppur commune, Iceland, 20240715 2237 1028"
ROGUE = "Icy Earth-mass Rogue Planet (SVS14380)"
ORION = "Orion Nebula - Hubble 2006 mosaic 18000"
STARSHIP = "SpaceX Starship ignition during IFT-5"
MOONRISE = "Moon over Horizon - ISS - August 30 2026 (55502157806)"
TRAILS = "Star Trails Above Gemini North (iotw2506a)"
EDWHITE = "Ed White First American Spacewalker - GPN-2000-001180"
AURORA = "Aurora Australis From ISS"

ep(177, "swallowing-in-space", "Swallowing in Space", "How Do You Swallow Food in Space?", "🍴",
   "With no gravity to pull food down, how does it get to your stomach? Your throat muscles do the work, which is why you could even swallow upside down on Earth.",
   ["eating in space", "astronaut food", "swallowing in space", "iss", "astronaut life", "space facts"], "#astronaut #space #iss",
   [T("In space, nothing falls. So how does your food get down to your stomach?", wiki="Space food", commons=[CUPOLA]),
    I("On Earth, it feels like gravity does the job. You swallow, and down it goes.", "Gravity helps... right?", commons=[ISSMORN]),
    I("But gravity isn't really doing it. Your throat and food pipe squeeze the food along in waves, like toothpaste in a tube.", "Your throat squeezes it", commons=[ISSDRAGON]),
    C("It works so well, you could swallow while hanging upside down. Astronauts do it every day.", "Upside down", "and it still works"),
    I("The hard part is before you swallow. Crumbs float off and get into equipment, so bread is out and tortillas are in.", "No crumbs allowed", commons=[CUPOLA]),
    E("Would you trade bread for tortillas to live in space? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(178, "why-astronauts-are-carried", "Carried Home", "Why Are Astronauts Carried Out After Landing?", "🪑",
   "After months in space, astronauts' bodies have forgotten gravity: their balance system is confused and their muscles and bones have weakened. Recovery teams help them out and onto chairs.",
   ["astronaut landing", "astronaut carried", "muscle loss in space", "soyuz landing", "astronaut life", "space facts"], "#astronaut #space #science",
   [T("Why do astronauts get carried out after they land? They're not tired. Their body forgot how gravity works.", commons=[ISSDRAGON], wiki="Soyuz MS-22"),
    I("For months in space, nothing is up or down. Your inner ear, which keeps your balance, stops expecting gravity.", "Balance switched off", commons=[CUPOLA]),
    C("Your muscles shrink, and your bones lose about one percent of their strength every month, even with two hours of exercise a day.", "~1%", "bone loss per month"),
    I("Then you land, and suddenly your arms feel like lead. Standing up can make the room spin.", "Arms like lead", commons=[EARTHSET]),
    I("So recovery teams lift astronauts out and help them into chairs. Walking normally can take days. Full recovery takes months.", "Days to walk again", commons=[ISSMORN]),
    E("Would you spend six months in space, knowing this? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(179, "taller-in-space", "Taller in Space", "Why Do Astronauts Get Taller in Space?", "📏",
   "Without gravity squeezing your spine, the discs between your vertebrae expand. Astronauts can grow up to about 3%, around 5 cm, and shrink back after landing.",
   ["taller in space", "astronaut height", "spine in space", "iss", "astronaut life", "space facts"], "#astronaut #space #science",
   [T("Go to space for a few months, and you come back up to five centimeters taller. For a while.", commons=[CUPOLA], wiki="Effect of spaceflight on the human body"),
    I("On Earth, gravity squeezes your spine all day long. You're actually a little shorter in the evening than in the morning.", "Gravity squeezes you", commons=[SUNSET]),
    C("In space, the squeeze is gone. The soft discs between your bones stretch out, and you can grow up to about three percent taller.", "Up to 3%", "taller in orbit"),
    I("Spacesuits and seats have to be made with room to grow. Some astronauts get back pain from the stretching.", "Room to grow", commons=[EDWHITE]),
    C("And the bad news: back on Earth, gravity squeezes you back down within days.", "Gone", "within days on Earth"),
    E("Would you go to space just to be taller for a while? Comment below, and follow for the next stop.", commons=[EARTH])])

ep(180, "flashes-with-eyes-closed", "Flashes in the Dark", "Why Do Astronauts See Flashes With Their Eyes Closed?", "✨",
   "Since Apollo 11, astronauts have reported flashes of light with their eyes closed. They're caused by cosmic-ray particles shooting through their eyes and brain.",
   ["cosmic ray flashes", "astronaut eyes", "cosmic rays", "apollo 11", "space radiation", "space facts"], "#astronaut #space #science",
   [T("Astronauts close their eyes to sleep, and see flashes of light. Nobody turned on a lamp.", commons=[AURORA], wiki="Cosmic ray visual phenomena"),
    I("It started with the Apollo astronauts in 1969. In the dark, they saw streaks, stars and flashes, with their eyes shut.", "Since 1969", commons=[EARTHMOON]),
    I("The cause: cosmic rays. Tiny particles from exploding stars, moving almost as fast as light.", "Particles from deep space", commons=["Crab Nebula"]),
    C("Some of them shoot straight through the astronaut's eye, or brain, and the eye reads it as a flash of light.", "Zap", "a particle through your eye"),
    I("On Earth, our air and magnetic field block most of them. In space, there's far less protection.", "Earth protects you", commons=[AURORA]),
    E("Would this keep you awake at night in space? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(181, "iss-sixteen-sunrises", "16 Sunrises", "How Many Sunrises Do Astronauts See in One Day?", "🌅",
   "The space station circles Earth about every 90 minutes at roughly 28,000 km/h, so astronauts see about 16 sunrises and 16 sunsets every day.",
   ["iss speed", "sunrise from space", "international space station", "orbit", "astronaut life", "space facts"], "#iss #space #sunrise",
   [T("You get one sunrise a day. Astronauts get sixteen.", commons=[ISSMORN], wiki="International Space Station"),
    C("The space station flies at about twenty-eight thousand kilometers per hour.", "28,000 km/h", "the station's speed"),
    C("That's fast enough to go all the way around the Earth in about ninety minutes.", "90 min", "one lap of Earth"),
    I("So every forty-five minutes or so, the Sun rises. Then it sets again.", "Sunrise every 45 minutes", commons=[MOONRISE]),
    I("To keep their body clocks working, astronauts ignore the Sun and live on London time.", "Living on UK time", commons=[CUPOLA]),
    E("Would you get tired of sixteen sunrises a day? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(182, "why-rockets-go-sideways", "Sideways to Space", "Why Do Rockets Turn Sideways After Launch?", "🚀",
   "Reaching space is easy; staying there is hard. To orbit you need to go sideways at about 7.8 km/s, so rockets tip over soon after launch.",
   ["rocket launch", "orbit explained", "gravity turn", "orbital speed", "spacex", "space facts"], "#rocket #space #spacex",
   [T("Watch a rocket launch closely. It goes up, and then it turns sideways. Why?", commons=[STARSHIP], wiki="Gravity turn"),
    C("Going up to space is the easy part. Space starts just a hundred kilometers above you.", "100 km", "up to space"),
    I("But if you only went up, you'd fall straight back down. To stay up there, you need to go sideways, very, very fast.", "Up isn't enough", commons=[ISSDRAGON]),
    C("About seven point eight kilometers every second. That's fast enough that you keep falling around the Earth, and never hit it.", "7.8 km/s", "sideways to stay up"),
    I("So rockets go up through the thick air first, then tip over and spend most of their fuel going sideways.", "Most fuel goes sideways", commons=[STARSHIP]),
    E("Did you think rockets just went straight up? Tell me in the comments, and follow for the next stop.", commons=[EARTH])])

ep(183, "pale-blue-dot", "Pale Blue Dot", "This Tiny Dot Is Everyone You've Ever Known", "🔵",
   "On February 14, 1990, Voyager 1 turned around about 6 billion km from home and photographed Earth: less than a single pixel in a sunbeam.",
   ["pale blue dot", "voyager 1", "carl sagan", "earth from space", "famous space photos", "space facts"], "#voyager #earth #space",
   [T("Every person you've ever known lived on a dot smaller than one pixel in this photo.", wiki="Pale Blue Dot", commons=[VOYAGER]),
    C("On Valentine's Day, 1990, Voyager 1 was about six billion kilometers from home.", "6 billion km", "from Earth"),
    I("Before its cameras were switched off for good, NASA turned it around to take one last look back.", "One last look", commons=[VOYAGER]),
    I("In that picture, Earth is a tiny speck in a beam of sunlight. Less than a single pixel.", "Less than one pixel", wiki="Pale Blue Dot"),
    I("Every war, every love story, every person in history, all on that dot.", "Everyone, ever", commons=[EARTH]),
    E("Does this photo make you feel small, or lucky? Comment below, and follow for the next stop.", commons=[EARTH])])

ep(184, "loneliest-photo", "The Loneliest Photo", "The Photo With Every Human in It… Except One", "📷",
   "In July 1969 Michael Collins photographed the Apollo 11 lunar module with Earth behind it. Armstrong and Aldrin were inside, everyone else was on Earth. Only Collins was outside the frame.",
   ["michael collins", "apollo 11", "famous space photos", "lunar module", "moon landing", "space facts"], "#apollo11 #moon #space",
   [T("This photo shows almost every human being alive in 1969. All except one.", commons=[EARTHMOON], wiki="Apollo 11"),
    I("It was taken by Michael Collins, the Apollo 11 astronaut who stayed in orbit while the others landed on the Moon.", "Michael Collins", commons=[EARTHMOON]),
    I("That small craft is the lunar module, with Neil Armstrong and Buzz Aldrin inside, heading home from the Moon.", "Armstrong and Aldrin", commons=["Apollo 11 Lunar Module Eagle in landing configuration in lunar orbit from the Command and Service Module Columbia"]),
    I("Behind it, Earth, with everyone else on it.", "Everyone else", commons=[EARTH]),
    C("The only person not in the picture is the one holding the camera.", "1", "person missing"),
    I("And when Collins flew behind the Moon, he lost all contact with Earth. He later said he didn't feel lonely. He felt something close to joy.", "Alone, behind the Moon", commons=[EARTHSET]),
    E("Would you feel lonely or amazed behind the Moon? Comment below, and follow for the next stop.", commons=[EARTHMOON])])

ep(185, "wall-around-solar-system", "The Wall", "There's an Invisible Wall Around Our Solar System", "🧱",
   "Far beyond Pluto, the Sun's wind slams into the gas between the stars, forming a boundary called the heliopause. Voyager 1 crossed it in 2012 and found a 'wall' of extremely hot, thin plasma.",
   ["heliopause", "voyager 1", "edge of the solar system", "interstellar space", "heliosphere", "space mystery"], "#voyager #space #solarsystem",
   [T("There's an invisible wall around our solar system. Only two spacecraft have ever gone through it.", wiki="Heliosphere", commons=[VOYAGER]),
    I("The Sun blows out a constant wind of particles, in every direction, at more than a million kilometers per hour.", "The solar wind", commons=[SUN]),
    I("Far beyond Pluto, that wind crashes into the thin gas between the stars, and stops. That boundary is called the heliopause.", "Where the Sun's wind stops", commons=[MW]),
    C("In 2012, Voyager 1 crossed it and entered interstellar space. Voyager 2 followed in 2018.", "2012", "first crossing"),
    C("They found the region beyond is incredibly hot, tens of thousands of degrees. But so thin, you'd feel nothing.", "30,000°C+", "but almost empty"),
    E("Would you ride Voyager through the wall? Yes or no in the comments, and follow for the next stop.", commons=[VOYAGER])])

ep(186, "far-side-of-the-moon", "The Other Side", "What's on the Side of the Moon You Never See?", "🌑",
   "We always see the same face of the Moon. The far side, first photographed in 1959, looks completely different: almost no dark seas, just craters. China landed there first, in 2019.",
   ["far side of the moon", "dark side of the moon", "chang'e 4", "chang'e 6", "luna 3", "moon facts"], "#moon #space #science",
   [T("There's a side of the Moon you will never see from Earth. And it looks like a different world.", wiki="Far side of the Moon", commons=[MOONRISE]),
    I("The Moon spins exactly once every time it circles us, so the same face always points our way.", "Always the same face", commons=[EARTHMOON]),
    C("Nobody saw the other side until 1959, when a Soviet probe sent back the first blurry photo.", "1959", "first look"),
    I("It's covered in craters, with almost none of the dark patches we see on the near side.", "Craters everywhere", wiki="Far side of the Moon"),
    C("And it's not dark. It gets just as much sunlight. In 2019, China landed the first rover there, and in 2024 brought back the first rocks.", "2019", "first landing"),
    E("Did you think it was called the dark side because it's dark? Tell me in the comments, and follow for the next stop.", commons=[MOONRISE])])

ep(187, "earths-second-moon", "Second Moon", "Did You Know Earth Sometimes Has a Second Moon?", "🌒",
   "In 2024 a small asteroid called 2024 PT5 was temporarily caught by Earth's gravity for about two months. Another rock, Kamoʻoalewa, follows Earth around the Sun and may be a piece of our Moon.",
   ["second moon", "mini moon", "2024 pt5", "kamooalewa", "quasi moon", "space mystery"], "#moon #asteroid #space",
   [T("For two months in 2024, Earth had a second moon. Did you notice?", commons=[MOONRISE], wiki="2024 PT5"),
    I("It was a tiny asteroid, about ten meters wide, called 2024 PT5.", "A 10-meter moon", commons=["Bennu mosaic OSIRIS-REx (square)"]),
    C("Earth's gravity caught it at the end of September, and it looped around us until late November. Then it escaped.", "~2 months", "as a mini-moon"),
    I("Mini-moons like this come and go. They're just too small and dark to see without big telescopes.", "They come and go", commons=[TRAILS]),
    I("And there's another rock, Kamo'oalewa, that travels around the Sun alongside Earth. It might even be a broken-off piece of our Moon.", "A piece of the Moon?", commons=[EARTHMOON]),
    E("Should a mini-moon get a name when it visits? Comment your idea below, and follow for the next stop.", commons=[MOONRISE])])

ep(188, "standing-on-a-comet", "Don't Jump", "What Would Happen If You Jumped on a Comet?", "☄️",
   "Comet 67P's gravity is so weak that a strong jump could send you into space forever. Even the Philae lander bounced about a kilometer high when it touched down in 2014.",
   ["comet 67p", "rosetta", "philae lander", "comet gravity", "what if", "space facts"], "#comet #space #whatif",
   [T("If you stood on a comet and jumped, you might never come back down.", wiki="67P/Churyumov–Gerasimenko", commons=["Comet 67P on 19 September 2014 NavCam mosaic"]),
    I("Comet 67P is about four kilometers wide. Its gravity is thousands of times weaker than Earth's.", "Almost no gravity", wiki="67P/Churyumov–Gerasimenko"),
    C("To escape it forever, you'd only need about one meter per second. A good jump.", "~1 m/s", "to leave it forever"),
    I("In 2014, the Philae lander touched down on it. Its harpoons failed, and it bounced about a kilometer up.", "Philae bounced", wiki="Philae (spacecraft)"),
    I("It drifted for two hours before landing in a shadowy crack, where it was finally found two years later.", "Lost in a crack", wiki="Rosetta (spacecraft)"),
    E("Would you risk a jump on a comet? Yes or no in the comments, and follow for the next stop.", commons=[MW])])

ep(189, "rogue-planets", "Lost in the Dark", "Are There Planets Drifting Alone in the Dark?", "🌑",
   "Rogue planets have no star. Kicked out of their solar systems, they drift through the galaxy in total darkness, and there may be more of them than stars.",
   ["rogue planets", "free floating planets", "nancy grace roman telescope", "exoplanets", "space mystery", "space facts"], "#planets #space #mystery",
   [T("Out in the galaxy, there are planets with no sun at all. Drifting alone, in total darkness.", commons=[ROGUE], wiki="Rogue planet"),
    I("They're called rogue planets. Many were probably kicked out of their solar systems when they were young.", "Kicked out", commons=[ROGUE]),
    I("No sunrise, ever. Their surfaces would be frozen to hundreds of degrees below zero.", "Eternal night", commons=[MW]),
    C("They're very hard to spot. But scientists think there could be more rogue planets in our galaxy than stars.", "Billions?", "drifting alone"),
    I("Some might even hide warm oceans under thick ice, heated from inside.", "Oceans under ice?", commons=[ROGUE]),
    E("Would you visit a planet with no sun? Yes or no in the comments, and follow for the next stop.", commons=[MW])])

ep(190, "white-sun", "The Sun's Real Color", "What Color Is the Sun Really?", "☀️",
   "The Sun looks yellow or orange from the ground, but its light is a mix of every color that adds up to white. Astronauts see a white Sun.",
   ["sun color", "is the sun white", "why is the sun yellow", "sunlight", "astronaut view", "space facts"], "#sun #space #science",
   [T("The Sun isn't yellow. Astronauts see its real color.", commons=[SUN], wiki="Sun"),
    I("From the ground, the Sun looks yellow, and orange or red at sunset.", "Yellow from Earth", commons=[SUNSET]),
    I("But sunlight is a mix of every color of the rainbow, and together they make white.", "Every color = white", commons=[SUN]),
    I("Our air scatters some of the blue light out of the beam, making the Sun look warmer, and the sky look blue.", "The air changes it", commons=[ISSMORN]),
    C("From space, with no air in the way, the Sun is a dazzling white.", "White", "the Sun's real color"),
    E("Did you know the Sun is white? Yes or no in the comments, and follow for the next stop.", commons=[SUN])])

ep(191, "moon-comes-closer", "Too Close", "What If the Moon Came Much Closer to Earth?", "🌕",
   "If the Moon drifted to within about 18,000 km of Earth, our gravity would pull harder on its near side than its far side and tear it apart into rings.",
   ["moon closer", "roche limit", "what if", "tides", "planetary rings", "space what if"], "#moon #whatif #space",
   [T("What if the Moon came much closer to Earth? It wouldn't crash. It would be ripped apart.", commons=[MOONRISE], wiki="Roche limit"),
    I("The closer the Moon came, the bigger it would look, and the higher the tides would rise.", "Giant tides", commons=[EARTHMOON]),
    I("Earth pulls harder on the Moon's near side than its far side. Up close, that difference becomes a tug of war.", "A tug of war", commons=[EARTHSET]),
    C("Around eighteen thousand kilometers away, the Moon would start to break apart. This distance is called the Roche limit.", "~18,000 km", "the Roche limit"),
    I("Its pieces would spread out into a giant ring around Earth, like Saturn's.", "Rings around Earth", commons=["Saturn during Equinox"]),
    E("Would you want rings around Earth? Yes or no in the comments, and follow for the next stop.", commons=[MOONRISE])])

ep(192, "why-stars-twinkle", "Twinkle", "Why Do Stars Twinkle but Planets Don't?", "⭐",
   "Stars are so far away they are single points of light, and moving air bends that light back and forth. Planets are tiny discs, so the wobbles average out.",
   ["why do stars twinkle", "stars vs planets", "night sky", "stargazing", "atmosphere", "space facts"], "#stars #nightsky #space",
   [T("Here's an easy way to tell a star from a planet: stars twinkle, planets don't. But why?", commons=[MW], wiki="Twinkling"),
    I("Stars are so far away that each one is just a single point of light.", "A single point", commons=[TRAILS]),
    I("Before that light reaches you, it passes through layers of moving air that bend it back and forth. So the star seems to flicker.", "Moving air bends it", commons=[ISSMORN]),
    I("Planets are much closer. Their light comes from a tiny disc, not a point, so the wobbles average out.", "Planets are tiny discs", commons=["The Solar System Montage - GPN-2000-000454"]),
    C("From space, above the air, stars don't twinkle at all.", "0", "twinkling in space"),
    E("Tonight, try it. Find something that doesn't twinkle. Tell me what you found, and follow for the next stop.", commons=[MW])])

ep(193, "methuselah-star", "The Methuselah Star", "Is There a Star Older Than the Universe?", "👴",
   "In 2013 astronomers measured the star HD 140283 at about 14.5 billion years old, older than the universe. Newer measurements and the uncertainties bring it down to around 12–13 billion years.",
   ["methuselah star", "hd 140283", "oldest star", "age of the universe", "space mystery", "space facts"], "#stars #universe #mystery",
   [T("Astronomers once measured a star that seemed older than the universe itself.", commons=[ORION], wiki="HD 140283"),
    I("It's called HD 140283, nicknamed the Methuselah star, about a hundred and ninety light-years away.", "The Methuselah star", wiki="HD 140283"),
    C("In 2013, scientists measured its age: about fourteen and a half billion years.", "14.5 billion", "years old?"),
    C("But the universe is only thirteen point eight billion years old. A star can't be older than the universe.", "13.8 billion", "age of the universe"),
    I("The answer: the measurement had a big margin of error. Newer studies put it at around twelve to thirteen billion years. Still one of the oldest stars we know.", "Mystery solved... mostly", commons=[MW]),
    E("Did that number scare you for a second? Tell me in the comments, and follow for the next stop.", commons=[HUDF])])

ep(194, "one-side-of-the-moon", "Locked", "Why Do We Only See One Side of the Moon?", "🌖",
   "The Moon spins exactly once for every trip around Earth, because Earth's gravity slowed its spin long ago. It's called tidal locking.",
   ["tidal locking", "one side of the moon", "moon rotation", "far side of the moon", "moon facts", "space facts"], "#moon #space #science",
   [T("The Moon spins. So why do we always see the same face?", commons=[MOONRISE], wiki="Tidal locking"),
    C("Because it spins exactly once every time it goes around Earth, about every twenty-seven days.", "27.3 days", "one spin = one orbit"),
    I("Long ago, the Moon spun faster. But Earth's gravity tugged on it, stretching it slightly, and acted like a brake.", "Earth hit the brakes", commons=[EARTHMOON]),
    I("Eventually, its spin matched its orbit, and one face locked toward us. This is called tidal locking.", "Tidal locking", commons=[EARTHSET]),
    C("A slight wobble lets us see a little more than half: about fifty-nine percent of its surface.", "59%", "of the Moon we can see"),
    E("Did you know the Moon spins? Yes or no in the comments, and follow for the next stop.", commons=[MOONRISE])])

ep(195, "eyes-in-space", "Space Eyes", "What Does Space Do to Your Eyes?", "👁️",
   "On long missions, fluid shifts toward the head and can slightly flatten the back of astronauts' eyeballs, changing their vision. NASA calls it SANS and is still studying it.",
   ["astronaut eyes", "sans", "vision in space", "effects of spaceflight", "iss", "astronaut life"], "#astronaut #space #science",
   [T("Spend months in space, and your eyeballs can change shape.", commons=[CUPOLA], wiki="Spaceflight-associated neuro-ocular syndrome"),
    I("On Earth, gravity pulls your body's fluids down toward your feet.", "Fluids pulled down", commons=[EARTH]),
    I("In space, they float up toward your head. Astronauts get puffy faces and skinny legs. They call it 'puffy face, bird legs'.", "Puffy face, bird legs", commons=[ISSMORN]),
    C("That extra pressure can slightly flatten the back of the eyeball, and change how well astronauts see.", "Flattened", "the back of the eye"),
    I("Many long-mission astronauts bring special glasses for this. NASA is still studying how to prevent it before trips to Mars.", "A problem for Mars", commons=["MarsSunset"]),
    E("Would you risk your eyesight to go to Mars? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(196, "washing-hair-in-space", "Hair Day", "How Do Astronauts Wash Their Hair in Space?", "🧴",
   "There's no shower on the space station. Astronauts squeeze a ball of water onto their head, add no-rinse shampoo, and towel it off. The water is later recycled.",
   ["washing hair in space", "astronaut hygiene", "iss", "astronaut life", "water recycling", "space facts"], "#astronaut #iss #space",
   [T("There's no shower in space. So how do you wash your hair?", commons=[CUPOLA], wiki="International Space Station"),
    I("Water doesn't fall in orbit. It forms wobbly balls that cling to whatever they touch.", "Water won't fall", commons=[ISSMORN]),
    I("So astronauts squeeze a bubble of warm water onto their head, and work it in with a comb.", "A bubble on your head", commons=[CUPOLA]),
    I("Then they add a shampoo that doesn't need rinsing, and dry off with a towel.", "No-rinse shampoo", commons=[ISSDRAGON]),
    C("The water that evaporates from their hair is collected from the air and recycled, along with sweat, and even urine, into drinking water.", "Recycled", "into drinking water"),
    E("Could you live without a shower for six months? Yes or no in the comments, and follow for the next stop.", commons=[EARTH])])

ep(197, "how-dark-is-space", "Darkest Dark", "If You Turned Off the Sun, How Dark Would Space Be?", "🌑",
   "Between galaxies, far from any star, space is darker than anything on Earth. Yet it still glows faintly with the leftover heat of the Big Bang, at about −270 °C.",
   ["darkest place in the universe", "how dark is space", "cosmic microwave background", "intergalactic space", "mind blowing space", "space facts"], "#space #universe #mindblown",
   [T("Where is the darkest place in the universe? And would you see anything there at all?", commons=[HUDF], wiki="Outer space"),
    I("Near Earth, space is lit by the Sun. Even at night, stars fill the sky.", "Not truly dark", commons=[MW]),
    I("But between galaxies, millions of light-years from any star, you'd see only a few faint smudges of light.", "Between the galaxies", commons=[HUDF]),
    C("Even there, space isn't perfectly cold or dark. It still glows with the leftover heat of the Big Bang.", "-270°C", "the glow of the Big Bang"),
    C("That glow is invisible to your eyes. To you, it would be the deepest black there is.", "Black", "deeper than any night"),
    E("Would you float in the darkest place in the universe for one minute? Yes or no in the comments, and follow for the next stop.", commons=[HUDF])])

if __name__ == "__main__":
    for r in g.build():
        print(r)
