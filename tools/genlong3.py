"""Three 'easy to ask, hard to digest' long videos (Dec 2026). Run from the repo root: python3 tools/genlong3.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genlong import img, card, question, title, end, SUB_LINE, COMMON_TAGS, MW, MW2, STARGAZE, ISSMORN, EARTH, SUN, CITY, THUNDER, AURORA

HUDF = "Hubble ultra deep field high rez edit1.jpg"
CMB = "Cosmic Microwave Background (CMB).jpeg"
WMAP = "WMAP 2008.png"
JADES = "Jades Deep Field Annotated.png"
LANI = "Laniakea Supercluster (Cropped).png"
BICEP = "BICEP Telescope Camera Superconducting Circuit Chip (13586387733).jpg"
LIGO = "LIGO Hanford aerial 05.jpg"
EINSTEIN = "Albert Einstein Head cleaned.jpg"
LENS = "Gravitational lensing in the galaxy cluster Abell 370 (captured by the Hubble Space Telescope).jpg"
PILLARS = "Pillars of creation 2014 HST WFC3-UVIS full-res denoised.jpg"
ANDRO = "Andromeda Galaxy (with h-alpha).jpg"
CORE = "Outer core convection rolls.jpg"
LAVA = "Basaltic lava (late March 2021 eruption in Geldingadalur Valley, Rekjanes Peninsula, Iceland) 2.jpg"
MAUNAKEA = "Mauna Kea from the ocean.jpg"
EARTH2 = "ISS043-E-143486 - View of Earth.jpg"
EARTHSET = "Earthset (art002e009288).jpg"
APOLLO17 = "The Earth seen from Apollo 17.jpg"
TAIGA = "Ergaki, Siberian pine forest, Spruce forest, Taiga wilderness, Sayan Mountains, Siberia, Russia.jpg"
OCEANTIDE = "Indian Ocean Tide.jpg"
IRONMET = "Iron meteorite (Museum für Natur und Umwelt Lübeck).jpg"
EXOMAG = "Artist’s impression of an exoplanet with a magnetic field (eso2606a).jpg"
BUBBLE = "Leptonic event in Gargamelle bubble chamber.jpg"
STEPHAN = "Stephan's Quintet Hubble 2009.full.jpg"
COMA = "Coma Cluster (noirlab2420a).jpg"
CARINA = "ESO - The Carina Nebula (by).jpg"
DESERT = "Desert Sky (Unsplash).jpg"

OUTRO = ("If this one bent your brain a little, give it a like, and share it with someone who asks big questions. "
         "Subscribe for more in this series. And tell us in the comments which question we should try to answer next. See you there.")

VIDEOS = []

# ============================================================== BEFORE THE BIG BANG
VIDEOS.append(dict(
    slug="never-see-before-big-bang", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Find Out What Came Before the Big Bang",
    screen_title="Why You'd Never Find Out What Came Before the Big Bang",
    subtitle="Rewinding the universe to the very first moment",
    yt_title="What Was There Before the Big Bang? (Why You'd Never Find Out)",
    intro=("It's the simplest question a child can ask, and the hardest one in science: what was there before the Big Bang? "
           "We rewind the whole universe, past the first stars, through the fog of the early universe, into the first three minutes "
           "and the first split second, until we hit the wall where physics stops. Stay to the end for the three ideas scientists have "
           "about what lies on the other side."),
    questions=["Did you know you can still see a glow left over from the Big Bang?",
               "Which idea do you believe: no before, a bounce, or a bubble?",
               "Which impossible question should we try next?"],
    hashtags="#bigbang #universe #space #cosmology #science",
    tags=["before the big bang", "what was before the big bang", "big bang explained", "beginning of the universe",
          "cosmic microwave background", "cosmic inflation", "stephen hawking", "origin of the universe", "cosmology",
          "why you'd never"] + COMMON_TAGS,
    thumbnail={"files": [CMB], "query": "Cosmic Microwave Background", "white": "BEFORE", "accent": "TIME?",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("What was there before the Big Bang? A child can ask it in five words. The greatest scientists who ever lived couldn't "
              "answer it. And the real answer might be that the question itself is broken.", [CMB], "Cosmic Microwave Background",
              "The simplest question"),
        img(SUB_LINE + "Today, we rewind the entire universe, all the way back to the first moment. So, let's go.", [ISSMORN],
            subscribe=True),
        img("Here's how we know there was a beginning at all. Almost every galaxy is moving away from us. The farther away it is, "
            "the faster it's going.", [COMA], headline="Everything is moving apart"),
        img("So if you run the film backwards, everything comes together. Galaxies crowd closer. Space shrinks. Everything gets "
            "hotter and denser, until it all starts from one incredibly hot, dense state.", [HUDF], headline="Run the film backwards"),
        card("That moment was about thirteen point eight billion years ago. We call it the Big Bang.", "13.8 billion", "years ago"),
        img("The first person to say it out loud was a Belgian priest and physicist, Georges Lemaitre, in the nineteen twenties. He "
            "called it the primeval atom: the whole universe starting from a single, unimaginably dense seed.", [STARGAZE],
            wiki=["Georges Lemaître"], headline="The primeval atom"),
        img("Many scientists laughed at first. One of them, Fred Hoyle, mockingly called it a 'big bang' on the radio. The insult "
            "became the name.", [MW2], headline="A name meant as a joke"),
        img("But the name is misleading. It wasn't an explosion in space, flinging things outward from one spot. It was space itself "
            "beginning to stretch, everywhere at once. And stay to the end, because we'll look at three ideas for what might have "
            "come before.", [LANI], headline="Not an explosion"),

        img("So let's rewind. Start with today: a trillion galaxies or more, each with billions of stars. Planets, oceans, people.",
            [STEPHAN], chapter="Rewinding the universe", headline="Today"),
        img("Go back nine billion years. The Sun and Earth haven't formed yet. The galaxies are closer together, and they're forming "
            "stars like crazy.", [PILLARS], headline="Before the Sun"),
        img("Go back thirteen and a half billion years. The James Webb Space Telescope is seeing galaxies from this time right now. "
            "Tiny, bright, newborn galaxies, just a few hundred million years after the beginning.", [JADES], headline="The first galaxies"),
        img("Go back a little further, and the stars switch off. The universe is dark, filled with cold gas, waiting for the first "
            "star to ignite. Astronomers call this the cosmic dark ages.", [MW2], headline="The dark ages"),

        card("Now go back to about three hundred and eighty thousand years after the beginning. And here, we hit a wall.",
             "380,000", "years after the Big Bang", chapter="The wall of fog"),
        img("Before this moment, the universe was so hot that atoms couldn't hold together. It was a glowing fog of particles, and "
            "light couldn't travel through it. It just bounced around, like headlights in thick fog.", [CARINA], headline="A glowing fog"),
        img("When the universe cooled enough, atoms formed, the fog cleared, and light flew free for the first time. That light is "
            "still travelling. We can see it today, in every direction you look.", [CMB], headline="The fog clears"),
        img("This is it. The oldest picture in existence: a map of that first light, called the cosmic microwave background. "
            "Satellites like WMAP and Planck mapped it across the whole sky.", [WMAP], headline="The oldest picture"),
        card("It was discovered by accident in nineteen sixty-five, by two engineers who couldn't get rid of a hiss in their antenna.",
             "1965", "the hiss of the Big Bang"),
        question("Here's my first question for you. Did you know you can still see this glow? About one percent of the static on old "
                 "analog TVs came from it. Tell us in the comments if you ever saw TV static.",
                 "Did you know you can still see the Big Bang's glow?"),

        img("We can't see past that wall with light. But physics lets us keep rewinding on paper.", [CMB],
            chapter="The first three minutes", headline="Past the wall"),
        card("Rewind to the first three minutes. The whole universe is a nuclear furnace, hotter than the center of the Sun. In those "
             "minutes, the first atomic nuclei form: hydrogen and helium.", "3 minutes", "to make the first elements"),
        card("The theory predicts that about a quarter of all ordinary matter should be helium. Measure the oldest stars and gas, and "
             "that's almost exactly what you find.", "~25%", "helium, as predicted"),
        img("Those predictions match what we measure in the oldest gas clouds almost perfectly. That's one of the reasons scientists "
            "are so confident about the Big Bang.", [CARINA], headline="The numbers match"),
        card("Rewind to the first millionth of a second. Too hot for protons to exist. The universe is a soup of quarks and gluons, "
             "something particle colliders on Earth can recreate for a tiny instant.", "1 millionth", "of a second"),
        img("Rewind further, to a tiny fraction of a second. Many scientists think the universe went through a sudden growth spurt, "
            "called inflation, doubling in size again and again, far faster than light.", [LANI], headline="Inflation"),
        card("In less than a trillionth of a trillionth of a trillionth of a second, a region smaller than an atom may have grown "
             "bigger than a grapefruit.", "Atom → grapefruit", "in a split second"),

        card("And then we reach the end of the road: a moment called the Planck time. About ten to the minus forty-three seconds.",
             "10^-43 s", "where physics breaks", chapter="Where physics breaks"),
        img("Here, gravity and quantum physics, our two best theories, give completely different answers. Einstein's equations predict "
            "infinite density. Infinite numbers usually mean the theory has broken.", [EINSTEIN], headline="Our theories break"),
        img("To go further, we'd need a theory of quantum gravity. Scientists have been searching for one for almost a hundred years. "
            "Nobody has found it yet.", [LENS], headline="The missing theory"),
        question("Second question. If you could ask the universe one question about its beginning, what would it be? Tell us in the comments.",
                 "What would you ask the universe?"),

        img("So, what came before? Here are the three big ideas. Idea one: nothing came before. Not because there was emptiness, but "
            "because time itself began at the Big Bang.", [CMB], chapter="Idea one: no before", headline="Time begins"),
        img("Stephen Hawking compared it to asking what is north of the North Pole. You can walk north for a long time, but at the "
            "pole, 'north' stops meaning anything.", [EARTH], headline="North of the North Pole"),
        img("If he's right, the question 'what happened before?' is like asking what's north of the North Pole. It sounds sensible, "
            "but it has no answer.", [MW], headline="A broken question"),

        img("Idea two: a bounce. Maybe an older universe collapsed, squeezing tighter and tighter, and then rebounded, becoming ours. "
            "Our Big Bang would be a Big Bounce.", [ANDRO], chapter="Idea two: a bounce", headline="The Big Bounce"),
        img("The physicist Roger Penrose has an even wilder version: an endless chain of universes, each one's distant future becoming "
            "the next one's Big Bang.", [HUDF], headline="A chain of universes"),

        img("Idea three: bubbles. In some versions of inflation, it never fully stops. Inflation keeps going forever, and every now and "
            "then, a bubble forms where it stops, and that bubble becomes a universe.", [LANI],
            chapter="Idea three: bubbles", headline="Bubble universes"),
        img("Our whole universe would be one bubble, among countless others, each maybe with different laws of physics. We could never "
            "visit them, or even see them.", [STARGAZE], headline="One bubble of many"),

        img("Could we ever find out which idea is right? Maybe. Inflation should have shaken space itself, leaving faint gravitational "
            "waves stamped into that oldest light.", [BICEP], chapter="Could we ever know?", headline="Looking for ripples"),
        card("In twenty fourteen, a team announced they'd found them. The world celebrated. Months later, it turned out to be dust in "
             "our own galaxy.", "2014", "a discovery that wasn't"),
        img("The search goes on, with new telescopes at the South Pole and in space. And detectors like LIGO, which already hear "
            "black holes colliding, may one day listen deeper.", [LIGO], headline="Still listening"),

        img("So why would you never find out what came before the Big Bang? Because every message from that time had to pass through "
            "the fog, the furnace, and the moment where physics breaks. Maybe nothing survived the trip.", [CMB],
            chapter="The verdict", headline="The verdict"),
        img("Or maybe the question has no answer, because there was no 'before'. That might be the hardest idea in science to digest. "
            "But it might be true.", [HUDF], headline="Maybe no 'before'"),
        question("My last question. Which idea do you believe: no before, a bounce, or a bubble? And which impossible question should we "
                 "try next? Tell us in the comments.", "No before, a bounce, or a bubble?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== FALL THROUGH THE EARTH
VIDEOS.append(dict(
    slug="never-fall-through-earth", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Survive Falling Through the Earth",
    screen_title="Why You'd Never Survive Falling Through the Earth",
    subtitle="A 12,700 km drop through the center of our planet",
    yt_title="What If You Fell Through the Earth? (Why You'd Never Survive)",
    intro=("What would happen if you dug a hole straight through the Earth and jumped in? We drop through the crust, the mantle, "
           "an ocean of liquid iron and a core as hot as the surface of the Sun, and work out how long the fall would take, and where "
           "you'd come out. Stay to the end for the surprising place you'd most likely pop out."),
    questions=["How deep do you think humans have ever dug?",
               "Where would you come out on the other side of the world?",
               "Which impossible question should we try next?"],
    hashtags="#earth #whatif #science #space #physics",
    tags=["fall through the earth", "hole through the earth", "earth's core", "what if you fell through the earth",
          "kola superdeep borehole", "inner core", "gravity tunnel", "earth layers", "why you'd never survive",
          "geology"] + COMMON_TAGS,
    thumbnail={"files": [CORE], "query": "Earth's core", "white": "38 MINUTES", "accent": "FALLING..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Imagine a hole that goes straight down, through the center of the Earth, and comes out on the other side. You take one "
              "step forward, and you fall. How long would you fall? And would anything be left of you at the bottom?",
              [CORE], "Earth's core", "One step forward"),
        img(SUB_LINE + "Today, we fall twelve thousand seven hundred kilometers, straight through our own planet. So, let's go.",
            [ISSMORN], subscribe=True),
        card("Earth is about twelve thousand seven hundred kilometers across. To the center, it's six thousand three hundred and "
             "seventy-one kilometers down.", "6,371 km", "to the center of the Earth"),
        img("We've sent spacecraft past Pluto. We've photographed black holes. But we have never been to the inside of our own planet. "
            "Not even close. And stay to the end, because I'll tell you where you'd most likely come out.", [APOLLO17],
            headline="Never been inside"),

        img("The deepest hole humans have ever dug is in the far north of Russia. It's called the Kola Superdeep Borehole.", [TAIGA],
            wiki=["Kola Superdeep Borehole"], chapter="How deep have we dug?", headline="The deepest hole"),
        card("Soviet scientists drilled for about twenty years. They reached just over twelve kilometers, and had to stop.",
             "12.26 km", "the deepest hole ever dug"),
        card("At the bottom, the rock was about one hundred and eighty degrees Celsius, hot enough to make it act more like plastic "
             "than stone.", "180°C", "at the bottom of the hole"),
        card("Twelve kilometers is about zero point two percent of the way to the center. We've barely scratched the skin.",
             "0.2%", "of the way to the center"),
        question("First question for you. Before this video, how deep did you think humans had ever dug? Tell us in the comments.",
                 "How deep did you think we'd dug?"),

        img("So how do we know what's down there at all? Earthquakes. Every big quake sends waves through the whole planet, and "
            "seismometers around the world record how they bend, slow down and bounce.", [EARTH2], wiki=["Seismic wave"],
            chapter="Seeing inside with earthquakes", headline="Listening to earthquakes"),
        img("Some waves can't travel through liquid. They disappear behind the core, leaving a shadow on the other side of the "
            "world. That's how we learned the outer core is liquid.", [CORE], headline="The shadow zone"),
        card("In nineteen thirty-six, the Danish scientist Inge Lehmann spotted faint echoes inside that shadow and realized: there's "
             "a solid ball hidden inside the liquid core.", "1936", "the inner core is discovered"),
        img("So let's pretend. Our magic hole is ready, the walls won't melt, and there's no air to slow you down. You step in.",
            [EARTH2], chapter="The fall begins", headline="Step in"),
        img("First, the crust. The thin, rocky shell we live on. Under the oceans it's only about five to ten kilometers thick. Under "
            "big mountain ranges, up to around seventy.", [MAUNAKEA], headline="The crust"),
        card("After one minute of falling, you'd be moving faster than a jet airliner.", "1 minute", "faster than an airliner"),
        img("Next, the mantle. Nearly three thousand kilometers of hot rock. It's solid, but over millions of years it slowly flows, "
            "like very thick toffee, moving the continents above it.", [LAVA], headline="The mantle"),
        card("The deeper you go, the hotter it gets. Near the bottom of the mantle, the rock is several thousand degrees.",
             "~4,000°C", "near the bottom of the mantle"),

        img("About two thousand nine hundred kilometers down, everything changes. You reach the outer core: a churning ocean of "
            "liquid iron and nickel, bigger than the planet Mars.", [CORE], chapter="An ocean of iron", headline="The outer core"),
        img("That swirling metal ocean works like a giant electric generator. It creates Earth's magnetic field, the invisible shield "
            "that protects us from the solar wind, and makes compasses work.", [EXOMAG], headline="Earth's shield"),
        img("Without it, the solar wind could have slowly stripped away our air, like it may have done on Mars. You're falling through "
            "the reason life survives on the surface.", [AURORA], headline="Why we're alive"),

        card("Finally, the inner core. A solid ball of iron almost as big as the Moon, at roughly five thousand degrees Celsius. About "
             "as hot as the surface of the Sun.", "~5,200°C", "the inner core", chapter="The heart of the Earth"),
        card("It's that hot, but it's solid, because the pressure is crushing: more than three million times the air pressure at "
             "the surface.", "3.6 million ×", "surface air pressure"),
        card("You'd reach the center after about nineteen minutes, moving at roughly eight to ten kilometers per second.",
             "~19 min", "to the center"),
        img("And at the very center, something strange happens. You'd be weightless. The whole planet pulls on you equally in every "
            "direction, so all the pulls cancel out.", [CORE], headline="Weightless at the center"),

        img("Now you keep going, but Earth's gravity is pulling you back. You start to slow down, like a ball thrown upward.",
            [EARTHSET], chapter="Coming out the other side", headline="Slowing down"),
        card("Nineteen minutes later, you reach the other side. Your speed drops to zero, right at the surface, and you float for a "
             "moment at the edge of the hole.", "~38 min", "for the whole trip"),
        img("If nobody grabs you, you'd fall back in. And you'd go back and forth, through the Earth, forever, every seventy-six "
            "minutes or so.", [APOLLO17], headline="Back and forth forever"),
        img("Here's a weird bonus. Any straight tunnel between two cities, not just through the center, would take about the same "
            "time: around forty minutes. Physicists call it a gravity train.", [CITY], wiki=["Gravity train"],
            headline="The gravity train"),
        question("Second question. If you came out on the other side of the world, where would you want to be? Tell us in the comments.",
                 "Where would you come out?"),

        img("But we cheated. Let's put the real problems back in, one at a time. First, the air. With air in the hole, you'd hit "
            "a top speed of about two hundred kilometers an hour, like a skydiver, and the fall would take days, not minutes.", [THUNDER],
            chapter="What would really get you", headline="Problem one: air"),
        card("Second, the heat. Rock gets hotter by roughly twenty-five to thirty degrees for every kilometer you go down, at least "
             "near the surface. A few kilometers in, you'd already be cooking.", "+25–30°C", "every kilometer down"),
        img("Third, Earth is spinning. The top of the hole moves faster than the bottom, so you'd drift sideways and slam into the "
            "wall. The only fix: drill from the North Pole to the South Pole.", [APOLLO17], headline="Problem three: the spin"),
        img("And here's a strange one: gravity doesn't get weaker right away as you fall. Because the core is so dense, gravity "
            "actually gets a little stronger for the first part of the trip.", [CORE], headline="Gravity gets stronger"),
        img("So, where would you actually come out? Here's the surprise. Most land on Earth sits opposite ocean.", [APOLLO17],
            chapter="Where you'd come out", headline="The surprise"),
        card("Only a small fraction of land has land directly on the other side of the planet. For most people, the opposite point is "
             "somewhere in the ocean.", "Splash", "most likely: the ocean"),
        img("Spain and New Zealand are one of the rare pairs that line up. So are parts of China and Argentina. But for most of us, "
            "the fall ends in the middle of the sea.", [EARTH], headline="Rare matching pairs"),

        img("So why would you never survive falling through the Earth? The heat would cook you in the first few kilometers. The "
            "pressure would crush you long before the core. And molten iron isn't something you fall through.", [LAVA],
            chapter="The verdict", headline="The verdict"),
        img("But the strangest part isn't the fall. It's that we live on top of an ocean of liquid metal and a ball of iron as hot as "
            "the Sun, and we've only ever scratched twelve kilometers into it.", [CORE], headline="We've barely scratched it"),
        question("My last question. Which impossible question should we try to answer next? Tell us in the comments.",
                 "Which question should we try next?"),
        end(OUTRO, [APOLLO17], "Earth from space"),
    ]))

# ============================================================== ANOTHER YOU
VIDEOS.append(dict(
    slug="never-meet-another-you", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Meet Another You (Even If There Is One)",
    screen_title="Why You'd Never Meet Another You",
    subtitle="Infinite space, bubble universes and many worlds",
    yt_title="Is There Another You in the Universe? (Why You'd Never Meet Them)",
    intro=("Somewhere out there, could there be another you, watching this exact video? We start with how big the universe really is, "
           "then follow four serious scientific ideas that say there might be copies of you: infinite space, bubble universes, many worlds "
           "and simulations. Stay to the end to find out why, even if they exist, you could never meet them."),
    questions=["Do you think the universe is infinite?",
               "If you met another you, what would you ask first?",
               "Which impossible question should we try next?"],
    hashtags="#multiverse #universe #space #science #mindblown",
    tags=["another you", "parallel universe", "multiverse", "is the universe infinite", "many worlds",
          "max tegmark", "bubble universes", "simulation theory", "doppelganger universe", "why you'd never"] + COMMON_TAGS,
    thumbnail={"files": [HUDF], "query": "Hubble Ultra Deep Field", "white": "ANOTHER", "accent": "YOU..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Somewhere in the universe, there could be a planet exactly like Earth, with a person exactly like you, wearing what "
              "you're wearing, watching this same video, about to hear this same sentence. That's not science fiction. It's a serious "
              "idea in physics.", [HUDF], "Hubble Ultra Deep Field", "Another you"),
        img(SUB_LINE + "Today, we go looking for another you. So, let's go.", [ISSMORN], subscribe=True),
        img("To understand how this could be true, we first need to understand how big the universe really is. And stay to the end, "
            "because even if another you exists, there's a reason you could never meet.", [LANI], headline="How big is it?"),

        img("Start with this. Every dot of light in this picture is a galaxy, not a star. And this patch of sky is smaller than a grain "
            "of sand held at arm's length.", [HUDF], chapter="How big is the universe?", headline="Every dot is a galaxy"),
        card("Scientists estimate the visible universe holds hundreds of billions to trillions of galaxies.", "Trillions?",
             "of galaxies we can see"),
        card("The part we can see is about ninety-three billion light-years across. But that's only the part whose light has had time "
             "to reach us.", "93 billion", "light-years across"),
        img("Beyond that horizon, the universe almost certainly continues. How far? Nobody knows. It might be huge but finite. Or it "
            "might never end.", [CMB], headline="Beyond the horizon"),
        card("Measurements of the oldest light show that space is almost perfectly flat. That's what you'd expect if the universe is "
             "infinite, or unimaginably huge.", "Flat", "to within a fraction of a percent"),
        question("Here's my first question. Do you think the universe is infinite? Yes or no in the comments.",
                 "Is the universe infinite?"),

        img("Let's start closer to home. Our galaxy alone may hold billions of planets about the size of Earth, at the right distance "
            "from their stars for liquid water.", [MW], chapter="Billions of Earths", headline="Billions of Earth-sized planets"),
        img("And there are hundreds of billions of galaxies like ours. So, Earth-like worlds are probably common. But a world with "
            "the same continents, the same history, and the same you? That needs something much bigger.", [STEPHAN],
            headline="Common, but not copies"),
        img("Even here on Earth, people sometimes find strangers who look exactly like them. Scientists studying look-alikes found "
            "that many share pieces of their DNA, by pure chance.", [CITY], headline="Look-alikes on Earth"),
        img("Now, idea one: infinite space. Here's the logic, and it's surprisingly simple.", [STARGAZE],
            chapter="Idea one: infinite space", headline="Infinite space"),
        img("You are made of atoms, arranged in a very particular way. There's an enormous number of ways atoms can be arranged in a "
            "region the size of a person. Enormous, but not infinite.", [PILLARS], headline="A finite number of patterns"),
        img("If space goes on forever, and matter is spread out roughly evenly, then every possible arrangement must happen somewhere. "
            "Not once. Infinitely many times.", [STEPHAN], headline="Everything happens"),
        img("Including the arrangement that is you. And versions of you that are slightly different: one that chose a different job, "
            "one with a different name.", [ANDRO], headline="Copies of you"),
        card("Physicist Max Tegmark estimated the nearest identical copy of you would be about ten to the power of ten to the power "
             "of twenty-eight meters away.", "10^(10^28) m", "to the nearest 'you'"),
        card("That number has about as many digits as there are atoms in your whole body. You could never write it out.",
             "Unwritable", "as many digits as atoms in you"),

        card("And if you want a copy of our entire visible universe, every galaxy exactly the same, Tegmark estimated it would be "
             "about ten to the power of ten to the power of one hundred and eighteen meters away.", "10^(10^118) m",
             "to a copy of everything"),
        img("Here's the part that's hard to digest: these copies wouldn't be in another dimension. They'd be in our own space. Just "
            "unimaginably far away, in a straight line.", [HUDF], headline="In our own space"),
        img("Idea two: bubble universes. Remember inflation, the split second when the early universe grew faster than light? Some "
            "versions of it never stop.", [LANI], chapter="Idea two: bubble universes", headline="Eternal inflation"),
        img("Inflation keeps going forever, and here and there, it stops, forming a bubble. Our whole universe would be one of those "
            "bubbles.", [CARINA], headline="We live in a bubble"),
        img("Other bubbles might have different laws of physics. Stronger gravity. Different particles. Some might have no stars at all. "
            "And some might have another you.", [COMA], headline="Different laws of physics"),

        img("Idea three comes from the physics of the very small. Quantum mechanics says particles can be in several states at once, "
            "until they're measured.", [BUBBLE], chapter="Idea three: many worlds", headline="Quantum weirdness"),
        card("In nineteen fifty-seven, a young physicist named Hugh Everett suggested that every possible outcome really happens, each "
             "in its own branch of reality.", "1957", "the many-worlds idea"),
        img("If he was right, the universe is constantly splitting. Every time you make a choice, there's a version of you that chose "
            "the other way. It's controversial, but many physicists take it seriously.", [HUDF], headline="Every choice splits"),
        question("Second question. If you met another you, what would you ask them first? Tell us in the comments.",
                 "What would you ask the other you?"),

        img("Idea four is the strangest. If a future civilization could simulate entire worlds, it might run many copies, with many "
            "versions of you inside.", [CITY], chapter="Idea four: simulations", headline="Simulated copies"),
        card("The philosopher Nick Bostrom argued this in two thousand three. Nobody has found a way to test it.", "2003",
             "the simulation argument"),

        img("Before we look for a way to meet them, there's a deeper question. Would another you really be you?", [ANDRO],
            chapter="Would it really be you?", headline="Would it be you?"),
        img("It would have your memories, your laugh, your favourite food. But it wouldn't be sitting where you're sitting. It "
            "would live its own life from this moment on.", [PILLARS], headline="Same memories, different life"),
        img("Philosophers have argued about this for centuries. If two people are identical in every way, are they one person or "
            "two? Science can't settle it. It might be a question only you can answer.", [STARGAZE], headline="One person, or two?"),
        img("So could you ever meet another you? Here's the problem. In idea one, the copy is so far away that its light will never "
            "reach us. The expansion of the universe carries it away faster than light could ever cross the gap.", [LANI],
            chapter="Why you'd never meet them", headline="Too far away"),
        img("In idea two, other bubbles are cut off from ours forever. The space between bubbles keeps inflating.", [CARINA],
            headline="Cut off forever"),
        img("In idea three, the branches never interact again. The other you is real, but completely unreachable.", [BUBBLE],
            headline="Unreachable branches"),
        img("And in idea four, you'd be inside the same computer, but with no way to look outside it.", [CITY], headline="No way out"),

        img("So why would you never meet another you? Because every version of the idea that gives you a copy also puts an uncrossable "
            "wall between you. Distance, inflation, or reality itself.", [STARGAZE], chapter="The verdict", headline="The verdict"),
        img("Which means that in the only universe you'll ever see, there's exactly one you. Rare, unrepeatable, and very, very lucky to "
            "exist at all.", [APOLLO17], headline="Only one you"),
        question("My last question. Which impossible question should we try to answer next? Tell us in the comments.",
                 "Which question should we try next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

if __name__ == "__main__":
    for v in VIDEOS:
        json.dump(v, open(f"longform/{v['slug']}.json", "w"), ensure_ascii=False, indent=1)
        words = sum(len(s["text"].split()) for s in v["segments"])
        print(v["slug"], len(v["segments"]), "segments", words, "words", f"~{words/140:.1f} min")
