"""Three 'easy to ask, hard to digest' long videos (Jan 2027). Run from the repo root: python3 tools/genlong4.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genlong import img, card, question, title, end, SUB_LINE, COMMON_TAGS, MW, STARGAZE, ISSMORN, EARTH, SUN, CITY
from genlong3 import HUDF, CMB, LANI, LENS, PILLARS, ANDRO, EINSTEIN, STEPHAN, COMA, CARINA, DESERT, APOLLO17, OUTRO

VOYAGER = "Voyager spacecraft.jpg"
ISSDRAGON = "The station pictured from the SpaceX Crew Dragon 5.jpg"
JWST = "James Webb Space Telescope Artist Conception - 50489833002.jpg"
WEBBDEEP = "Webb's First Deep Field.jpg"
BAOBAB = "Milky Way over Avenue of Baobabs (ann22042n).jpg"
PROXIMA = "New shot of Proxima Centauri, our nearest neighbour.jpg"
EARTHSET = "Earthset (art002e009288).jpg"
EARTHMOON = "Earth, Moon and Lunar Module, AS11-44-6643.jpg"
STARSHIP = "SpaceX Starship ignition during IFT-5.jpg"
LASER = "Laser Towards Milky Ways Centre.jpg"
SAIL = "Sailing beneath a sea of stars (potw2530a).jpg"
BALLOON = "Hot Air Balloon Ride by Sky Waltz.jpg"
M83 = "Messier83 - Heic1403a.jpg"
ROSE = "UGC 1810 and UGC 1813 in Arp 273 (captured by the Hubble Space Telescope).jpg"
ANTENNAE = "Antennae galaxies xl.jpg"
MICE = "The Mice (NGC 4676)- Colliding Galaxies With Tails of Stars and Gas (2002-11-1191).jpg"
PERSEUS = "Central regions Perseus galaxy cluster.jpg"
TRAILS = "Star Trails Above Gemini North (iotw2506a).jpg"
TRAILS2 = "Kitt Peak National Observatory Beneath Star Trails (noirlab2512ae).jpg"
WATCH = "Pocket watch of William S. Haynes.jpg"
HOURGLASS = "Hourglass with sand.jpg"
CUPOLA = "ISS-68 NASA astronaut Frank Rubio peers through a window in the cupola.jpg"
GPS = "GPS satellite constellation.jpg"
BH = "Artist's impression of a black hole and accretion disk (Black-Hole-5K).jpg"
M87 = "Black hole - Messier 87 crop max res.jpg"
WORMHOLE = "Green Wormhole.png"
TREX = "Tyrannosaurus Rex (Zhengzhou).jpg"
FIREWORKS = "Bratislava New Year Fireworks.jpg"
MOONRISE = "Moon over Horizon - ISS - August 30 2026 (55502157806).jpg"
SUNSET = "View of sunset over Eyjafjörður in Svalbarðsstrandarhreppur commune, Iceland, 20240715 2237 1028.jpg"
CRAB = "Crab Nebula.jpg"
ORION = "Orion Nebula - Hubble 2006 mosaic 18000.jpg"
RING = "Hubble reveals the Ring Nebula’s true shape.jpg"
CATSEYE = "Looking at the Cat’s Eye Nebula with Hubble (potm2602b).jpg"
REDDWARF = "Flaring red dwarf star (artist's impression) (opo1102a).jpg"
SIRIUSB = "Sirius A and B artwork.jpg"
WDDEBRIS = "Artist’s impression of debris around a white dwarf star.jpg"
BINARYBH = "Artist’s Impression of Heaviest Supermassive Binary Black Hole (noirlab2405a).jpg"
NS = "Artist's Illustration of Neutron Star (2009-cassio-more-2 - neutron).jpg"
ROGUE = "Icy Earth-mass Rogue Planet (SVS14380).jpg"
OMEGA = "Omega Centauri by ESO.jpg"
B68 = "Barnard 68.jpg"
TARANTULA = "A New View of the Tarantula Nebula.jpg"
HORSE = "Hubble Sees a Horsehead of a Different Color.jpg"
SOMBRERO = "Artist’s impression of quasar J0313-1806.jpg"

VIDEOS = []

# ============================================================== THE EDGE OF THE UNIVERSE
VIDEOS.append(dict(
    slug="never-reach-edge-of-universe", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Reach the Edge of the Universe",
    screen_title="Why You'd Never Reach the Edge of the Universe",
    subtitle="A journey that gets longer as you travel",
    yt_title="Why You'd Never Reach the Edge of the Universe",
    intro=("If you flew in a straight line forever, would you hit a wall, fall off an edge, or come back to where you started? We leave "
           "Earth, pass Voyager 1, cross the Milky Way, and chase the most distant galaxy ever confirmed, to find out why the edge "
           "of the universe is a place you can point at, but never arrive."),
    questions=["If you could ride a light beam anywhere, where would you go?",
               "Does the universe go on forever, or does it end somewhere?",
               "Which impossible question should we try to answer next?"],
    hashtags="#universe #space #astronomy #cosmology #science",
    tags=["edge of the universe", "why you'd never reach the edge of the universe", "does the universe have an edge",
          "what is at the end of the universe", "observable universe", "how big is the universe", "is the universe infinite",
          "voyager 1", "one light-day", "most distant galaxy", "mom-z14", "expanding universe", "shape of the universe"] + COMMON_TAGS,
    thumbnail={"wiki": ["Observable universe"], "query": "Observable universe", "white": "NO EDGE", "accent": "EVER..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Pick a direction. Now fly straight, forever. Would you hit a wall? Fall off an edge? Here's the strange part. "
              "Every second you travel, the finish line moves away from you, faster than light.",
              [WEBBDEEP], "Webb First Deep Field", "Fly straight, forever"),
        img(SUB_LINE + "Tonight we try to reach the edge of the universe. And stay to the end, because by then you'll know where "
            "the edge really is. It's not where you think.", [ISSMORN], subscribe=True),

        img("Let's start with the farthest thing we've ever sent. Voyager 1. It left Earth in nineteen seventy-seven, and it has been "
            "flying outward ever since, at about seventeen kilometers every second.", [VOYAGER], chapter="Our best attempt so far",
            headline="Our best attempt"),
        card("In November twenty twenty-six, it finally reached one light-day from Earth. That means light covers in a single day what "
             "took Voyager forty-nine years.", "1 light-day", "after 49 years of flying", "Voyager 1, November 2026"),
        img("The next star, Proxima Centauri, is more than four light-years away. At Voyager's speed, that's about seventy-five thousand years. "
            "And that's just next door.", [PROXIMA], headline="Next door: 75,000 years"),
        img("So what about the edge of everything we can see? At that speed, you'd need more than eight hundred trillion years. The universe "
            "itself isn't even fourteen billion years old.", ["Milky way in Elbrus.jpg"], headline="800 trillion years"),
        img("Clearly, we need a faster ship.", [STARSHIP], headline="We need a faster ship"),

        img("So let's cheat. Imagine an engine that never runs out, pushing you gently, all the time. Just strong enough that you feel "
            "your normal weight, as if you were standing on Earth.", [LASER], chapter="The perfect spaceship", headline="The perfect spaceship"),
        img("After a year, you'd be doing about three quarters of the speed of light. And now Einstein steps in. The faster you go, the slower your clock ticks "
            "compared to the clocks at home.", [EINSTEIN], headline="Your clock slows down"),
        img("The centre of our galaxy is about twenty-six thousand light-years away. On your ship, you'd get there in around twenty years. "
            "You'd still recognise yourself in the mirror.", [BAOBAB], headline="20 years to the galaxy's centre"),
        card("And the Andromeda galaxy, two and a half million light-years away? About twenty-eight years of your life. You could leave "
             "as a young adult, and arrive before you retire.", "28 years", "to the Andromeda galaxy", "measured on your own clock"),
        img("But look back. On Earth, two and a half million years have gone by. Everyone you ever knew, every city, every language, is gone. "
            "There's no one left to tell.", [EARTHSET], headline="2.5 million years at home"),
        question("So here's my first question. If you could ride that ship anywhere, knowing you could never come home to the same world, "
                 "where would you go? Tell us in the comments.", "Where would you go, if you could never return?"),

        img("Andromeda is still our own neighbourhood. Beyond it are galaxies in every direction. Hundreds of billions of them, maybe "
            "trillions.", [ANDRO], chapter="Leaving the neighbourhood", headline="Galaxies everywhere"),
        img("They gather in clusters, with hundreds or thousands of galaxies bound together by gravity.", [COMA], headline="Clusters"),
        img("And the clusters link up into giant threads and walls. This is our own supercluster, Laniakea. Its name means "
            "immense heaven in Hawaiian, and the Milky Way is one tiny dot inside it.", [LANI], headline="Laniakea: immense heaven"),
        img("And the deeper you look, the younger everything gets. Because light takes time to travel, far away also means long ago.",
            [HUDF], headline="Far away means long ago"),
        card("The most distant galaxy confirmed so far is called Mom z fourteen. We see it as it was just two hundred and eighty million "
             "years after the Big Bang.", "MoM-z14", "the most distant galaxy confirmed so far", "found by the Webb telescope"),
        img("So surely that's the edge? Let's fly there.", [JWST], headline="Is that the edge?"),

        img("And this is where the journey breaks. Because space itself is stretching.", [SAIL], chapter="The road gets longer",
            headline="Space is stretching"),
        img("Picture dots on a balloon. Blow it up, and every dot moves away from every other dot. No dot is in the middle. None of them is "
            "moving across the rubber. The rubber itself grows.", [BALLOON], headline="Dots on a balloon"),
        img("Galaxies are like that. And the farther away one is, the more space there is in between to stretch. So it recedes faster.",
            [STEPHAN], headline="Farther means faster"),
        img("Beyond about fourteen and a half billion light-years, galaxies are receding from us faster than light. They're not breaking "
            "Einstein's rules. Nothing is racing through space. It's the space that's growing.", [PERSEUS], headline="Faster than light"),
        card("So there's a line out there, about eighteen billion light-years away. Anything past it, you can never reach. Not even if you left "
             "today, at the speed of light.", "18 billion", "light-years: the point of no arrival"),
        card("And here's the number that keeps me up at night. Around ninety-four percent of the galaxies we could see are already past "
             "that line. Their old light still reaches us. But we can never go to them.", "94%", "of visible galaxies are already out of reach"),
        img("It's like seeing a lighthouse from a ship that's drifting out to sea. You can see the light. You'll just never reach the shore.",
            [SUNSET], headline="A light you can't reach"),
        img("And it gets lonelier. Every year, roughly another galaxy's worth of stars slips over that line, forever.", [M83],
            headline="Slipping away"),

        img("So, let's break the rules completely. Imagine I could snap my fingers and put you there, right now, at the edge of the observable "
            "universe. Forty-six billion light-years away.", wiki=["Observable universe"], chapter="Standing at the edge", headline="Standing at the edge"),
        img("What would you see? A wall? A cliff? Darkness?", [B68], headline="What would you see?"),
        img("No. You'd see galaxies. In every direction. A sky that looks very much like ours.", [LENS], headline="More galaxies"),
        img("And if you turned your telescope back toward home, you wouldn't find the Earth. You wouldn't even find the Milky Way. You'd see the hot, "
            "glowing fog of the young universe.", [CMB], headline="Looking back at home"),
        img("Because from there, we are the edge. Someone out there could be looking at us right now, wondering what lies beyond.",
            [STARGAZE], headline="We are someone's edge"),
        img("The edge of the observable universe is like the horizon at sea. It's real. You can point at it. But it isn't a place. It's only "
            "how far you can see from where you're standing.", ["Indian Ocean Tide.jpg"], headline="It's a horizon"),

        img("So what's beyond that horizon? Is there a real edge, somewhere?", [PILLARS], chapter="Is there a real edge?",
            headline="Is there a real edge?"),
        img("Scientists have tried to measure the shape of space itself. If it were curved like the surface of a ball, you could fly straight, "
            "and eventually come back to where you began.", [APOLLO17], headline="Could you come back around?"),
        img("But as far as we can tell, space is flat, to within less than one percent. That hints it may simply go on. Perhaps forever.",
            ["More Galaxies of the Shapley Supercluster (28330672719).png"], headline="As flat as we can measure"),
        card("One study in twenty eleven worked out that the whole universe should be at least two hundred and fifty times bigger than the part we can see. "
             "And that's the minimum.", "250 times", "bigger than what we can see", "at least, says one 2011 estimate"),
        img("And if it's finite, it still doesn't need a wall. Think of an ant walking on a ball. It can walk forever and never find an edge. "
            "The ball isn't endless. It just has no end.", [EARTH], headline="No end, but not endless"),
        question("So here's my second question. Do you think the universe goes on forever? Or does it stop somewhere? Tell us in the comments.",
                 "Does the universe go on forever?", "Yes or no? Tell us in the comments."),

        img("Now, as promised. Where is the edge, really?", [TRAILS], chapter="Where the edge really is", headline="Where is the edge?"),
        img("When we look as far as we possibly can, we don't reach a place. We reach a time. The oldest light there is, set free about three "
            "hundred and eighty thousand years after the beginning.", ["WMAP 2008.png"], headline="Not a place. A time."),
        img("So the edge of the universe isn't out there, in space. It's back there, in the past. It's the moment when everything began.",
            [CARINA], headline="The edge is in the past"),
        img("And that moment didn't happen far away. It happened everywhere. Including right here, in the spot where you're sitting now.",
            [DESERT], headline="It happened right here"),
        img("So why would you never reach the edge of the universe? Because you can't fly to yesterday. You've been standing on the very place "
            "where it all began, your whole life.", ["Night over Chajnantor (2016 04 09 ALMA Central Array Reproj-CC).jpg"], chapter="The verdict", headline="You can't fly to yesterday"),
        question("My last question. Which impossible question should we try to answer next? Tell us in the comments.",
                 "Which question should we try next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== TIME TRAVEL
VIDEOS.append(dict(
    slug="never-travel-back-in-time", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Travel Back in Time",
    screen_title="Why You'd Never Travel Back in Time",
    subtitle="The future is open. The past is locked.",
    yt_title="Why You'd Never Travel Back in Time (But You Can Go Forward)",
    intro=("Time travel to the future is real, and people have already done it. So why can't you go back? We meet the cosmonaut who lives "
           "in his own future, the party Stephen Hawking threw for time travellers, wormholes, paradoxes, and one problem the movies "
           "never mention: the Earth won't be there when you arrive."),
    questions=["Would you take a one-way trip to the future?",
               "Which moment in the past would you visit?",
               "Which impossible question should we try to answer next?"],
    hashtags="#timetravel #space #physics #einstein #science",
    tags=["why you'd never travel back in time", "is time travel possible", "time travel", "time travel to the past", "time dilation",
          "sergei krikalev", "stephen hawking time traveler party", "wormhole time machine", "grandfather paradox", "einstein relativity",
          "chronology protection", "black hole time"] + COMMON_TAGS,
    thumbnail={"files": [TRAILS], "query": "star trails", "white": "NO WAY", "accent": "BACK..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.45], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("If you could go back to one day in your life, which one would it be? Here's the startling part. Time travel is real. People have "
              "already done it. But only in one direction.", [TRAILS], "star trails", "One direction only"),
        img(SUB_LINE + "Today we find out why the future is open, and the past is locked. And stay to the end, for the one problem with time machines "
            "that the movies never mention.", [ISSMORN], subscribe=True),

        img("Meet a real time traveller. His name is Sergei Krikalev. He's a cosmonaut, and he spent eight hundred and three days in orbit.",
            [ISSDRAGON], chapter="A real time traveller", headline="A real time traveller"),
        img("Up there, he circled the Earth at more than seven and a half kilometers every second. And when you move that fast, your time runs a "
            "little slower than everyone else's.", [CUPOLA], headline="Fast means slow"),
        card("So when he came home, he was about one fiftieth of a second younger than he should have been. He had landed, very slightly, "
             "in the future.", "0.02 seconds", "into his own future", "after 803 days in orbit"),
        img("It sounds like a trick. But in nineteen seventy-one, two scientists proved it with passenger planes. They bought tickets for four atomic clocks, "
            "and flew them around the world.", [TRAILS2], headline="Clocks with plane tickets"),
        img("When the clocks came home, they no longer agreed with the ones left behind. They were off by billionths of a second. "
            "Just the kind of difference Einstein had predicted.", [EINSTEIN], headline="Einstein was right"),

        img("Gravity does it too. The stronger the gravity, the slower time passes. That means your feet are ageing more slowly "
            "than your head.", [MOONRISE], chapter="Your feet are younger", headline="Your feet are younger"),
        img("That's not a joke. In twenty ten, scientists raised one very precise clock just thirty-three centimeters above another. "
            "The higher one ticked faster.", [WATCH], headline="33 centimeters was enough"),
        img("The satellites that guide your phone have to correct for both effects, every single day. Without that, your map would drift by "
            "kilometers.", [GPS], headline="Your phone knows"),
        img("So the recipe for travelling to the future is simple. Go very fast, or get very close to something very heavy.", [BH],
            headline="The recipe"),
        img("Park near the edge of a giant black hole, and one hour for you could be years for everyone at home. Come back, and you've "
            "skipped ahead. No magic. Just physics.", [M87], headline="Skipping ahead"),
        question("So here's my first question. If someone offered you a one-way trip, a thousand years into the future, would you go? Yes or no? "
                 "Tell us in the comments.", "One-way trip to the year 3027: would you go?", "Yes or no? Tell us in the comments."),

        img("Now let's turn around. What about the past? In one way, you see it all the time.", [STARGAZE], chapter="You can see the past",
            headline="You can see the past"),
        img("The Moon you see is a little over a second old. The Sun, about eight minutes.", [EARTHMOON], headline="The Moon, one second ago"),
        img("And the Andromeda galaxy, the farthest thing most people can see with their own eyes? That light left two and a half million years ago, "
            "long before there was anyone like us to look up.", [ANDRO], headline="2.5 million years ago"),
        img("Turn that around. If someone sixty-six million light-years away had an impossibly good telescope, they could be watching the last dinosaurs. "
            "Right now.", [TREX], headline="Someone could watch the dinosaurs"),
        img("So the past isn't gone. Its light is still out there, flying through space. But seeing it is not the same as going there.",
            [SAIL], headline="Seeing is not going"),

        img("So could you go there? Surprisingly, the equations don't simply say no. In nineteen forty-nine, the mathematician Kurt Gödel found a "
            "solution to Einstein's own equations, where time loops back on itself.", wiki=["Kurt Gödel"], chapter="The loophole",
            headline="The loophole"),
        img("In his universe, you could set off on a long journey, always moving forward, and arrive before you left. There was just one "
            "problem. The whole universe had to be spinning. And as far as we can tell, ours isn't.", [M83], headline="A spinning universe"),
        img("Then, in nineteen eighty-eight, Kip Thorne and his colleagues found another idea. A wormhole. A tunnel with two mouths, "
            "connecting two places in space.", [WORMHOLE], headline="A tunnel through space"),
        img("Take one mouth on a very fast trip, and bring it back. Its clock has fallen behind. Now the two ends of the tunnel sit "
            "at two different times. Walk through it, and you step into yesterday.", [LENS], headline="Step into yesterday"),
        img("But to hold it open, you'd need something called exotic matter, with negative energy. Nobody knows how to make enough of it. "
            "And nobody has ever seen a wormhole.", [B68], headline="Nobody has ever seen one"),
        card("And there's a catch that almost no film tells you. Even if you built one, you could never travel back to before the machine "
             "was switched on.", "Day one", "is as far back as you could go"),
        img("So no dinosaurs. No pyramids being built. If the first time machine is switched on next Tuesday, then next Tuesday is the earliest "
            "day anyone will ever visit.", [HOURGLASS], headline="No dinosaurs for you"),
        question("My second question. If that rule didn't exist, which moment in the past would you visit? Just to watch. Tell us in the comments.",
                 "Which moment in the past would you visit?"),

        img("Now suppose you do it anyway. You go back, and by accident you stop your grandparents from ever meeting. So you're never born. So who went "
            "back?", [CITY], chapter="The grandfather problem", headline="The grandfather problem"),
        img("Scientists have three ways out. The first says you simply can't do it. Whatever you try, something will go wrong. You'll slip. You'll miss the train. "
            "The past already includes your visit.", wiki=["Astronomical clock", "Prague astronomical clock"], headline="One: you always fail"),
        img("The second says you arrive in a different history. You change that world. But yours stays exactly as it was.", [HUDF],
            headline="Two: another history"),
        img("And the third is the simplest. Nature never lets you go. In nineteen ninety-two, Stephen Hawking proposed that the laws of physics always step "
            "in to prevent a time machine.", ["Binary Black Hole.jpg"], headline="Three: nature says no"),
        img("He joked that it keeps the universe safe for historians.", [PILLARS], headline="Safe for historians"),

        img("Hawking even ran an experiment. On the twenty-eighth of June, two thousand nine, he threw a party for time travellers, in Cambridge. There were balloons, "
            "champagne, and little snacks, all laid out and ready.", [FIREWORKS], chapter="The party", headline="The party"),
        card("Then he waited. And nobody came. Only the next day did he send out the invitations, so that only someone from the future "
             "could have known.", "0 guests", "at Hawking's party", "June 28, 2009"),
        img("Maybe that's proof. Or maybe they came, and were simply too polite to say so.", [BALLOON], headline="Or too polite?"),

        img("Now, as promised. The problem the movies never mention. Let's say your machine works. You press the button, and jump back "
            "exactly one day.", [LASER], chapter="Where is the Earth?", headline="One day back"),
        img("Where was the Earth yesterday? Not here. It's racing around the Sun at about thirty kilometers every second.", [EARTH],
            headline="Yesterday, Earth was elsewhere"),
        img("And the Sun is circling the galaxy, at more than two hundred kilometers every second, and it takes all its planets along.", ["ESO - Milky Way.jpg"],
            headline="The Sun is moving too"),
        card("Measured against the oldest light in the universe, we're all moving at about three hundred and seventy kilometers a second. In a single "
             "day, that's thirty-two million kilometers.", "32 million km", "how far you travel every day", "more than 80 trips to the Moon"),
        img("So unless your machine somehow stays tied to the Earth, you'd step out into black, empty space. Yesterday's Earth would be a small blue dot, "
            "millions of kilometers away.", [EARTHSET], headline="Stepping out into nothing"),
        img("Every time machine has to be a spaceship too.", [STARSHIP], headline="You'd need a spaceship, too"),

        img("So why would you never travel back in time? Because every door we've found is either closed, or opens only after it's built. "
            "Or leads to empty space.", [CATSEYE], chapter="The verdict", headline="The verdict"),
        img("But here's a comforting thought. You are travelling through time, right now. One second per second, with everyone you love coming along. "
            "And this moment is the past that someone in the future would give anything to visit.", [SUNSET], headline="You're in someone's past"),
        question("My last question. Which impossible question should we try to answer next? Tell us in the comments.",
                 "Which question should we try next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== THE END OF THE UNIVERSE
VIDEOS.append(dict(
    slug="never-outlive-the-universe", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Outlive the Universe",
    screen_title="Why You'd Never Outlive the Universe",
    subtitle="What you'd see if you could live forever",
    yt_title="Why You'd Never Outlive the Universe (Even If You Lived Forever)",
    intro=("Suppose you could never die. What would you watch happen? We jump forward through billions, trillions and googols of years: the "
           "sky that goes empty, the last star that ever shines, the age of black holes, and the three ways scientists think "
           "everything could end, including one that new data has put back on the table."),
    questions=["Would you want to live forever, if you had to watch it all end?",
               "Big freeze, big crunch or big rip: which ending would you choose?",
               "Which impossible question should we try to answer next?"],
    hashtags="#universe #space #cosmology #blackholes #science",
    tags=["end of the universe", "how will the universe end", "why you'd never outlive the universe", "heat death of the universe",
          "big crunch", "big rip", "last star in the universe", "black hole era", "hawking radiation", "dark energy", "desi dark energy",
          "far future", "what if you lived forever", "red dwarf"] + COMMON_TAGS,
    thumbnail={"files": [BH], "query": "black hole accretion disk", "white": "THE LAST", "accent": "LIGHT..",
               "astronaut": [0.14, 0.8], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Imagine you could never die. You'd watch the Sun go out. Then every star in the sky, one by one, until the very last one. "
              "And here's the unsettling part. After that, the universe has barely started.",
              [CATSEYE], "Cat's Eye Nebula", "If you could never die"),
        img(SUB_LINE + "Tonight, you're immortal. We're going to watch the universe all the way to its end. And stay until the last chapter, because "
            "new data may have changed how the story finishes.", [ISSMORN], subscribe=True),

        img("First, a surprise. The party is already winding down. The universe made most of its stars long ago.", [TARANTULA],
            chapter="The party is nearly over", headline="The party is nearly over"),
        card("Astronomers who measured it found that new stars are being born at about one thirtieth of the rate of the good old days, "
             "some eleven billion years ago.", "Down 97%", "the birth rate of stars", "compared with the peak"),
        img("If that decline continues, the universe may only ever make about five percent more stars than it has already. You were born "
            "late to the party, but while the lights are still on.", [ORION], headline="The lights are still on"),

        img("Now, jump. Five billion years. Our Sun runs low on fuel, and swells into a red giant. Mercury and Venus are swallowed. The Earth is, at the "
            "very least, burned to a crisp.", ["Artist’s impression of the red supergiant star Antares.jpg"], chapter="Five billion years",
            headline="5 billion years"),
        img("Then the Sun puffs away its outer layers, and shrinks to a glowing ember. A white dwarf, about the size of the Earth.",
            [RING], headline="A glowing ember"),
        img("You'd better have moved by then. Luckily, you have time.", [ROGUE], headline="Time to move"),
        img("Meanwhile, our neighbour Andromeda may be coming closer. For years, scientists were sure it would crash into the Milky Way. "
            "In twenty twenty-five, a new study made it a coin toss. About fifty-fifty, over the next ten billion years.", [ANTENNAE],
            headline="A 50-50 collision"),
        img("If it happens, don't worry. Stars are so far apart that almost none of them would hit each other. You'd just get a spectacular sky.",
            [MICE], headline="A spectacular sky"),
        question("My first question. If you could live forever, but you had to watch all of this happen, would you say yes? Tell us in the comments.",
                 "Would you want to live forever?", "Yes or no? Tell us in the comments."),

        img("Jump again. More than a hundred billion years. And now something truly eerie happens. The galaxies disappear.", [HUDF],
            chapter="The sky goes empty", headline="100 billion years"),
        img("They're not destroyed. Space keeps stretching, and carries them away, until their light can no longer reach you. One by one, "
            "they fade out.", [LENS], headline="They fade away"),
        img("All that's left is our own little group of galaxies, probably merged into one giant one. Outside it, nothing. Perfect "
            "black, in every direction.", [PERSEUS], headline="One island in the dark"),
        img("Now imagine an astronomer born in that age. She looks out and sees one galaxy, alone in an endless void. There's no sign that "
            "anything else ever existed. No clue that there was a Big Bang.", [BAOBAB], headline="No clue left"),
        img("She might be brilliant. She might do everything right. And she'd still get the wrong answer. Which makes you wonder. What clues "
            "have already vanished, that we'll never know about?", [STARGAZE], headline="What have we missed?"),

        img("Jump again. Not billions now. Trillions of years. All the bright stars are long gone. What's left are the small ones. Red dwarfs.",
            [REDDWARF], chapter="The last star", headline="Trillions of years"),
        img("They're dim, and they sip their fuel so slowly that the smallest can shine for about ten trillion years. Our nearest neighbour, Proxima Centauri, "
            "is one of them. It will still be burning when the Sun has been dead for trillions of years.", [PROXIMA], headline="The slow burners"),
        card("But even they run out. Around one hundred trillion years from now, the gas is used up, and the last stars go dark.",
             "100 trillion", "years until the last stars go out"),
        card("Let's put that on a human scale. If the whole age of stars were one long life of eighty years, then today the universe would be "
             "just four days old.", "4 days old", "the universe today", "if the age of stars were an 80-year life"),
        img("Think about that. Everything that ever happened. Every dinosaur, every empire, every song. It all fits in the first few days of "
            "a newborn's life.", [APOLLO17], headline="A newborn universe"),

        img("And then, one day, somewhere, the last star flickers out. And if you're still there, it's dark. But it's not over. Not even close.",
            [B68], chapter="The long dark", headline="It's not over"),
        img("What remains are the leftovers. White dwarfs, slowly cooling. Neutron stars. Frozen planets. And black holes.",
            [WDDEBRIS], headline="The leftovers"),
        img("Over unthinkable ages, near misses fling most of these dead stars out of their galaxies, into the dark. The galaxy itself "
            "evaporates.", [OMEGA], headline="Galaxies evaporate"),
        img("Once in a very long while, two dead stars collide, and there's a flash. A few seconds, or a few weeks, of light. Then it's dark again for "
            "longer than the universe has existed so far.", ["Artist's impression of a kilonova explosion.jpg"], headline="A flash in the dark"),

        img("And finally, only the black holes are left. Nothing can destroy a black hole. Or so we thought.", [BH],
            chapter="The age of black holes", headline="The age of black holes"),
        img("In the nineteen seventies, Stephen Hawking worked out that black holes must glow, ever so faintly. And as they glow, "
            "they shrink.", [M87], headline="Black holes leak"),
        card("A black hole as heavy as the Sun would need about ten to the power of sixty-seven years to vanish. That's a one with "
             "sixty-seven zeros behind it.", "1 + 67 zeros", "years, for a small black hole"),
        card("And the biggest ones? Around ten to the power of one hundred years. That number has a name. A googol.", "A googol",
             "years, for the biggest black holes", "a 1 with 100 zeros"),
        img("Right at the end, the last black hole doesn't fade quietly. In its final second, it explodes in a burst of light. Perhaps the last "
            "light the universe will ever make.", [SOMBRERO], headline="The last light"),
        img("And you, floating there, immortal? Not so fast. In twenty twenty-five, three scientists in the Netherlands calculated that this kind of slow evaporation "
            "may affect everything. Even the Moon. Even a human body.", [EARTHMOON], headline="Even you"),
        card("Their estimate for you is around ten to the power of ninety years. So no, you would not outlive the last black holes. "
             "Even an immortal body would slowly glow away into nothing.", "1 + 90 zeros", "years, until you evaporate", "a theoretical estimate, 2025"),

        img("After that, there's only a thin, cold mist of particles, drifting farther and farther apart. Nothing happens. And it goes on not "
            "happening, forever. This is called the Big Freeze.", [CMB], chapter="Three endings", headline="Ending one: the Big Freeze"),
        img("It's what most scientists expect. But it isn't the only ending. Everything depends on dark energy, the mysterious something that's "
            "pushing space apart.", [WEBBDEEP], headline="It depends on dark energy"),
        img("If it grew stronger, it could one day tear apart galaxies, then stars, then planets, and at last, atoms themselves. "
            "That's the Big Rip.", [ROSE], headline="Ending two: the Big Rip"),
        img("And if it weakened, and then reversed? Gravity would win. Space would stop growing, and fall back in. Everything would come back together, hotter and "
            "hotter, in one final blaze. The Big Crunch.", [CARINA], headline="Ending three: the Big Crunch"),
        question("Here's my second question. If you had to choose, which ending would you pick? Freeze, rip, or crunch? Tell us in the comments.",
                 "Freeze, rip, or crunch?"),

        img("Now, as promised. The new data. In Arizona, an instrument called DESI has been building the biggest three D map of the universe ever "
            "made. It now holds more than forty-seven million galaxies and quasars.", [TRAILS2], chapter="What changed",
            headline="47 million galaxies"),
        img("And it found a hint that dark energy may be getting weaker. It isn't proof. The signal has gone up and down as the data were rechecked. "
            "The full results are expected in twenty twenty-seven.", [LANI], headline="A hint, not proof"),
        card("One physicist at Cornell worked out what could follow, if the hint is real. In his model, the universe stops growing in about "
             "eleven billion years. And ends in a crunch, about twenty billion years from now.", "20 billion", "years left, in one new model"),
        img("If he's right, there would be no long dark. No googol years. No last star. The universe would be near the middle of its life right now. "
            "Middle-aged, just like some of us.", [HORSE], headline="Middle-aged?"),

        img("So why would you never outlive the universe? Because even if you never died, the thing you're made of would. You aren't separate from "
            "it. You're a piece of it.", [PILLARS], chapter="The verdict", headline="You're a piece of it"),
        img("But look at when you happen to live. Out of all those endless dark ages, you're here in the brief, bright moment when there are "
            "stars to look at. And someone to look at them with.", [SAIL], headline="The bright moment"),
        question("My last question. Which impossible question should we try to answer next? Tell us in the comments.",
                 "Which question should we try next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

if __name__ == "__main__":
    for v in VIDEOS:
        json.dump(v, open(f"longform/{v['slug']}.json", "w"), ensure_ascii=False, indent=1)
        words = sum(len(s["text"].split()) for s in v["segments"])
        files = [f for s in v["segments"] for f in s["visual"].get("files", [])]
        rep = sorted({f for f in files if files.count(f) > 1})
        print(v["slug"], len(v["segments"]), "segments", words, "words", f"~{words/140:.1f} min", "repeats:", rep)
