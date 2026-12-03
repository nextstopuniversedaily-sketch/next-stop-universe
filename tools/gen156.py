"""Ep 156-176: 'easy to ask, hard to digest' Shorts — simple questions with mind-bending answers
(the format behind the biggest space Shorts: what's outside the universe, before the Big Bang, is there another you).
Run once from the repo root; re-running overwrites the 'Next stop' teasers set afterwards."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen128 as g
from gen128 import T, I, C, E

g.EPS.clear()
ep = g.ep
HUDF = "Hubble ultra deep field high rez edit1"
CMB = "Cosmic Microwave Background (CMB)"
EARTH = "The Earth seen from Apollo 17"
MW = "A Dark Sky Full of Light (horalek-vst-milky-way)"
LANI = "Laniakea Supercluster (Cropped)"
ANDRO = "Andromeda Galaxy (with h-alpha)"

ep(156, "whats-outside-the-universe", "Outside the Universe", "What's Outside the Universe?", "🌌",
   "A simple question with a mind-bending answer: there may be no 'outside' at all. What we can see, what lies beyond it, and why the universe may have no edge.",
   ["outside the universe", "edge of the universe", "observable universe", "cosmology", "mind blowing space"], "#universe #space #mindblown",
   [T("What's outside the universe? It's the simplest question in science, and the answer breaks your brain.", wiki="Observable universe", commons=[HUDF]),
    I("First, what we can see. Light has had thirteen point eight billion years to travel, so there's a limit to how far we can look.", "What we can see", commons=[HUDF]),
    C("Because space kept stretching, that visible bubble is now about ninety-three billion light-years wide.", "93 billion", "light-years across"),
    I("But that's only the part we can see. Beyond it, there's almost certainly more universe. Just more galaxies, forever out of sight.", "More beyond the edge", commons=[LANI]),
    I("And here's the hard part. The universe may not be inside anything. There may be no outside at all.", "No outside", commons=[CMB]),
    C("Think of an ant on a balloon. It can walk forever and never find an edge. Space might work the same way, or simply go on forever.", "No edge", "just more space"),
    E("So what do you think is out there? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(157, "before-the-big-bang", "Before the Big Bang", "What Was There Before the Big Bang?", "💥",
   "Before the Big Bang there may have been no 'before' at all, because time itself may have started then. Stephen Hawking compared the question to asking what is north of the North Pole.",
   ["before the big bang", "big bang", "stephen hawking", "beginning of time", "cosmology", "mind blowing space"], "#bigbang #universe #space",
   [T("What was there before the Big Bang? The honest answer is the strangest thing in science.", wiki="Big Bang", commons=[CMB]),
    I("The Big Bang wasn't an explosion in space. It was space itself, starting to stretch, everywhere at once.", "Not an explosion", commons=[HUDF]),
    C("And time may have started with it. If so, there was no 'before'. Not darkness. Not emptiness. Nothing to wait in.", "t = 0", "the start of time?"),
    I("Stephen Hawking said asking what came before the Big Bang is like asking what's north of the North Pole.", "North of the North Pole?", commons=["North Pole sea ice Arctic"], wiki="North Pole"),
    I("Some scientists think our universe bounced back from an older one that collapsed. Others think it budded off from another universe.", "Or a bounce?", commons=["Laniakea Supercluster (Cropped)"]),
    C("Right now, nobody knows. It's one of the biggest unanswered questions there is.", "?", "still unsolved"),
    E("Which do you believe: nothing before, or something before? Comment below, and follow for the next stop.", commons=[MW])])

ep(158, "center-of-the-universe", "The Center", "Where Is the Center of the Universe?", "🎯",
   "Every galaxy sees the others rushing away, so everyone looks like the center. In a sense, the center of the universe is everywhere, including where you're sitting.",
   ["center of the universe", "expanding universe", "big bang", "hubble", "cosmology", "mind blowing space"], "#universe #space #science",
   [T("Where is the center of the universe? You might be sitting in it.", wiki="Expansion of the universe", commons=[HUDF]),
    I("In 1929, Edwin Hubble found that almost every galaxy is moving away from us. The farther they are, the faster they go.", "Everything moves away", commons=["Coma Cluster (noirlab2420a)"]),
    I("So are we the center? No. Every galaxy sees exactly the same thing.", "Not special", commons=["Stephan's Quintet Hubble 2009.full"]),
    C("Picture raisin bread rising in an oven. Every raisin sees every other raisin moving away. None of them is the middle.", "Raisin bread", "every raisin moves apart"),
    I("The Big Bang didn't happen at one spot. It happened everywhere at once, including the spot where you are right now.", "It happened everywhere", commons=[CMB]),
    C("So there's no center. Or, if you like, the center is everywhere.", "Everywhere", "is the center"),
    E("Does that make you feel big or small? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(159, "is-the-universe-infinite", "Infinite?", "Does the Universe Go On Forever?", "♾️",
   "Measurements show space is almost perfectly flat, which means the universe is either infinite or far, far bigger than the part we can see.",
   ["infinite universe", "is the universe infinite", "flat universe", "planck", "cosmology", "mind blowing space"], "#universe #infinity #space",
   [T("Does the universe go on forever? Scientists measured it, and the answer is scary either way.", wiki="Shape of the universe", commons=[HUDF]),
    I("Space can be curved, like a ball, or flat, like a sheet of paper that never ends.", "Curved or flat?", commons=[CMB]),
    C("Satellites measured the oldest light in the universe. Space came out flat, to within a fraction of a percent.", "Flat", "within a fraction of a percent"),
    I("Flat space might mean the universe really is infinite. Galaxies, forever, in every direction.", "Galaxies forever?", commons=[LANI]),
    I("Or it's finite, but so huge that the part we can see is a tiny speck of it.", "Or unimaginably huge", commons=["Hubble ultra deep field"]),
    C("Either way, almost all of the universe is somewhere you will never see.", "Never", "seen by anyone"),
    E("Infinite or not infinite? Pick one in the comments, and follow for the next stop.", commons=[MW])])

ep(160, "what-is-nothing", "Nothing", "Is Empty Space Really Empty?", "🫥",
   "Take away every atom and every bit of light, and empty space still isn't empty: it fizzes with energy. In 1997 a lab experiment measured the push of 'nothing'.",
   ["what is nothing", "quantum vacuum", "casimir effect", "empty space", "dark energy", "mind blowing space"], "#physics #space #mindblown",
   [T("If you took away every atom, every bit of light, everything, what would be left?", commons=[MW], wiki="Vacuum"),
    I("You'd think: nothing. Perfectly empty space. But physics says empty space isn't empty.", "Not empty", commons=[HUDF]),
    I("Even a perfect vacuum fizzes with tiny bursts of energy, flickering in and out of existence.", "Fizzing with energy", commons=["Abell 1689"]),
    C("In 1997, scientists measured it. Two metal plates in a vacuum were pushed together by 'nothing'. It's called the Casimir effect.", "1997", "'nothing' pushed back"),
    I("And empty space seems to carry its own energy, which is pushing the universe apart faster and faster. We call it dark energy.", "Dark energy", commons=[LANI]),
    C("So true nothing may not exist anywhere. Not even in the emptiest corner of space.", "0", "real nothing"),
    E("Does 'nothing' make your head hurt too? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(161, "looking-at-the-past", "Time Machine", "Are You Looking at the Past Right Now?", "⏳",
   "Light takes time to travel, so everything you see is the past: the Sun as it was eight minutes ago, Andromeda as it was 2.5 million years ago.",
   ["looking back in time", "speed of light", "andromeda", "light years", "night sky", "mind blowing space"], "#space #light #universe",
   [T("Every time you look up, you're looking into the past. And you can't stop doing it.", commons=[MW], wiki="Look-back time"),
    C("The Sun you see is the Sun as it was about eight minutes ago. Its light needs that long to reach you.", "8 minutes", "into the past"),
    C("The Moon is about one second in the past.", "1.3 s", "the Moon"),
    I("The stars at night? Their light left them years, centuries, even thousands of years ago.", "Old starlight", commons=["Orion Constellation (2006-01-1836)"]),
    I("The Andromeda galaxy, one of the farthest things you can see with your own eyes, shows you light from two and a half million years ago. Before humans existed.", "2.5 million years ago", commons=[ANDRO]),
    I("Even the person sitting across from you is a few billionths of a second in the past.", "Everything is the past", commons=[EARTH]),
    E("What's the oldest thing you've ever seen in the sky? Tell me in the comments, and follow for the next stop.", commons=[ANDRO])])

ep(162, "how-big-is-the-universe", "93 Billion", "How Can the Universe Be Bigger Than Its Age?", "📏",
   "The universe is 13.8 billion years old, yet the part we can see is about 93 billion light-years across. Nothing broke the speed of light: space itself stretched.",
   ["size of the universe", "observable universe", "expanding universe", "speed of light", "cosmology", "mind blowing space"], "#universe #space #science",
   [T("The universe is thirteen point eight billion years old. So how is it ninety-three billion light-years wide?", wiki="Observable universe", commons=[HUDF]),
    C("Nothing can travel faster than light. So in thirteen point eight billion years, light should only cover thirteen point eight billion light-years.", "13.8 billion", "years old"),
    C("But the part of the universe we can see is about ninety-three billion light-years across.", "93 billion", "light-years wide"),
    I("Here's the trick. Galaxies aren't racing through space. Space itself is stretching between them.", "Space stretches", commons=[LANI]),
    I("While old light was travelling toward us, the space it crossed kept growing, carrying distant galaxies even farther away.", "The road keeps growing", commons=["Hubble ultra deep field"]),
    C("And space is allowed to stretch faster than light. The speed limit is only for things moving through it.", "No limit", "for space itself"),
    E("Did that just blow your mind, or did you already know? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(163, "why-time-goes-forward", "Arrow of Time", "Why Does Time Only Go Forward?", "⏩",
   "Most laws of physics work the same forwards and backwards, yet eggs break and never un-break. The answer is entropy, and it leads all the way back to the Big Bang.",
   ["arrow of time", "entropy", "why time moves forward", "physics", "big bang", "mind blowing space"], "#time #physics #universe",
   [T("Why does time only go forward? Physics doesn't actually know why it should.", commons=[MW], wiki="Arrow of time"),
    I("Here's the weird part: most laws of physics work just as well backwards. A film of planets orbiting looks fine in reverse.", "Physics works backwards", commons=["The Solar System Montage - GPN-2000-000454"]),
    C("But you never see a broken egg jump back together. Something gives time a direction.", "Egg", "never un-breaks"),
    C("That something is entropy: things naturally go from ordered to messy, because there are far more ways to be messy.", "Entropy", "order turns into mess"),
    I("So why was anything ordered to begin with? Because the universe started in an incredibly ordered state, at the Big Bang.", "It started neat", commons=[CMB]),
    I("Every second you live, the universe gets a little messier. That's what 'forward' means.", "Forward = messier", commons=[HUDF]),
    E("If you could make time go backwards for one minute, what would you undo? Comment below, and follow for the next stop.", commons=[MW])])

ep(164, "are-we-in-a-simulation", "The Simulation", "Could You Be Living in a Simulation?", "🖥️",
   "In 2003 philosopher Nick Bostrom argued that if civilizations can run realistic simulations, simulated minds could vastly outnumber real ones. Nobody has found a way to test it yet.",
   ["simulation theory", "simulation hypothesis", "nick bostrom", "are we in a simulation", "philosophy", "mind blowing space"], "#simulation #universe #mindblown",
   [T("How would you know if you were living in a computer simulation? You might not.", commons=[HUDF], wiki="Simulation hypothesis"),
    C("In 2003, the philosopher Nick Bostrom made an argument that still bothers scientists.", "2003", "the simulation argument"),
    I("If a future civilization could simulate whole worlds, full of conscious people, it might run millions of them.", "Millions of worlds", commons=[LANI]),
    C("Then simulated people would vastly outnumber real ones. And the odds that you're one of the real ones would be tiny.", "1 in millions", "chance you're 'real'?"),
    I("Some point to clues: the universe runs on clean mathematical rules, and nothing can go faster than light, a bit like a speed limit in a computer.", "Clues?", commons=[CMB]),
    C("But so far, nobody has found a way to test it. It's an idea, not a discovery.", "?", "untested"),
    E("Real or simulated? Vote in the comments, and follow for the next stop.", commons=[MW])])

ep(165, "walk-to-the-moon", "Walk to the Moon", "How Long Would It Take to Walk to the Moon?", "🚶",
   "If you could walk to the Moon at 5 km/h without stopping, it would take nearly nine years. Light does the trip in about 1.3 seconds.",
   ["walk to the moon", "distance to the moon", "how far is the moon", "space scale", "moon", "space facts"], "#moon #space #scale",
   [T("If there were a road to the Moon, how long would it take you to walk there?", wiki="Moon", commons=["Earth-Moon-edit3"]),
    C("The Moon is about three hundred and eighty-four thousand kilometers away.", "384,400 km", "to the Moon"),
    C("Walking at five kilometers an hour, without sleeping, eating or stopping once, it would take you almost nine years.", "8.8 years", "of nonstop walking"),
    C("Driving at a hundred kilometers an hour? About five months.", "5 months", "by car"),
    I("The Apollo astronauts did it in about three days.", "3 days", commons=["Earth, Moon and Lunar Module, AS11-44-6643"]),
    C("And light? About one point three seconds.", "1.3 s", "at the speed of light"),
    I("And yet all the planets of the solar system could fit, lined up, in the gap between Earth and the Moon.", "All the planets fit", commons=["The Solar System Montage - GPN-2000-000454"]),
    E("Would you walk to the Moon if there were a road? Yes or no in the comments, and follow for the next stop.", commons=["Earth, Moon and Lunar Module, AS11-44-6643"])])

ep(166, "drive-to-the-sun", "Road Trip to the Sun", "How Long Would It Take to Drive to the Sun?", "🚗",
   "Driving nonstop at 100 km/h, a trip to the Sun would take about 171 years. To the nearest star, about 46 million years.",
   ["drive to the sun", "distance to the sun", "space scale", "nearest star", "proxima centauri", "space facts"], "#sun #space #scale",
   [T("Imagine driving to the Sun. Full tank, no stops. When would you arrive?", wiki="Sun", commons=["The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819"]),
    C("The Sun is about one hundred and fifty million kilometers away.", "150 million km", "to the Sun"),
    C("At a hundred kilometers an hour, never stopping, you'd need about one hundred and seventy-one years.", "171 years", "of driving"),
    I("You'd never make it. Neither would your children. Your great-grandchildren might.", "A family trip", commons=[EARTH]),
    C("Sunlight makes the same trip in about eight minutes.", "8 min", "for light"),
    C("And the nearest star after the Sun? Driving there would take about forty-six million years.", "46 million", "years to Proxima Centauri"),
    I("That's how empty space is. And that's the closest one.", "Empty, empty space", commons=[MW]),
    E("What snacks would you pack for a 171-year road trip? Comment below, and follow for the next stop.", commons=["The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819"])])

ep(167, "fall-through-the-earth", "Hole Through Earth", "What If You Jumped Into a Hole Through the Earth?", "🕳️",
   "Ignoring heat and air, a fall straight through the Earth would take you to the other side in roughly 38 to 42 minutes, and then you'd fall back.",
   ["hole through the earth", "falling through earth", "gravity", "what if", "physics", "earth core"], "#earth #whatif #physics",
   [T("What if you dug a hole straight through the Earth, and jumped in?", wiki="Gravity tunnel", commons=["Outer core convection rolls"]),
    I("Let's ignore the heat, the lava and the air. Just you, falling.", "Just falling", commons=[EARTH]),
    C("You'd speed up the whole way to the center, passing it at around eight kilometers per second.", "~8 km/s", "at Earth's center"),
    I("At the very center, you'd be weightless. Earth's gravity would pull you equally in every direction.", "Weightless at the core", commons=["Outer core convection rolls"]),
    I("Then you'd start slowing down, and float up out of the hole on the other side of the world.", "Out the other side", commons=["ISS043-E-143486 - View of Earth"]),
    C("The whole trip would take you about thirty-eight to forty-two minutes.", "~40 min", "to the other side"),
    I("And then, unless someone caught you, you'd fall back again. Forever, back and forth.", "Back and forth forever", commons=["Earthset (art002e009288)"]),
    E("Where would you come out on the other side of the world? Comment below, and follow for the next stop.", commons=[EARTH])])

ep(168, "why-the-moon-doesnt-fall", "The Falling Moon", "Why Doesn't the Moon Fall Down?", "🌕",
   "It does. The Moon is falling toward Earth all the time, but it moves sideways so fast that it keeps missing. That's what an orbit is.",
   ["why doesnt the moon fall", "orbit", "gravity", "isaac newton", "moon", "physics"], "#moon #gravity #space",
   [T("If gravity pulls everything down, why doesn't the Moon fall on us?", wiki="Moon", commons=["Earth-Moon-edit3"]),
    I("Here's the answer nobody tells you: it is falling. Right now.", "It IS falling", commons=["Earth, Moon and Lunar Module, AS11-44-6643"]),
    C("The Moon is also racing sideways at about a kilometer every second.", "1 km/s", "sideways"),
    I("So while it falls toward us, it moves so far sideways that it keeps missing Earth. Over and over.", "Always missing", commons=["Earthset (art002e009288)"]),
    I("Isaac Newton figured this out: a cannonball fired fast enough would fall around the Earth forever. That's an orbit.", "Newton's cannonball", wiki="Newton's cannonball"),
    I("The space station does it too. Astronauts float because they're falling all the time, together with the station.", "Astronauts are falling", commons=["Good Morning From the International Space Station"]),
    E("Did you know orbit just means falling and missing? Tell me in the comments, and follow for the next stop.", commons=["Earth-Moon-edit3"])])

ep(169, "galaxies-disappearing", "Fading Galaxies", "One Day, You Won't Be Able to See Any Other Galaxies", "🔭",
   "Because the universe's expansion is speeding up, distant galaxies are slipping out of view. In about a hundred billion years, future astronomers in our merged galaxy may see no other galaxies at all.",
   ["dark energy", "expanding universe", "galaxies disappearing", "future of the universe", "milkomeda", "mind blowing space"], "#universe #galaxies #space",
   [T("One day, astronomers will look into the sky and see no other galaxies at all. Just darkness.", commons=[HUDF], wiki="Accelerating expansion of the universe"),
    I("Right now, we can see billions of galaxies. But they're all moving away, and the expansion is speeding up.", "Speeding away", commons=[HUDF]),
    C("In 1998, astronomers discovered the expansion is accelerating. They won a Nobel Prize for it.", "1998", "the expansion speeds up"),
    I("Little by little, distant galaxies will slip over the horizon. Their light will never reach us again.", "Slipping out of view", commons=[LANI]),
    I("Our own galaxy will merge with Andromeda and its neighbours into one giant galaxy.", "One merged galaxy", commons=[ANDRO]),
    C("In about a hundred billion years, astronomers there could look out and find nothing. They might think their galaxy is the whole universe.", "100 billion", "years from now"),
    E("Are we lucky to live now, while we can still see it all? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(170, "sand-grain-sun", "Grain of Sand", "If the Sun Were a Grain of Sand, How Far Is the Next Star?", "⏳",
   "Shrink the Sun to a 1 mm grain of sand: Earth is a speck 11 cm away, and the nearest star is another grain about 29 km away.",
   ["scale of the universe", "space is empty", "proxima centauri", "solar system scale", "space facts", "mind blowing space"], "#space #scale #universe",
   [T("If the Sun were a grain of sand, how far away would the next star be?", commons=["The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819"], wiki="Sun"),
    C("Let's shrink the Sun to a grain of sand, one millimeter wide.", "1 mm", "the Sun"),
    C("Earth would be a speck of dust you can barely see, about eleven centimeters away.", "11 cm", "to Earth"),
    C("Neptune, the last planet, would be about three meters away.", "3 m", "to Neptune"),
    C("And the nearest star, another grain of sand, would be about twenty-nine kilometers away.", "29 km", "to the nearest star"),
    I("Between them: nothing. Twenty-nine kilometers of almost perfect emptiness.", "Almost nothing", commons=[MW]),
    I("That's what space really is. Mostly empty, with tiny grains, unimaginably far apart.", "Mostly empty", commons=[HUDF]),
    E("Did you think stars were closer than this? Yes or no in the comments, and follow for the next stop.", commons=[MW])])

ep(171, "atoms-in-your-body", "You vs the Universe", "Are There More Atoms in You Than Stars in the Universe?", "🧬",
   "Your body holds about seven billion billion billion atoms, thousands of times more than the estimated number of stars in the observable universe.",
   ["atoms in the human body", "how many stars", "big numbers", "you are a universe", "space facts", "mind blowing space"], "#space #science #mindblown",
   [T("There are more atoms in your body than stars in the entire universe. By far.", commons=[HUDF], wiki="Observable universe"),
    C("Scientists estimate the visible universe holds around a trillion galaxies' worth of stars, roughly a one followed by twenty-four zeros.", "1 + 24 zeros", "stars, roughly"),
    C("Your body contains about seven billion billion billion atoms. That's a seven followed by twenty-seven zeros.", "7 + 27 zeros", "atoms in you"),
    C("That's thousands of times more atoms in you than stars in every galaxy we can see.", "1,000s ×", "more atoms than stars"),
    I("And many of those atoms were made inside stars that exploded long before the Sun was born.", "Made in stars", commons=["Pillars of creation 2014 HST WFC3-UVIS full-res denoised"]),
    I("So in a way, you're a universe too. A crowded one.", "You are a universe", commons=[EARTH]),
    E("Does that make you feel tiny or huge? Tell me in the comments, and follow for the next stop.", commons=[MW])])

ep(172, "another-you", "Another You", "Is There Another You Somewhere in the Universe?", "👥",
   "If space is truly infinite and matter is spread randomly, physicist Max Tegmark estimated an identical copy of you would exist about 10^(10^28) meters away. It's a big 'if'.",
   ["another you", "parallel universe", "multiverse", "max tegmark", "infinite universe", "mind blowing space"], "#multiverse #universe #mindblown",
   [T("Somewhere out there, could there be another you, reading this exact sentence?", commons=[HUDF], wiki="Multiverse"),
    I("If space goes on forever, something strange happens. Atoms can only be arranged in so many ways.", "Only so many patterns", commons=[LANI]),
    I("In an infinite universe, every arrangement that can happen, happens. Again and again.", "Everything repeats", commons=["Hubble ultra deep field"]),
    C("Physicist Max Tegmark estimated your nearest identical copy would be about ten to the ten to the twenty-eight meters away.", "10^(10^28) m", "to the next 'you'"),
    C("That number has about as many digits as there are atoms in your body. Nobody could ever write it out.", "Unwritable", "as many digits as atoms in you"),
    I("But it's a big 'if'. Nobody knows if space really is infinite.", "A big 'if'", commons=[CMB]),
    E("If you met the other you, what would you ask? Comment below, and follow for the next stop.", commons=[MW])])

ep(173, "blue-sky-black-space", "Blue Sky, Black Space", "Why Is the Sky Blue but Space Black?", "🌅",
   "Air scatters blue sunlight across the sky; space has no air to scatter it, so it looks black even in full sunlight. On Mars, sunsets turn blue.",
   ["why is the sky blue", "why is space black", "rayleigh scattering", "mars sunset", "sky color", "space facts"], "#sky #space #science",
   [T("The Sun is shining in space too. So why is the sky blue, but space is black?", commons=["ISS043-E-143486 - View of Earth"], wiki="Diffuse sky radiation"),
    I("Sunlight looks white, but it's really every color mixed together.", "White = every color", commons=["The Sun by the Atmospheric Imaging Assembly of NASA's Solar Dynamics Observatory - 20100819"]),
    I("When it hits our air, tiny molecules bounce the blue light around much more than the red. So blue comes at you from every direction.", "Air scatters blue", commons=["ISS-20 Thunderstorms on the Brazilian Horizon"]),
    I("In space, there's no air to bounce the light. So even in full sunlight, the sky is black.", "No air, no blue", commons=["Good Morning From the International Space Station"]),
    I("On the Moon, astronauts saw a black sky at noon.", "Black sky at noon", commons=["Earth, Moon and Lunar Module, AS11-44-6643"]),
    I("And on Mars, it's reversed: the dusty sky is orange in the day, and sunsets turn blue.", "Blue sunsets on Mars", commons=["MarsSunset"]),
    E("Which would you rather see: a blue sunset on Mars, or a black sky at noon? Comment below, and follow for the next stop.", commons=["MarsSunset"])])

ep(174, "universe-inside-black-hole", "Inside a Black Hole?", "Could Our Universe Be Inside a Black Hole?", "🕳️",
   "Some physicists have suggested our universe could be the inside of a black hole in a bigger universe. In 2025 a disputed Webb study found more galaxies spinning one way than the other. It's an idea, not a fact.",
   ["universe inside a black hole", "black hole cosmology", "james webb", "galaxy rotation", "multiverse", "mind blowing space"], "#blackhole #universe #mindblown",
   [T("What if our whole universe is inside a black hole?", wiki="Black hole cosmology", commons=["Black hole - Messier 87 crop max res"]),
    I("It sounds crazy. But some physicists take it seriously.", "Crazy, or not?", commons=["Artist's impression of a black hole and accretion disk (Black-Hole-5K)"]),
    I("A black hole is a region you can never leave. Our universe has an edge we can never see past, too.", "An edge we can't cross", commons=[HUDF]),
    C("And if you squeeze all the matter of our visible universe into a black hole, it would be roughly as big as the visible universe itself.", "Same size", "a strange coincidence"),
    C("In 2025, one study of Webb images claimed about two thirds of distant galaxies spin the same way. If true, our universe might be spinning, like a black hole.", "2/3", "spin one way?"),
    I("But other scientists disagree, and it hasn't been confirmed. For now, it's a fascinating idea, not a fact.", "Not confirmed", commons=["James Webb Space Telescope Artist Conception - 50489833002"]),
    E("Would it scare you if it were true? Yes or no in the comments, and follow for the next stop.", commons=[MW])])

ep(175, "gps-and-einstein", "Einstein in Your Pocket", "Why Would Your Phone's GPS Fail Without Einstein?", "📍",
   "GPS satellites' clocks run about 38 microseconds a day faster than clocks on the ground, because of speed and gravity. Without Einstein's corrections, positions would drift by kilometers every day.",
   ["gps relativity", "einstein", "time dilation", "gps satellites", "general relativity", "physics"], "#einstein #gps #physics",
   [T("Every time you open a map on your phone, you're using Einstein's strangest idea.", commons=["GPS satellite constellation"], wiki="Global Positioning System"),
    I("Your phone finds you by timing signals from GPS satellites, about twenty thousand kilometers up.", "Timing signals", commons=["GPS Block IIIA"]),
    I("Einstein said time runs differently depending on your speed and on gravity.", "Time is stretchy", commons=["Abell 1689"]),
    C("Up there, weaker gravity makes the satellites' clocks tick faster, and their speed makes them tick slower. Overall, they gain about thirty-eight millionths of a second every day.", "38 millionths", "of a second gained per day"),
    C("That sounds like nothing. But without correcting it, your position would drift by about ten kilometers every single day.", "~10 km", "of error per day"),
    I("So engineers set the satellite clocks to tick a little slower before launch. Einstein, in your pocket.", "Fixed before launch", commons=["GPS satellite constellation"]),
    E("Did you know time runs at a different speed on your head than on your feet? Tell me in the comments, and follow for the next stop.", commons=[EARTH])])

ep(176, "can-you-see-the-big-bang", "Seeing the Beginning", "Can You Actually See the Big Bang?", "👀",
   "Almost: the farthest we can see is the cosmic microwave background, a glow released 380,000 years after the Big Bang. Before that, the universe was a fog.",
   ["see the big bang", "cosmic microwave background", "oldest light", "cosmology", "big bang", "mind blowing space"], "#bigbang #space #universe",
   [T("Can you actually see the Big Bang? Almost. And the picture is real.", wiki="Cosmic microwave background", commons=[CMB]),
    I("Looking far away means looking back in time. So the farther a telescope looks, the closer it gets to the beginning.", "Far = long ago", commons=[HUDF]),
    I("Webb sees galaxies as they were just a few hundred million years after the Big Bang.", "Baby galaxies", commons=["Jades Deep Field Annotated"]),
    C("But there's a wall. For the first three hundred and eighty thousand years, the universe was a glowing fog that light couldn't escape.", "380,000", "years of fog"),
    I("When the fog cleared, light escaped. We still see that glow today, in every direction. This map is the oldest picture there is.", "The oldest picture", commons=[CMB]),
    C("Those tiny spots grew into every galaxy, every star, and eventually, you.", "You", "started as a spot here"),
    E("Would you hang the oldest picture in the universe on your wall? Comment below, and follow for the next stop.", commons=[CMB])])

if __name__ == "__main__":
    for r in g.build():
        print(r)
