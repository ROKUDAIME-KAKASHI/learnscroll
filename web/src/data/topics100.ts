export interface Topic100Item {
  id: string;
  name: string;
  category: string;
  hook: string;
}

export const TOPICS_100: Topic100Item[] = [
  // 1. Cars & Engineering
  {
    id: 'cars-01',
    name: 'Why F1 Tires Have No Tread',
    category: 'Cars & Engineering',
    hook: 'Your street tires have deep grooves, yet the fastest race cars on Earth run completely bald rubber.',
  },
  {
    id: 'cars-02',
    name: 'How Crumple Zones Save Lives',
    category: 'Cars & Engineering',
    hook: 'Modern cars fold like a soda can in a crash on purpose—and that fragility is what keeps you alive.',
  },
  {
    id: 'cars-03',
    name: 'Why Turbochargers Use Exhaust Gas',
    category: 'Cars & Engineering',
    hook: 'A turbocharger turns hot, wasted exhaust smoke into free extra horsepower.',
  },
  {
    id: 'cars-04',
    name: 'How a Differential Lets Wheels Spin at Different Speeds',
    category: 'Cars & Engineering',
    hook: 'Every time you turn a corner, your outside wheels travel farther than your inside wheels.',
  },
  {
    id: 'cars-05',
    name: 'Why Electric Cars Have Instant Torque',
    category: 'Cars & Engineering',
    hook: 'A gas engine has to rev up to peak power, while an electric motor delivers full twist at zero RPM.',
  },
  {
    id: 'cars-06',
    name: 'How ABS Prevents Skidding',
    category: 'Cars & Engineering',
    hook: 'Slamming the brakes in an emergency actually locks your wheels and makes you slide farther.',
  },
  {
    id: 'cars-07',
    name: 'Why Formula 1 Cars Could Drive Upside Down',
    category: 'Cars & Engineering',
    hook: 'At highway-plus speeds, an F1 car pushes down on the road harder than its own weight.',
  },
  {
    id: 'cars-08',
    name: "Why Car Windshields Don't Shatter into Shards",
    category: 'Cars & Engineering',
    hook: 'Side windows explode into tiny cubes, while your windshield stays intact even after a heavy impact.',
  },
  {
    id: 'cars-09',
    name: 'How Regenerative Braking Recharges Batteries',
    category: 'Cars & Engineering',
    hook: 'Every time an EV slows down, its motor flips roles and becomes a power generator.',
  },
  {
    id: 'cars-10',
    name: 'Why Aerodynamics Beats Raw Horsepower at High Speed',
    category: 'Cars & Engineering',
    hook: 'Doubling your speed requires roughly eight times more power just to push air out of the way.',
  },

  // 2. Space & Astronomy
  {
    id: 'space-01',
    name: 'Why Astronauts Float (Free Fall, Not Zero Gravity)',
    category: 'Space & Astronomy',
    hook: 'Gravity on the International Space Station is almost 90% as strong as it is on your living room floor.',
  },
  {
    id: 'space-02',
    name: 'Why Venus Is Hotter Than Mercury',
    category: 'Space & Astronomy',
    hook: 'Mercury sits closest to the Sun, yet the hottest planet in our solar system is the second rock out.',
  },
  {
    id: 'space-03',
    name: "How GPS Satellites Need Einstein's Relativity",
    category: 'Space & Astronomy',
    hook: 'Without Einstein’s relativity corrections, your phone’s GPS would drift off by kilometers every single day.',
  },
  {
    id: 'space-04',
    name: 'Why a Day on Venus Is Longer Than Its Year',
    category: 'Space & Astronomy',
    hook: 'On Venus, you would celebrate a new year before the Sun finishes rising and setting once.',
  },
  {
    id: 'space-05',
    name: 'What Happens at a Black Hole Event Horizon',
    category: 'Space & Astronomy',
    hook: 'Cross a black hole’s point of no return, and even light cannot travel fast enough to escape.',
  },
  {
    id: 'space-06',
    name: 'Why Stars Twinkle (Atmosphere, Not Stars)',
    category: 'Space & Astronomy',
    hook: 'Stars shine with a steady beam—it is Earth’s turbulent air that makes them flicker.',
  },
  {
    id: 'space-07',
    name: 'How Voyager 1 Still Talks from Interstellar Space',
    category: 'Space & Astronomy',
    hook: 'More than 24 billion kilometers away, a 1970s probe still whispers home on less power than a fridge bulb.',
  },
  {
    id: 'space-08',
    name: 'Why Space Is Silent',
    category: 'Space & Astronomy',
    hook: 'If a massive star exploded right next to your spacecraft, you would not hear a single sound.',
  },
  {
    id: 'space-09',
    name: 'Why Mars Sunsets Are Blue',
    category: 'Space & Astronomy',
    hook: 'Earth gives us red sunsets and blue skies—Mars flips the palette completely upside down.',
  },
  {
    id: 'space-10',
    name: 'How JWST Sees Back in Time',
    category: 'Space & Astronomy',
    hook: 'Every telescope is a time machine, and the James Webb Space Telescope peers over 13 billion years into the past.',
  },

  // 3. Tech & AI
  {
    id: 'tech-01',
    name: 'How Large Language Models Predict the Next Token',
    category: 'Tech & AI',
    hook: 'Chatbots feel like they reason from scratch, yet every word starts as a probability guess for the next token.',
  },
  {
    id: 'tech-02',
    name: 'Why Public-Key Encryption Lets Strangers Talk Safely',
    category: 'Tech & AI',
    hook: 'You can lock a message in public with a key anyone can see, and only one secret key can open it.',
  },
  {
    id: 'tech-03',
    name: 'How GPUs Outperform CPUs for AI Training',
    category: 'Tech & AI',
    hook: 'A CPU is a genius professor solving one hard problem; a GPU is an army of thousands doing simple math at once.',
  },
  {
    id: 'tech-04',
    name: 'Why SSDs Are Faster Than Spinning Hard Drives',
    category: 'Tech & AI',
    hook: 'Hard drives rely on a mechanical arm chasing spinning platters, while SSDs trap electrons in silicon cells.',
  },
  {
    id: 'tech-05',
    name: 'How Noise-Canceling Headphones Erase Sound',
    category: 'Tech & AI',
    hook: 'Your headphones quiet an airplane cabin by playing an exact upside-down copy of the engine noise.',
  },
  {
    id: 'tech-06',
    name: 'What Happens in the Milliseconds After You Press Enter on a URL',
    category: 'Tech & AI',
    hook: 'Typing a web address triggers a global relay race across DNS servers, fiber cables, and TLS handshakes.',
  },
  {
    id: 'tech-07',
    name: 'Why JPEG Compression Shrinks Photos Without Ruining Them',
    category: 'Tech & AI',
    hook: 'JPEG throws away color details your human eyes barely notice while keeping brightness sharp.',
  },
  {
    id: 'tech-08',
    name: 'How GPS Trilateration Pinpoints You with Four Satellites',
    category: 'Tech & AI',
    hook: 'Your phone never sends a signal to GPS satellites—it only listens to their atomic clock timestamps.',
  },
  {
    id: 'tech-09',
    name: 'Why Quantum Computers Use Qubits Instead of Bits',
    category: 'Tech & AI',
    hook: 'Classical bits are stuck as zero or one, while qubits exploit superposition and interference to search faster.',
  },
  {
    id: 'tech-10',
    name: 'How Recommendation Algorithms Map Your Taste in Embeddings',
    category: 'Tech & AI',
    hook: 'Streaming apps turn every song, video, and click into coordinates inside a massive geometry of taste.',
  },

  // 4. Math & Logic
  {
    id: 'math-01',
    name: 'The Birthday Paradox Explained',
    category: 'Math & Logic',
    hook: 'Put just 23 strangers in a room and there is already a better-than-50% chance two share a birthday.',
  },
  {
    id: 'math-02',
    name: 'Why Switching Doors Wins in the Monty Hall Problem',
    category: 'Math & Logic',
    hook: 'Changing your guess on a game show doubles your odds of winning—even when both remaining doors look 50/50.',
  },
  {
    id: 'math-03',
    name: "How Bayes' Theorem Updates Your Beliefs",
    category: 'Math & Logic',
    hook: 'A 99% accurate medical test can still be wrong most of the time if the condition is rare enough.',
  },
  {
    id: 'math-04',
    name: 'Why Exponential Growth Tricks Human Intuition',
    category: 'Math & Logic',
    hook: 'Fold a sheet of paper 42 times in theory, and its thickness reaches all the way to the Moon.',
  },
  {
    id: 'math-05',
    name: 'How Survivorship Bias Distorts Data',
    category: 'Math & Logic',
    hook: 'Bullet holes on returning bombers showed engineers where NOT to add armor.',
  },
  {
    id: 'math-06',
    name: 'Why Some Infinities Are Bigger Than Others',
    category: 'Math & Logic',
    hook: 'You can count all whole numbers forever, yet real numbers between zero and one still outnumber them.',
  },
  {
    id: 'math-07',
    name: 'How the Pigeonhole Principle Proves Impossible Things',
    category: 'Math & Logic',
    hook: 'If you have more pigeons than holes, at least one hole must hold two birds—a rule that breaks lossless compression.',
  },
  {
    id: 'math-08',
    name: "Why Simpson's Paradox Reverses Trends",
    category: 'Math & Logic',
    hook: 'A treatment can look worse in combined data even when it wins in every single subgroup.',
  },
  {
    id: 'math-09',
    name: 'How Game Theory Explains the Prisoner’s Dilemma',
    category: 'Math & Logic',
    hook: 'Two rational players acting in pure self-interest often end up worse off than if they cooperated.',
  },
  {
    id: 'math-10',
    name: 'Why the Normal Distribution Appears Everywhere',
    category: 'Math & Logic',
    hook: 'Add up enough independent random factors—from heights to test errors—and the bell curve emerges automatically.',
  },

  // 5. History & Civilizations
  {
    id: 'hist-01',
    name: 'How Roman Concrete Outlasts Modern Steel-Reinforced Concrete',
    category: 'History & Civilizations',
    hook: 'Roman harbor piers have survived 2,000 years of crashing seawater while modern concrete cracks in decades.',
  },
  {
    id: 'hist-02',
    name: 'Why the Printing Press Triggered an Information Explosion',
    category: 'History & Civilizations',
    hook: 'Movable metal type slashed the cost of books and turned local ideas into continent-wide movements.',
  },
  {
    id: 'hist-03',
    name: 'How Polynesians Navigated the Pacific Without Instruments',
    category: 'History & Civilizations',
    hook: 'Master wayfinders read ocean swells, star paths, and seabirds to cross thousands of miles of open water.',
  },
  {
    id: 'hist-04',
    name: 'Why Bronze Age Civilizations Collapsed Almost Together',
    category: 'History & Civilizations',
    hook: 'Around 1177 BCE, interconnected empires across the Mediterranean fell like dominoes in one generation.',
  },
  {
    id: 'hist-05',
    name: 'How the Antikythera Mechanism Predicted Eclipses',
    category: 'History & Civilizations',
    hook: 'Two thousand years ago, Greek engineers built a bronze gear computer to track the Moon and Olympic cycles.',
  },
  {
    id: 'hist-06',
    name: 'Why the Silk Road Was a Network, Not a Single Road',
    category: 'History & Civilizations',
    hook: 'Silk, spices, paper, gunpowder, and ideas passed through relay chains of oasis towns across Eurasia.',
  },
  {
    id: 'hist-07',
    name: 'How Ancient Aqueducts Used Gravity Alone for Miles',
    category: 'History & Civilizations',
    hook: 'Roman surveyors dropped water channels by just centimeters per hundred meters to keep cities supplied.',
  },
  {
    id: 'hist-08',
    name: 'Why the Spice Trade Rewrote World Maps',
    category: 'History & Civilizations',
    hook: 'Nutmeg and black pepper were once worth enough to fund ocean voyages that reshaped global empires.',
  },
  {
    id: 'hist-09',
    name: 'How the Rosetta Stone Unlocked Egyptian Hieroglyphs',
    category: 'History & Civilizations',
    hook: 'One carved decree written in three scripts let scholars crack a dead language after fourteen centuries.',
  },
  {
    id: 'hist-10',
    name: 'Why Standard Time Zones Were Invented for Trains',
    category: 'History & Civilizations',
    hook: 'Before railways, every town set its clock by local noon—making train schedules a recipe for collisions.',
  },

  // 6. Art & Architecture
  {
    id: 'art-01',
    name: 'How Flying Buttresses Let Gothic Cathedrals Touch the Sky',
    category: 'Art & Architecture',
    hook: 'Medieval builders moved stone supports outside the walls so stained glass could replace solid rock.',
  },
  {
    id: 'art-02',
    name: 'Why Brunelleschi’s Florence Dome Needed No Wooden Scaffolding',
    category: 'Art & Architecture',
    hook: 'A herringbone brick pattern locked each ring in place as the world’s largest masonry dome rose.',
  },
  {
    id: 'art-03',
    name: 'How Linear Perspective Changed Painting Forever',
    category: 'Art & Architecture',
    hook: 'Renaissance artists turned flat wooden panels into mathematical windows with a single vanishing point.',
  },
  {
    id: 'art-04',
    name: 'Why Ultramarine Blue Was Once More Expensive Than Gold',
    category: 'Art & Architecture',
    hook: 'Crushed lapis lazuli traveled from Afghanistan to Italy, reserved only for the most sacred figures in paintings.',
  },
  {
    id: 'art-05',
    name: 'How Tuned Mass Dampers Keep Skyscrapers From Swaying',
    category: 'Art & Architecture',
    hook: 'A giant steel pendulum suspended near the top of a tower swings opposite the wind to keep people calm.',
  },
  {
    id: 'art-06',
    name: 'Why the Parthenon Has Almost No Straight Lines',
    category: 'Art & Architecture',
    hook: 'Greek architects curved columns and floors slightly so the temple would look perfectly straight to the eye.',
  },
  {
    id: 'art-07',
    name: 'How Chiaroscuro Creates Drama with Light and Shadow',
    category: 'Art & Architecture',
    hook: 'Caravaggio plunged backgrounds into deep darkness so lit faces leap off the canvas like a spotlight.',
  },
  {
    id: 'art-08',
    name: 'Why Geodesic Domes Are Stronger as They Get Larger',
    category: 'Art & Architecture',
    hook: 'Triangles distribute weight across the entire shell, enclosing maximum space with minimal material.',
  },
  {
    id: 'art-09',
    name: 'How Japanese Joinery Builds Houses Without Nails',
    category: 'Art & Architecture',
    hook: 'Interlocking wooden joints flex during earthquakes and can be disassembled centuries later.',
  },
  {
    id: 'art-10',
    name: 'Why Acoustic Concert Halls Shape Sound Like an Instrument',
    category: 'Art & Architecture',
    hook: 'Shoebox proportions and angled wood panels bounce early reflections to every seat without microphones.',
  },

  // 7. Finance & Economics
  {
    id: 'fin-01',
    name: 'Why Compound Interest Back-Loads Almost All the Gains',
    category: 'Finance & Economics',
    hook: 'The first decade of investing feels painfully slow—until compounding’s curve suddenly goes vertical.',
  },
  {
    id: 'fin-02',
    name: 'How Inflation Quietly Erodes Idle Cash',
    category: 'Finance & Economics',
    hook: 'The number in your bank account stays the same, yet each year it buys a smaller basket of groceries.',
  },
  {
    id: 'fin-03',
    name: 'Why Index Funds Beat Most Active Stock Pickers',
    category: 'Finance & Economics',
    hook: 'Low fees and owning the whole market consistently outperform expensive funds over long horizons.',
  },
  {
    id: 'fin-04',
    name: 'How Opportunity Cost Hides in Every Purchase',
    category: 'Finance & Economics',
    hook: 'The true price of anything you buy is the best alternative you gave up to get it.',
  },
  {
    id: 'fin-05',
    name: 'Why Central Banks Raise Interest Rates to Cool Inflation',
    category: 'Finance & Economics',
    hook: 'Making borrowing more expensive slows spending across the economy—at the risk of slowing growth.',
  },
  {
    id: 'fin-06',
    name: 'How Supply and Demand Find an Equilibrium Price',
    category: 'Finance & Economics',
    hook: 'Prices act as a real-time signal telling producers what to make more of and buyers when to hold back.',
  },
  {
    id: 'fin-07',
    name: 'Why Emergency Funds Protect Your Long-Term Investments',
    category: 'Finance & Economics',
    hook: 'Cash reserves keep a sudden car repair from forcing you to sell investments during a market dip.',
  },
  {
    id: 'fin-08',
    name: 'How Comparative Advantage Makes Trade Win-Win',
    category: 'Finance & Economics',
    hook: 'Even if one country is faster at making everything, both sides gain by specializing in what they give up least.',
  },
  {
    id: 'fin-09',
    name: 'Why Sunk Costs Trick Us into Bad Decisions',
    category: 'Finance & Economics',
    hook: 'Money already spent is gone forever—yet people keep throwing good money after bad to justify it.',
  },
  {
    id: 'fin-10',
    name: 'How Diversification Cuts Risk Without Cutting Expected Return',
    category: 'Finance & Economics',
    hook: 'Spreading bets across uncorrelated assets smooths out crashes without giving up long-term growth.',
  },

  // 8. Psychology & Habits
  {
    id: 'psy-01',
    name: 'Why Variable Rewards Hook the Brain Faster Than Predictable Ones',
    category: 'Psychology & Habits',
    hook: 'Uncertain payoffs spike dopamine far more than getting the exact same reward every single time.',
  },
  {
    id: 'psy-02',
    name: 'How the Zeigarnik Effect Keeps Unfinished Tasks Alive',
    category: 'Psychology & Habits',
    hook: 'Your brain remembers interrupted tasks better than completed ones—which is why cliffhangers work.',
  },
  {
    id: 'psy-03',
    name: 'Why Friction Beats Willpower for Building Habits',
    category: 'Psychology & Habits',
    hook: 'Making good habits 20 seconds easier and bad habits 20 seconds harder outperforms pure motivation.',
  },
  {
    id: 'psy-04',
    name: 'How Confirmation Bias Filters Everything You Read',
    category: 'Psychology & Habits',
    hook: 'We scrutinize evidence we dislike with a microscope and accept confirming claims at a glance.',
  },
  {
    id: 'psy-05',
    name: 'Why Task Switching Destroys Deep Focus',
    category: 'Psychology & Habits',
    hook: 'Every quick glance at a notification leaves attention residue that slows down your next task.',
  },
  {
    id: 'psy-06',
    name: 'How Implementation Intentions Double Follow-Through',
    category: 'Psychology & Habits',
    hook: 'Attaching a habit to a specific time and place turns vague goals into automatic triggers.',
  },
  {
    id: 'psy-07',
    name: 'Why Loss Aversion Hurts Twice as Much as Gains Feel Good',
    category: 'Psychology & Habits',
    hook: 'Losing fifty dollars stings far more than finding fifty dollars delights us.',
  },
  {
    id: 'psy-08',
    name: 'How the Spotlight Effect Overestimates How Much People Notice You',
    category: 'Psychology & Habits',
    hook: 'Most people are too busy worrying about themselves to remember the minor mistake you made.',
  },
  {
    id: 'psy-09',
    name: 'Why Spaced Repetition Beats Cramming Every Time',
    category: 'Psychology & Habits',
    hook: 'Reviewing right before you are about to forget forces your brain to wire memories deeper.',
  },
  {
    id: 'psy-10',
    name: 'How Anchoring Biases Every Negotiation',
    category: 'Psychology & Habits',
    hook: 'The first number spoken in a room quietly pulls every counteroffer toward it.',
  },

  // 9. Health & Biology
  {
    id: 'hlth-01',
    name: 'How Morning Sunlight Sets Your Circadian Clock',
    category: 'Health & Biology',
    hook: 'Bright outdoor light in your eyes after waking starts a 16-hour countdown to melatonin release.',
  },
  {
    id: 'hlth-02',
    name: 'Why Caffeine Doesn’t Create Energy—It Blocks Tiredness',
    category: 'Health & Biology',
    hook: 'Caffeine parks in your adenosine receptors so your brain temporarily stops feeling sleepy.',
  },
  {
    id: 'hlth-03',
    name: 'How Deep Sleep Washes Metabolic Waste from the Brain',
    category: 'Health & Biology',
    hook: 'During slow-wave sleep, cerebrospinal fluid flushes out byproducts built up while you were awake.',
  },
  {
    id: 'hlth-04',
    name: 'Why Muscle Growth Happens After the Workout, Not During',
    category: 'Health & Biology',
    hook: 'Lifting creates the stimulus, but protein synthesis and sleep actually rebuild stronger fibers.',
  },
  {
    id: 'hlth-05',
    name: 'How the Gut Microbiome Communicates with Your Brain',
    category: 'Health & Biology',
    hook: 'Trillions of gut microbes produce signaling molecules that influence immunity, digestion, and mood.',
  },
  {
    id: 'hlth-06',
    name: 'Why Zone 2 Cardio Builds Mitochondrial Endurance',
    category: 'Health & Biology',
    hook: 'Training at a conversational pace teaches your cells to burn fat and clear lactate efficiently.',
  },
  {
    id: 'hlth-07',
    name: 'How mRNA Vaccines Teach Cells Without Using Live Virus',
    category: 'Health & Biology',
    hook: 'mRNA delivers a temporary blueprint for one harmless spike protein so your immune system can practice.',
  },
  {
    id: 'hlth-08',
    name: 'Why Deep Exhales Instantly Slow Your Heart Rate',
    category: 'Health & Biology',
    hook: 'Longer exhales activate the vagus nerve and shift your nervous system out of fight-or-flight.',
  },
  {
    id: 'hlth-09',
    name: 'How Neuroplasticity Rewires Skills at Any Age',
    category: 'Health & Biology',
    hook: 'Focused practice plus quality rest strengthens the exact neural pathways you fire repeatedly.',
  },
  {
    id: 'hlth-10',
    name: 'Why Hydration Affects Focus Before You Even Feel Thirsty',
    category: 'Health & Biology',
    hook: 'Even mild fluid loss makes cognitive tasks feel harder and slows reaction speed.',
  },

  // 10. Communication & Career
  {
    id: 'comm-01',
    name: 'Why the Pyramid Principle Wins Executive Attention',
    category: 'Communication & Career',
    hook: 'Start with the answer first, then stack supporting evidence below—busy leaders decide faster.',
  },
  {
    id: 'comm-02',
    name: 'How Active Listening Uses Mirroring and Labeling',
    category: 'Communication & Career',
    hook: 'Repeating someone’s last few words and naming their emotion unlocks details they were holding back.',
  },
  {
    id: 'comm-03',
    name: 'Why the STAR Method Turns Rambling Answers into Crisp Stories',
    category: 'Communication & Career',
    hook: 'Spending half your interview answer on the Action and Result makes your impact unmistakable.',
  },
  {
    id: 'comm-04',
    name: 'How Cold Outreach Works When You Lead with Specific Value',
    category: 'Communication & Career',
    hook: 'A three-sentence note proving you did your homework beats a generic resume attachment every time.',
  },
  {
    id: 'comm-05',
    name: 'Why Weak Ties Land More Jobs Than Close Friends',
    category: 'Communication & Career',
    hook: 'Acquaintances move in different circles, connecting you to opportunities your inner circle never sees.',
  },
  {
    id: 'comm-06',
    name: 'How to Give Constructive Feedback Using Situation-Behavior-Impact',
    category: 'Communication & Career',
    hook: 'Describing observable behavior and its impact removes personal attacks from tough conversations.',
  },
  {
    id: 'comm-07',
    name: 'Why Pausing Before Answering Makes You Sound More Authoritative',
    category: 'Communication & Career',
    hook: 'Two seconds of silence signals composure and replaces filler words with deliberate clarity.',
  },
  {
    id: 'comm-08',
    name: 'How Salary Negotiation Starts with Market Ranges, Not Needs',
    category: 'Communication & Career',
    hook: 'Framing compensation around role impact and market benchmarks turns confrontation into problem-solving.',
  },
  {
    id: 'comm-09',
    name: 'Why Writing Clearly Forces You to Think Clearly',
    category: 'Communication & Career',
    hook: 'Cutting vague jargon from a memo immediately exposes gaps in your own reasoning.',
  },
  {
    id: 'comm-10',
    name: 'How Keeping a Brag Document Transforms Performance Reviews',
    category: 'Communication & Career',
    hook: 'Logging wins and metrics every Friday means you never scramble to prove your impact months later.',
  },
];
