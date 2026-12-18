"""Three long videos for Jan 2027, built on what performed best: a hidden planet (our Planet Nine Short: 1,015 views,
95% watched), what space does to YOUR body (our 'cry in space' Short: 973 views) and asteroid danger (our best long
video so far). Run from the repo root: python3 tools/genlong5.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genlong import (img, card, question, title, end, SUB_LINE, COMMON_TAGS, MW, STARGAZE, ISSMORN, EARTH, SUN, CITY,
                     AURORA, THUNDER, DART, DIDY, DIMO, TWINTAIL, BENNU, CHICX, TUNG, METEORS, EROS)
from genlong3 import HUDF, APOLLO17, OUTRO
from genlong4 import CUPOLA, ISSDRAGON, EARTHSET, MOONRISE, ROGUE, TRAILS

NEPTUNE = "Neptune Full.jpg"
NEPTRITON = "Voyager 2 Neptune and Triton.jpg"
PLUTO = "Pluto in True Color - High-Res.png"
SEDNA = "Sedna mystery deepens as Hubble offers best look at farthest planetoid (artist's impression) (opo0414e).jpg"
KBO = "Artist’s Impression of a Kuiper Belt Object.jpg"
OORT = "Rubin Oort Cloud and Kuiper Belt Illustration (rubin-Oort-Cloud-and-Kuiper-Belt).jpg"
RUBIN = "Vera C Rubin Observatory in the Snow (IMG 0315-CC).jpg"
RUBINSKY = "Night sky through Rubin dome (rubin-Nightsky-through-dome).jpg"
ERIS = "Eris and Dysnomia (captured by the Hubble Space Telescope).jpg"
ARROKOTH = "Reworked composite image of Arrokoth.png"
NEWHOR = "New Horizons spacecraft model 1.png"
SOYUZLAND = "Expedition 64 Soyuz Landing (NHQ202104170149).jpg"
REENTRY = "ISS-46 Soyuz TMA-17M reentry.jpg"
MEAL = "Astronaut Jessica Watkins is pictured eating a meal.jpg"
VISOR = "NASA astronaut Jessica Meir’s reflection is captured in a spacesuit helmet visor (iss074e0336282).jpg"
SPACEWALK = "STS-116 spacewalk 1.jpg"
ISSFLY = "STS-135 final flyaround of ISS 1.jpg"
RADIO = "Green Bank Telescope NRAO (cropped).jpg"
MARS = "MarsSunset.jpg"

VIDEOS = []

# ============================================================== PLANET NINE
VIDEOS.append(dict(
    slug="never-find-planet-nine", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Find Planet Nine (Even If It's There)",
    screen_title="Why You'd Never Find Planet Nine",
    subtitle="The hidden planet at the edge of our solar system",
    yt_title="Is There a Hidden Planet in Our Solar System? (Why You'd Never Find It)",
    intro=("Something far beyond Neptune is pulling on the most distant objects in our solar system, and nobody can see it. "
           "Astronomers call it Planet Nine: a world maybe five to ten times heavier than Earth, hiding in the dark for ten thousand "
           "years at a time. We follow the clues, the hunt, and the strangest explanation of all. Stay to the end for the telescope "
           "that might finally find it."),
    questions=["Do you think Planet Nine is real?",
               "If it's found, what should we name it?",
               "Which mystery should we investigate next?"],
    hashtags="#planetnine #solarsystem #space #astronomy #mystery",
    tags=["planet nine", "planet 9", "hidden planet", "planet x", "kuiper belt", "sedna", "vera rubin observatory",
          "outer solar system", "space mystery", "why you'd never"] + COMMON_TAGS,
    thumbnail={"files": [ROGUE], "query": "rogue planet", "white": "HIDDEN", "accent": "PLANET?",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Somewhere far beyond Neptune, something big is moving through the dark. It's pulling on the farthest objects we know, "
              "bending their paths around the Sun. But when we point our telescopes at the sky, there's nothing there.", [ROGUE],
              "rogue planet", "Something in the dark"),
        img(SUB_LINE + "Today, we go hunting for a planet nobody has ever seen. So, let's go.", [ISSMORN], subscribe=True),
        img("Astronomers call it Planet Nine. And if it's real, it could be the biggest discovery in our solar system in almost two "
            "hundred years. Stay to the end, because there's a telescope switching on right now that might finally find it.",
            [NEPTUNE], headline="Planet Nine"),

        img("Hunting for hidden planets isn't new. In the eighteen forties, Uranus wasn't moving quite where it should. Something "
            "unseen was tugging on it.", [NEPTUNE], chapter="We've done this before", headline="A planet found with math"),
        card("Two mathematicians worked out where that something should be. In eighteen forty-six, astronomers looked there, and "
             "found Neptune, within about one degree of the prediction.", "1846", "Neptune found by math"),
        img("Then, in nineteen thirty, the hunt for another planet found Pluto. Today, Pluto is called a dwarf planet. But the idea "
            "of a ninth planet never went away.", [PLUTO], headline="Then came Pluto"),

        img("Beyond Neptune lies the Kuiper Belt: a huge ring of icy worlds, from tiny snowballs to dwarf planets like Pluto and Eris.",
            [KBO], chapter="The strange clues", headline="The Kuiper Belt"),
        img("And far beyond that, astronomers found something odd. A handful of icy objects on enormous, stretched-out orbits, "
            "swinging out hundreds of times farther from the Sun than Earth.", [SEDNA], headline="Distant, stretched orbits"),
        card("The most famous is Sedna. One trip around the Sun takes it more than ten thousand years.", "10,000+", "years for one Sedna orbit"),
        img("Here's the clue. These far-flung objects should point in random directions. Instead, many of their orbits seem to be "
            "bunched together, tilted the same way, like the hands of clocks all pointing at the same time.", [OORT],
            headline="Bunched together"),
        card("In twenty sixteen, astronomers Konstantin Batygin and Mike Brown calculated what could cause that: a hidden planet.",
             "2016", "Planet Nine is proposed"),
        question("Here's my first question for you. Do you think Planet Nine is real? Yes or no in the comments.",
                 "Is Planet Nine real?"),

        card("Their best estimate: a planet about five to ten times heavier than Earth, probably a small ice giant, like a mini Neptune.",
             "5–10×", "the mass of Earth", chapter="What it might be like"),
        card("It would orbit hundreds of times farther away than Earth. One year there could last ten thousand to twenty thousand of ours.",
             "10,000+", "Earth years per orbit"),
        img("From out there, the Sun would look like just a very bright star. The planet's surface, or clouds, would be colder than "
            "two hundred degrees below zero.", [TRAILS], headline="A Sun like a star"),
        img("Where did it come from? Maybe it formed near Jupiter and Saturn, and got flung outward when the young planets were "
            "shuffling around. Or maybe our Sun stole it from another star.", [ROGUE], headline="A stolen planet?"),

        img("So why haven't we just seen it? Because finding it is unbelievably hard. Planets don't make their own light. They only "
            "shine by reflecting sunlight.", [MW], chapter="Why you'd never see it", headline="It doesn't shine"),
        card("Out there, sunlight is more than ten thousand times weaker than here. And the reflected light has to travel all the way "
             "back to us.", "Very dim", "far fainter than Pluto"),
        img("On top of that, we don't know exactly where to look. The predicted area covers a huge patch of sky, and the planet "
            "barely moves from night to night.", [RUBINSKY], headline="A needle in the sky"),
        img("And part of its likely path crosses the Milky Way, where it would be lost among millions of stars.", [STARGAZE],
            headline="Lost among the stars"),

        img("Astronomers have already searched. A NASA telescope called WISE scanned the whole sky in infrared light, looking for "
            "the faint warmth of hidden worlds.", [RUBINSKY], chapter="Where it isn't", headline="Searching in infrared"),
        img("It found no Saturn-sized planet anywhere out to about ten thousand times Earth's distance from the Sun, and no "
            "Jupiter-sized one much farther than that. So if Planet Nine exists, it's smaller and colder.", [ERIS],
            headline="Not a giant"),
        img("Every search that comes up empty isn't a failure. It crosses off another patch of sky, and narrows down where it can "
            "still be hiding.", [STARGAZE], headline="Crossing off the sky"),
        card("In twenty twenty-five, one team combed through decades-old infrared images and flagged a possible faint candidate. "
             "It hasn't been confirmed, but the hunt is very much alive.", "2025", "a possible candidate"),
        img("Some astronomers even suggest a second, smaller hidden world, about Earth's size or smaller, tilting the outer Kuiper "
            "Belt. The outer solar system might hold more surprises than one planet.", [KBO], headline="More than one?"),
        img("Some scientists have an even stranger idea. What if Planet Nine isn't a planet at all?", [HUDF],
            chapter="The strangest idea", headline="Not a planet?"),
        card("In twenty nineteen, two physicists suggested it could be a tiny black hole, with five to ten times Earth's mass, but "
             "no bigger than a grapefruit.", "Grapefruit", "a black hole that size?"),
        img("It wouldn't reflect light at all. We'd only notice it by its pull, or by the occasional flash when it swallowed a passing "
            "comet. It's a long shot, but it can't be ruled out yet.", [ROGUE], headline="Invisible"),

        img("And some astronomers doubt there's anything there at all. They think the bunching of those orbits could be a fluke, "
            "caused by where our telescopes happened to look.", [KBO], chapter="Or nothing at all?", headline="A fluke?"),
        img("That's what makes it such a fascinating mystery. Smart scientists, looking at the same evidence, disagree.", [SEDNA],
            headline="The debate"),
        question("Second question. If Planet Nine is found, what should we name it? Give us your best name in the comments.",
                 "What should we name it?"),

        img("So how will we know? Meet the Vera C. Rubin Observatory, high in the mountains of Chile.", [RUBIN],
            chapter="The telescope that could find it", headline="The Rubin Observatory"),
        img("It has the largest digital camera ever built for astronomy, and it photographs the whole southern sky every few nights, "
            "over and over, for ten years.", [RUBINSKY], headline="The whole sky, again and again"),
        img("That's exactly what you need to catch a faint, slow-moving world. If Planet Nine is out there and bright enough, Rubin "
            "has a real chance of spotting it within the next few years.", [OORT], headline="A real chance"),

        img("Imagine the day it's found. A real planet, not a dwarf, the first since Neptune in eighteen forty-six.", [NEPTRITON],
            chapter="If we find it", headline="The first in 180 years"),
        img("Space agencies would start planning a mission right away. But with today's rockets, a probe could take decades to "
            "get there. New Horizons took nine and a half years just to reach Pluto.", [NEWHOR], headline="Decades to get there"),
        img("And it would tell us how our solar system was built: which planets moved, which ones got thrown out, and whether our "
            "Sun once traded planets with a neighbouring star.", [OORT], headline="How our solar system was built"),
        img("So why would you never find Planet Nine? Because it's farther away, darker, and slower than anything we've ever discovered "
            "in our solar system. It might be a planet, a black hole, or nothing at all.", [ROGUE], chapter="The verdict",
            headline="The verdict"),
        img("But you might live to see the day someone does. And if they do, school textbooks will change again: one more planet, "
            "hiding in the dark the whole time.", [NEPTRITON], headline="One more planet?"),
        question("My last question. Which space mystery should we investigate next? Tell us in the comments.",
                 "Which mystery next?"),
        end(OUTRO, [MW], "Milky Way night sky"),
    ]))

# ============================================================== A YEAR IN SPACE
VIDEOS.append(dict(
    slug="never-stay-same-in-space", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Come Back the Same After a Year in Space",
    screen_title="Why You'd Never Come Back the Same",
    subtitle="What a year in orbit does to the human body",
    yt_title="What Happens to Your Body After a Year in Space? (Why You'd Never Be the Same)",
    intro=("You'd grow taller, your face would puff up, your eyes could change shape, and you'd see flashes of light with your eyes "
           "closed. We follow one year in orbit, from launch to the moment you're carried out of the capsule, to see what space really "
           "does to a human body. Stay to the end for what happened to the astronaut whose twin stayed on Earth."),
    questions=["Would you spend a year in space?",
               "Which change would scare you the most?",
               "What should we explore next?"],
    hashtags="#astronaut #space #iss #science #nasa",
    tags=["year in space", "what happens to your body in space", "scott kelly", "twins study", "astronaut life",
          "international space station", "effects of spaceflight", "muscle loss in space", "space radiation",
          "why you'd never"] + COMMON_TAGS,
    thumbnail={"files": [CUPOLA], "query": "ISS cupola astronaut", "white": "1 YEAR", "accent": "IN SPACE..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("Imagine spending a whole year in space. When you come home, you're taller, your heart has changed shape, your eyes see "
              "differently, and you can't stand up on your own. What happened to you up there?", [CUPOLA],
              "ISS cupola", "One year in orbit"),
        img(SUB_LINE + "Today, you're going to live in space for a year. So, let's go.", [ISSMORN], subscribe=True),
        img("This isn't science fiction. Astronauts really do it. And stay to the end, because NASA ran a unique experiment: one "
            "astronaut went to space for almost a year, while his identical twin brother stayed on Earth.", [ISSFLY],
            headline="A real experiment"),

        img("Day one. The engines cut off, and suddenly, everything floats. Your pen, your hair, your stomach.", [ISSDRAGON],
            chapter="The first days", headline="Everything floats"),
        img("Your inner ear, which tells you which way is up, panics. Many astronauts feel sick for the first few days. They call it "
            "space adaptation syndrome.", [CUPOLA], headline="Space sickness"),
        img("Then something strange happens to your face. Without gravity pulling your blood and fluids down, they drift up toward "
            "your head.", [VISOR], headline="Fluids float up"),
        card("Your face gets puffy, your legs get thin. Astronauts have a name for it: puffy face, bird legs.", "Puffy face", "bird legs"),
        img("Your nose feels blocked, like a cold that never ends. Food tastes bland, so many astronauts start loving hot sauce.",
            [MEAL], headline="Food tastes bland"),

        card("Within weeks, you get taller. With no gravity squeezing your spine, the discs between your bones stretch. You can grow up "
             "to about three percent, around five centimeters.", "+5 cm", "taller in orbit", chapter="Your body changes"),
        card("Your muscles start shrinking, because they don't have to hold you up. And your bones lose about one percent of their "
             "strength every month.", "~1%", "bone loss per month"),
        img("So astronauts exercise about two hours every day, strapped to a treadmill with bungee cords, and lifting weights on a "
            "special vacuum machine. Even then, they lose some.", [CUPOLA], headline="Two hours a day"),
        img("Even your heart changes. It doesn't have to pump blood uphill anymore, so it becomes rounder in shape.", [ISSMORN],
            headline="A rounder heart"),
        question("First question for you. Would you spend a whole year in space? Yes or no in the comments.",
                 "Would you spend a year in space?"),

        img("Now, your eyes. On long missions, the extra fluid in your head can press on the back of your eyeballs, and slightly "
            "flatten them.", [VISOR], chapter="Eyes, flashes and tears", headline="Changing eyes"),
        img("Many astronauts on long trips bring glasses with different strengths, because their vision changes in orbit. NASA is "
            "still working out how to prevent it before anyone goes to Mars.", [MARS], headline="A problem for Mars"),
        img("And when you close your eyes to sleep, you might see flashes of light. Those are cosmic rays: particles from deep space "
            "shooting straight through your eye.", [AURORA], headline="Flashes in the dark"),
        img("If you cry, your tears won't fall. They gather into a wobbly ball of water on your eye, and they sting.", [CUPOLA],
            headline="Tears that won't fall"),

        img("Daily life gets strange too. There's no shower. You wash your hair with a bubble of water and a shampoo that doesn't "
            "need rinsing.", [CUPOLA], chapter="Everyday life up there", headline="No shower"),
        img("Bread is banned, because crumbs float into equipment. Tortillas are the favourite. Drinks come in pouches with straws.",
            [MEAL], headline="No crumbs"),
        img("The toilet uses fans to pull everything away, like a gentle vacuum cleaner. And the station recycles about ninety-eight "
            "percent of its water, including sweat and urine, back into clean drinking water.", [ISSFLY], headline="Recycled water"),
        img("When astronauts come back inside after a spacewalk, their suits carry a strange smell. They describe it as seared steak, "
            "or hot metal.", [SPACEWALK], headline="The smell of space"),
        img("And then there's the view. Many astronauts describe a deep change in how they see our planet: one thin, fragile blue "
            "line of air, with no borders visible from above. It's called the overview effect.", [APOLLO17],
            headline="The overview effect"),
        img("But the loneliness is real too. You're far from family for months, with the same few people, in a space the size of a "
            "large house. Astronauts are trained to handle it, and they get regular video calls home.", [EARTHSET],
            headline="Far from home"),
        card("Every day in orbit, you absorb far more radiation than on the ground. Over a year, it adds up to dozens of times what "
             "you'd normally get on Earth.", "Dozens ×", "more radiation", chapter="Invisible dangers"),
        img("Earth's magnetic field still protects the station a lot. Out past the Moon, on the way to Mars, there's much less "
            "protection.", [AURORA], headline="Earth's shield helps"),
        img("Your immune system also gets confused. Some astronauts have had old, sleeping viruses, like the ones that cause cold "
            "sores, wake up again in space.", [ISSFLY], headline="A confused immune system"),
        img("And sleep is hard. You'll see about sixteen sunrises every day. Astronauts sleep in small booths, zipped into sleeping "
            "bags tied to the wall so they don't float around.", [MOONRISE], headline="Sixteen sunrises a day"),

        card("In twenty fifteen, NASA astronaut Scott Kelly launched for a mission of three hundred and forty days. His identical twin, "
             "Mark Kelly, a former astronaut, stayed on Earth.", "340 days", "Scott Kelly in space", chapter="The twin experiment"),
        img("Scientists compared the two brothers before, during and after the mission: their blood, their genes, their memory, "
            "even the bacteria in their guts.", [EARTH], headline="Comparing twins"),
        img("Some of the results were surprising. The protective caps on the ends of Scott's chromosomes, called telomeres, got "
            "longer in space. Then, back on Earth, many of them shortened again.", [ISSMORN], headline="Strange genetic changes"),
        img("Most of the changes faded within months of coming home. A few lingered. The study showed the body can mostly bounce "
            "back from a year, but not without a cost.", [EARTHSET], headline="Mostly back to normal"),
        question("Second question. Which change would scare you the most: your eyes, your bones, or the radiation? Tell us in the "
                 "comments.", "Which change scares you most?"),

        img("And then comes the trip home. You strap into the capsule, fall through the atmosphere wrapped in fire, and hit the "
            "ground with a jolt.", [REENTRY], chapter="Coming home", headline="Falling home"),
        img("After a year, gravity feels crushing. Your arms feel like lead, the room spins, and standing up can make you dizzy or "
            "sick.", [SOYUZLAND], headline="Gravity is back"),
        img("That's why astronauts are often lifted out of the capsule and helped into chairs. Walking normally can take days. "
            "Rebuilding bone can take years.", [SOYUZLAND], headline="Carried out"),
        card("The record for the longest single spaceflight is held by cosmonaut Valeri Polyakov: four hundred and thirty-seven days, "
             "in the nineteen nineties.", "437 days", "the longest stay"),

        img("So why would you never come back the same after a year in space? Because every part of you adapts to a world without "
            "weight, and then has to learn gravity all over again.", [ISSFLY], chapter="The verdict", headline="The verdict"),
        img("A trip to Mars and back could take more than two years. Everything we learn from these astronauts is how we'll keep "
            "the first Mars explorers alive.", [MARS], headline="The road to Mars"),
        question("My last question. What should we explore next? Tell us in the comments.", "What should we explore next?"),
        end(OUTRO, [APOLLO17], "Earth from space"),
    ]))

# ============================================================== APOPHIS
VIDEOS.append(dict(
    slug="never-want-apophis-to-hit", series="Why You'd Never", kicker="WHY YOU'D NEVER...",
    title="Why You'd Never Want Apophis to Hit Earth",
    screen_title="Why You'd Never Want Apophis to Hit Earth",
    subtitle="The asteroid that will skim past Earth on Friday, April 13, 2029",
    yt_title="The Asteroid Coming Closer Than Our Satellites in 2029 (Apophis)",
    intro=("On Friday, April 13, 2029, a 340-meter asteroid called Apophis will pass closer to Earth than some of our satellites, "
           "bright enough to see without a telescope. Once, it was the most dangerous asteroid ever found. We follow its story, what "
           "would happen if it hit, and how we'd stop one. Stay to the end to find out where you'll be able to see it."),
    questions=["Did you know an asteroid is coming this close in 2029?",
               "If we could stop it, would you trust a spacecraft to push it away?",
               "Which space danger should we look at next?"],
    hashtags="#apophis #asteroid #space #nasa #planetarydefense",
    tags=["apophis", "asteroid apophis", "apophis 2029", "asteroid close approach", "asteroid impact", "planetary defense",
          "dart mission", "osiris-apex", "near earth asteroid", "why you'd never"] + COMMON_TAGS,
    thumbnail={"files": [BENNU], "query": "asteroid", "white": "APRIL 13", "accent": "2029..",
               "astronaut": [0.82, 0.74], "focus": [0.5, 0.5], "zoom": 1.0, "astronaut_size": 64},
    segments=[
        title("On Friday, April the thirteenth, twenty twenty-nine, a mountain-sized rock will fly past Earth, closer than the "
              "satellites that beam TV to your home. You'll be able to see it with your own eyes. And for a while, scientists thought "
              "it might hit us.", [BENNU], "asteroid", "Friday the 13th"),
        img(SUB_LINE + "Today, we meet the asteroid called Apophis. So, let's go.", [ISSMORN], subscribe=True),
        img("Stay to the end, because I'll tell you exactly where on Earth you'll be able to see it.", [METEORS],
            headline="Where to watch"),

        card("Apophis was discovered in June twenty oh four, by astronomers at Kitt Peak, in Arizona.", "2004",
             "Apophis is discovered", chapter="The most dangerous asteroid"),
        img("It's about three hundred and forty meters across. Taller than the Eiffel Tower, if you stood it on end.", [EROS],
            headline="340 meters wide"),
        card("In December twenty oh four, the calculations came in: a two point seven percent chance of hitting Earth in twenty "
             "twenty-nine. No asteroid this big had ever scored that high.", "2.7%", "chance of impact in 2029"),
        img("It was named after Apophis, the ancient Egyptian serpent of chaos and darkness.", [TRAILS], headline="The god of chaos"),
        img("Then, as more observations came in, the danger shrank, and the twenty twenty-nine impact was ruled out. But a small "
            "chance remained for later visits.", [RADIO], headline="Ruled out... for 2029"),
        img("Then came a twist. In twenty twenty, astronomers noticed Apophis was drifting from its predicted path, by about a "
            "hundred and seventy meters a year.", [EROS], chapter="Pushed by sunlight", headline="A tiny drift"),
        img("The cause: sunlight. Apophis soaks up heat on its daytime side, and gives it off as it turns. That warmth acts like a "
            "very weak rocket engine. It's called the Yarkovsky effect.", [SUN], headline="The Yarkovsky effect"),
        img("A drift that small sounds harmless. But over decades, it can decide whether an asteroid hits or misses. For a while, it "
            "kept a small chance of impact in twenty sixty-eight alive.", [BENNU], headline="Small pushes, big effects"),
        img("Only precise radar measurements in twenty twenty-one finally settled it: Apophis is safe for at least a century.",
            [RADIO], headline="Settled by radar"),
        question("First question. Did you know an asteroid is coming this close in twenty twenty-nine? Yes or no in the comments.",
                 "Did you know about Apophis?"),

        card("It will pass about thirty-two thousand kilometers above Earth's surface.", "~32,000 km", "from Earth's surface",
             chapter="Closer than our satellites"),
        img("That's closer than the satellites in geostationary orbit, the ones that carry weather data and TV, which sit about "
            "thirty-six thousand kilometers up.", [THUNDER], headline="Inside the satellite ring"),
        img("And it'll be bright: a moving point of light, visible without a telescope from dark places. It's extremely rare for an "
            "asteroid this big to come this close.", [METEORS], headline="Visible to the naked eye"),
        img("Earth's gravity will tug on it as it passes. It may change its spin, shake its surface, and even trigger tiny "
            "landslides.", [EROS], headline="Earth shakes it up"),

        img("A space rock doesn't need to be big to hurt us. On February fifteenth, twenty thirteen, a rock about twenty meters wide "
            "exploded over the Russian city of Chelyabinsk. Nobody had seen it coming.", [METEORS], chapter="The ones we miss",
            headline="Chelyabinsk"),
        card("The blast shattered windows across the city. About fifteen hundred people were injured, mostly by flying glass.",
             "~1,500", "people injured"),
        img("In nineteen oh eight, a bigger object exploded over Tunguska, in Siberia, and flattened about eighty million trees over "
            "two thousand square kilometers.", [TUNG], headline="Tunguska"),
        img("That's why astronomers keep watch. Telescopes have now found tens of thousands of near-Earth asteroids, including almost "
            "all the giant ones big enough to end civilization.", [RADIO], headline="Keeping watch"),
        img("But many of the medium-sized ones, big enough to wipe out a city, are still unfound. NASA is building a new space "
            "telescope, NEO Surveyor, to hunt for them in infrared light.", [RUBINSKY], headline="Still hunting"),
        img("So what if it did hit? Apophis wouldn't end the world. But it would destroy a region.", [CHICX],
            chapter="If it hit", headline="Not the end of the world"),
        card("An impact would release energy equal to more than a thousand megatons of TNT. Tens of thousands of times the bomb that "
             "destroyed Hiroshima.", "1,000+", "megatons of energy"),
        img("Hitting land, it would carve a crater several kilometers wide, and flatten everything for many kilometers around.", [TUNG],
            headline="A city-sized blast"),
        img("Hitting the ocean, it could cause tsunamis that reach faraway coasts. That's why scientists track every asteroid like "
            "this one.", [THUNDER], headline="Or a tsunami"),

        img("If we ever found one heading our way, could we stop it? In twenty twenty-two, NASA tested it.", [DART],
            chapter="How we'd stop one", headline="Can we stop one?"),
        img("The DART spacecraft flew straight into a small asteroid moon called Dimorphos, at about twenty-two thousand kilometers "
            "an hour.", [DIDY], headline="DART hits Dimorphos"),
        card("It worked. The crash shortened Dimorphos's orbit by thirty-two minutes, far more than expected.", "32 min",
             "orbit changed"),
        img("For an asteroid like Apophis, we'd need years of warning, so a small push could make it miss by thousands of "
            "kilometers.", [TWINTAIL], headline="Years of warning"),
        question("Second question. If an asteroid was coming, would you trust a spacecraft to push it away? Tell us in the comments.",
                 "Would you trust it?"),

        img("For Apophis, scientists aren't trying to stop it. They want to study it up close.", [BENNU],
            chapter="Meeting Apophis", headline="A visit, not a fight"),
        img("NASA's OSIRIS-APEX spacecraft, the same one that brought back pieces of asteroid Bennu, is on its way to meet Apophis "
            "right after the flyby.", [BENNU], headline="OSIRIS-APEX"),
        img("Europe is planning its own mission, called Ramses, to watch the flyby. Together they'll show how Earth's gravity "
            "changes an asteroid in real time.", [DIMO], headline="Ramses"),

        img("And where can you see it? On the evening of April the thirteenth, twenty twenty-nine, it will be visible from Europe, "
            "Africa and western Asia, moving across the sky over a few hours.", [METEORS], chapter="Where to watch",
            headline="Europe, Africa, western Asia"),
        img("It will look like a slowly moving star. No telescope needed, just a dark sky.", [STARGAZE], headline="Look up"),

        img("So why would you never want Apophis to hit Earth? Because a single rock, only a few hundred meters wide, would carry "
            "the energy of thousands of nuclear bombs.", [CHICX], chapter="The verdict", headline="The verdict"),
        img("But this time, it won't. Instead, it gives us a once-in-thousands-of-years show, and a free lesson in how to protect our "
            "planet.", [APOLLO17], headline="A free lesson"),
        question("My last question. Which space danger should we look at next? Tell us in the comments.",
                 "Which danger next?"),
        end(OUTRO, [APOLLO17], "Earth from space"),
    ]))

if __name__ == "__main__":
    for v in VIDEOS:
        json.dump(v, open(f"longform/{v['slug']}.json", "w"), ensure_ascii=False, indent=1)
        words = sum(len(s["text"].split()) for s in v["segments"])
        print(v["slug"], len(v["segments"]), "segments", words, "words", f"~{words/140:.1f} min")
