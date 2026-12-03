import { Clip, Quiz, Source, Topic } from '@/types/learnscroll';

export const HISTORY_ART_TOPICS: Topic[] = [
  {
    id: 'topic-history',
    name: 'History & Civilizations',
    slug: 'history-civilizations',
    icon: 'Landmark',
    description:
      'Timelines, ancient engineering, forgotten turning points, and myths debunked.',
    accentColor: '#f59e0b',
  },
  {
    id: 'topic-art',
    name: 'Art & Masterpieces',
    slug: 'art-masterpieces',
    icon: 'Brush',
    description:
      'Hidden symbols, optical tricks, pigments, and the stories behind iconic works.',
    accentColor: '#ec4899',
  },
];

export const HISTORY_ART_SOURCES: Source[] = [
  {
    id: 'src-hist-open',
    title: 'World History, Volume 1 & 2',
    url: 'https://openstax.org/details/books/world-history-volume-1',
    creatorName: 'OpenStax World History',
    licenseType: 'CC BY 4.0',
    allowsEdits: true,
    allowsCommercial: true,
    creditText: 'Adapted from OpenStax World History (CC BY 4.0)',
    dateChecked: '2026-11-30',
    permissionNotes:
      'Open educational textbook licensed under Creative Commons Attribution 4.0 International.',
  },
  {
    id: 'src-art-open',
    title: 'Open Access Art & Art History Collection',
    url: 'https://www.metmuseum.org/about-the-met/policies-and-documents/open-access',
    creatorName: 'The Metropolitan Museum of Art Open Access',
    licenseType: 'CC0 1.0',
    allowsEdits: true,
    allowsCommercial: true,
    creditText: 'Adapted from The Metropolitan Museum of Art Open Access (CC0 1.0)',
    dateChecked: '2026-11-30',
    permissionNotes:
      'Public domain dedication (CC0 1.0) for open-access artwork data and scholarship.',
  },
];

export const HISTORY_ART_CLIPS: Clip[] = [
  // =========================================================================
  // HISTORY & CIVILIZATIONS (clip-hist-1 .. clip-hist-10)
  // =========================================================================
  {
    id: 'clip-hist-1',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Ancient Egypt & Timelines',
    title: 'Cleopatra lived closer to the iPhone than the Great Pyramid',
    hookText:
      'Cleopatra is closer in time to the first iPhone than to the Great Pyramid of Giza.',
    level: 'beginner',
    durationSeconds: 38,
    videoUrl: '/videos/clip-hist-1.mp4',
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'The Great Pyramid of Giza was completed around 2560 BCE.',
      'Cleopatra VII lived from 69 to 30 BCE—about 2,500 years after the pyramids.',
      'Only ~2,037 years separate Cleopatra’s death from the 2007 iPhone launch.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Cleopatra lived closer to the iPhone than to the Great Pyramid.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'We lump "Ancient Egypt" into one bucket, like it all happened at once.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'So how old were the pyramids when Cleopatra actually walked past them?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'The Great Pyramid was built around 2560 BCE, while Cleopatra ruled until 30 BCE.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'The pyramids were 2,530 years old to her—500 years older than she is to our smartphones.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Ancient civilizations lasted millennia; Cleopatra was basically a tourist to Old Kingdom ruins.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Next time you picture ancient history, stretch that timeline way further back.',
      },
    ],
  },
  {
    id: 'clip-hist-2',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Medieval & Mesoamerican Timelines',
    title: 'Oxford University is older than the Aztec Empire',
    hookText:
      'Students were already taking notes at Oxford centuries before the Aztec Empire existed.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Teaching at Oxford began as early as 1096 CE.',
      'The Aztec capital Tenochtitlan was founded in 1325 CE, and the Empire in 1428 CE.',
      'Oxford predates the Aztec Empire by more than 300 years.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Oxford University is more than 300 years older than the Aztec Empire.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'We often imagine European universities as modern and Mesoamerican empires as ancient.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Check the actual calendar, and the overlap flips everything upside down.',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Teaching at Oxford started around 1096 CE; Tenochtitlan was founded in 1325 CE.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'By the time the Aztec Triple Alliance formed in 1428, Oxford had taught for three centuries.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Comparing dates across continents reveals how uneven—and connected—world history is.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'History isn’t one straight line; different eras happen side by side.',
      },
    ],
  },
  {
    id: 'clip-hist-3',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Roman Engineering',
    title: 'Why Roman concrete outlasts modern concrete',
    hookText:
      'Modern concrete crumbles in decades, yet Roman sea walls have survived 2,000 years of waves.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Romans mixed volcanic ash (pozzolana) with lime and seawater.',
      'Hot-mixing quicklime left reactive lime clasts inside the concrete.',
      'When cracks form and water enters, lime clasts recrystallize and self-heal the concrete.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Modern concrete cracks in 50 years. Roman concrete has lasted 2,000.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Every pothole and crumbling bridge makes us wonder what the Romans knew.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'For years, engineers thought tiny white specks in Roman concrete were just sloppy mixing.',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Romans hot-mixed quicklime with volcanic ash, trapping reactive lime clasts inside the stone.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'When water enters a crack, those clasts dissolve and recrystallize—literally healing the concrete.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Materials scientists are now reviving hot-mixed lime to build longer-lasting, greener structures.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Sometimes the oldest engineering trick in the book is the future of infrastructure.',
      },
    ],
  },
  {
    id: 'clip-hist-4',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Modern Colonial History',
    title: 'The shortest war in history lasted 38 minutes',
    hookText:
      'The shortest war in recorded history ended faster than an episode of your favorite show.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'The Anglo-Zanzibar War took place on August 27, 1896.',
      'It began after Sultan Khalid bin Barghash took power without British approval.',
      'British naval bombardment ended the conflict in roughly 38 minutes.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'The shortest war in history lasted just 38 minutes.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'That’s shorter than a lunch break or a single episode of a TV drama.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'How can an entire international war start and finish before 10 a.m.?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'In August 1896, a new Sultan took power in Zanzibar without British colonial approval.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'At 9:02 a.m., British warships opened fire on the palace; by 9:40, the flag came down.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'It remains a stark snapshot of 19th-century gunboat diplomacy and asymmetric power.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'In 38 minutes, Zanzibar’s succession—and East African history—changed.',
      },
    ],
  },
  {
    id: 'clip-hist-5',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Renaissance & Media',
    title: 'How the Printing Press triggered an information explosion',
    hookText:
      'Before 1440, copying a single book could take a scribe months. Then metal letters changed everything.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Johannes Gutenberg combined movable metal type, oil-based ink, and a screw press around 1440.',
      'Book prices plunged, making literacy and ideas accessible beyond elites.',
      'Mass printing accelerated the Renaissance, Reformation, and Scientific Revolution.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Before 1440, a single book cost as much as a small house.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Today you can download a million pages in seconds—and it started with metal letters.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'What made Gutenberg’s press different from earlier woodblock printing?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'He cast reusable metal letters, paired them with oil-based ink, and pressed pages fast.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Within 50 years, tens of millions of books flooded Europe—ideas could no longer be contained.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Cheap print fueled rising literacy, scientific sharing, and debates that reshaped society.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Every viral post today echoes Gutenberg’s first information explosion.',
      },
    ],
  },
  {
    id: 'clip-hist-6',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Norse History & Myths',
    title: 'Why Vikings never wore horned helmets',
    hookText:
      'Everything you picture on a Viking’s head is a 19th-century costume designer’s invention.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Archaeologists have found zero horned Viking battle helmets.',
      'Horns in combat would catch weapons and weigh down a warrior’s head.',
      'The myth came from 19th-century Romantic art and Wagner’s 1876 opera costumes.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Real Vikings never wore horned helmets into battle.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'From sports mascots to cartoons, those horns are one of history’s biggest Mandela effects.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'If Norse warriors didn’t wear them, who put the horns there?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Surviving Viking helmets, like the Gjermundbu helmet, are smooth iron domes built to deflect blows.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'In 1876, costume designer Carl Emil Doepler added horns for Wagner’s Ring opera—and the look stuck.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Pop culture often overwrites archaeology when a visual silhouette is catchy enough.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Next time you spot horned helmets, remember: that’s opera, not history.',
      },
    ],
  },
  {
    id: 'clip-hist-7',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Global Trade Networks',
    title: 'The Silk Road carried ideas, not just silk',
    hookText:
      'The Silk Road wasn’t one road, and silk wasn’t even its most world-changing cargo.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'The Silk Road was a vast network of land and sea routes linking East Asia to the Mediterranean.',
      'Religions like Buddhism and Islam spread along merchant caravans.',
      'Technologies—paper, printing, gunpowder, and the compass—transformed distant civilizations.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'The Silk Road wasn’t a single road, and silk wasn’t its biggest export.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Think of it like the ancient internet: goods moved, but ideas went viral.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'What actually traveled from China to Rome across 6,000 kilometers of desert and sea?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Caravans and ships traded spices, glass, and horses—while monks and scholars traded beliefs.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Buddhism, paper, the compass, and gunpowder all jumped continents along those trade hubs.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Every time you read printed paper or use navigation, you’re using Silk Road technology.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Trade routes don’t just move products—they rewire human civilization.',
      },
    ],
  },
  {
    id: 'clip-hist-8',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: '19th-Century Europe',
    title: 'Why Napoleon wasn’t actually short',
    hookText:
      'Napoleon Bonaparte is famous for being tiny—yet he was average height for his era.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Napoleon measured 5 feet 2 inches in pre-metric French units.',
      'A French inch (pouce) was longer than an English inch, making him ~5 feet 6–7 inches (1.69 m) today.',
      'British cartoons and his tall Imperial Guard cemented the "short" myth.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Napoleon Bonaparte wasn’t short—he was average height for a Frenchman.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'We even named a whole psychological complex after his supposed height.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'So if he wasn’t tiny, why does history call him "the little corporal"?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'French records listed him at 5 foot 2—but French inches were longer than British inches.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Converted to modern units, he was about 5 foot 6 or 7, while British cartoons mocked him beside tall guards.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'A unit-conversion mix-up plus wartime propaganda created a 200-year-old myth.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Always check the units before you believe a historical roast.',
      },
    ],
  },
  {
    id: 'clip-hist-9',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Ancient Science & Technology',
    title: 'How the Antikythera Mechanism was an ancient analog computer',
    hookText:
      'In 1901, divers pulled a lump of corroded bronze from a Roman-era wreck—and found clockwork 1,000 years ahead of its time.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Recovered in 1901 from a 1st-century BCE shipwreck off the Greek island of Antikythera.',
      'It contained at least 30 precision interlocking bronze gears.',
      'Turning a hand crank tracked solar/lunar positions, eclipses, and the four-year Olympic cycle.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Ancient Greeks built a bronze analog computer over 2,000 years ago.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'We assume precision gears belong to medieval clocks—not ancient shipwrecks.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'What was a shoebox-sized machine doing on a 1st-century BCE cargo ship?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'X-ray scans of the Antikythera Mechanism revealed 30 interlocking bronze gears inside.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Cranking the dial predicted eclipses, moon phases, and even the dates of the Olympic Games.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'It proves ancient engineers turned astronomy into portable, mechanical math.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Human ingenuity didn’t wait for electricity to start computing.',
      },
    ],
  },
  {
    id: 'clip-hist-10',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Ancient Scholarship',
    title: 'Why the Library of Alexandria wasn’t lost in one fire',
    hookText:
      'History’s most famous library didn’t vanish in a single dramatic blaze—it faded over centuries.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'comms',
    keyTakeaways: [
      'Julius Caesar’s 48 BCE harbor fire burned ships and likely dockside warehouses, not the entire library.',
      'Later conflicts, including Aurelian’s 272 CE campaign and the 391 CE Serapeum destruction, damaged collections.',
      'Declining royal funding and the high cost of copying fragile papyrus scrolls caused a slow decline.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'The Library of Alexandria wasn’t destroyed in one single catastrophic fire.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'We love a dramatic movie ending—one spark, and ancient knowledge vanishes overnight.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'If one fire didn’t erase it, what actually happened to those hundreds of thousands of scrolls?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Caesar’s 48 BCE fire hit harbor warehouses, while scholars kept working in Alexandria for centuries.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Budget cuts, civil wars in 272 CE, and the 391 CE Serapeum ruin slowly hollowed it out.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Knowledge rarely disappears in a bang—it erodes when societies stop funding and copying it.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Preserving what we know takes steady care, not just surviving one disaster.',
      },
    ],
  },

  // =========================================================================
  // ART & MASTERPIECES (clip-art-1 .. clip-art-10)
  // =========================================================================
  {
    id: 'clip-art-1',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Renaissance & Fame',
    title: 'Why the Mona Lisa became famous: the 1911 theft',
    hookText:
      'For 400 years, the Mona Lisa was admired by art lovers—not the most famous painting on Earth.',
    level: 'beginner',
    durationSeconds: 38,
    videoUrl: '/videos/clip-art-1.mp4',
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Before 1911, the Mona Lisa was one of many Renaissance works in the Louvre.',
      'In August 1911, handyman Vincenzo Peruggia walked out with it hidden under his coat.',
      'Two years of global headlines—and crowds queuing to stare at the empty wall—made her an icon.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'A 1911 art heist turned the Mona Lisa into the world’s most famous painting.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Today millions crowd around a tiny portrait behind bulletproof glass at the Louvre.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Why this painting—and not Da Vinci’s other masterpieces down the hall?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'In 1911, former worker Vincenzo Peruggia simply lifted it off the wall and walked out.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Police even questioned Picasso, and thousands lined up just to stare at the empty space.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'When she returned two years later, newspapers had already crowned her a global celebrity.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Greatness made the painting—but a crime story made the legend.',
      },
    ],
  },
  {
    id: 'clip-art-2',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Post-Impressionism & Physics',
    title: 'Van Gogh’s Starry Night and the physics of turbulent flow',
    hookText:
      'In 1889, Vincent van Gogh painted swirling skies that mirror real mathematical turbulence.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Turbulence—how eddies break into smaller eddies in fluids and air—is notoriously hard to model.',
      'Physicists analyzed luminance patterns in The Starry Night’s brushstrokes.',
      'The brightness scaling closely matched Kolmogorov’s 1941 statistical law of fluid turbulence.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Van Gogh’s Starry Night follows real fluid dynamics equations.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'When you stir cream into coffee, those swirling eddies are what physicists call turbulence.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'How could a painter in 1889 capture a physics law formalized 50 years later?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Researchers measured the brightness between neighboring brushstrokes across Starry Night’s sky.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'The energy cascade matched Kolmogorov’s turbulence scaling—just like real swirling air and clouds.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Keen visual observation can intuit patterns that take equations decades to describe.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Sometimes an artist’s eye sees the hidden math of nature first.',
      },
    ],
  },
  {
    id: 'clip-art-3',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Classical Sculpture',
    title: 'Why ancient Greek statues were brightly painted',
    hookText:
      'Pure white marble statues are an illusion—ancient Greece and Rome were bursting with color.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Ancient Greek and Roman marble sculptures were originally painted in vivid pigments (polychromy).',
      'Centuries of weather and burial stripped away most paint, leaving bare white stone.',
      'UV light and spectroscopy detect trace pigments like Egyptian blue and red cinnabar.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Ancient Greek statues weren’t white—they were painted in bright, bold colors.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Walk through a museum today, and everything looks like minimalist white marble.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'So why did we think the classical world preferred plain white stone?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Rain, soil, and harsh cleanings erased the original paint—leaving Renaissance artists fooled.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Under UV light, scientists still find traces of Egyptian blue, gold leaf, and bright reds.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'What we call "classical minimalism" was really just 2,000 years of faded paint.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'The ancient world was far louder and more colorful than its ruins.',
      },
    ],
  },
  {
    id: 'clip-art-4',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Dutch Golden Age & Optics',
    title: 'How Vermeer may have used camera obscura optics',
    hookText:
      'Look closely at a Vermeer painting and you’ll spot tiny glowing dots that act just like a camera lens.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'A camera obscura projects a real-world scene through a lens or pinhole onto a surface in a darkened room.',
      'Vermeer’s paintings show soft-focus highlights ("circles of confusion") typical of glass lenses.',
      'Even if used as a visual guide rather than traced, optics shaped his luminous realism.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Johannes Vermeer’s paintings look photographic—200 years before photography.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Notice how out-of-focus lights blur into soft circles on your phone camera?',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Why do those exact same optical blurs appear in 1660s Dutch oil paintings?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Many art historians believe Vermeer studied scenes projected by a camera obscura lens.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'The device projected soft highlights and true perspective—helping him paint light, not just objects.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Tools don’t replace mastery; Vermeer still had to translate light into oil paint by hand.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Art and optical tech have been collaborators for centuries.',
      },
    ],
  },
  {
    id: 'clip-art-5',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Renaissance Geometry',
    title: 'Why Renaissance painters invented linear perspective',
    hookText:
      'Medieval paintings often look flat—until a 15th-century architect used a mirror to unlock 3D depth.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Filippo Brunelleschi demonstrated linear perspective around 1415 in Florence.',
      'Parallel lines (orthogonals) converge at a single vanishing point on the horizon.',
      'Leon Battista Alberti codified the math in 1435, transforming Western painting and 3D design.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'One geometric trick turned flat medieval art into 3D Renaissance windows.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Think of train tracks seeming to meet at a single dot far down the horizon.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'How did painters figure out how to fake real depth on a flat wooden panel?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Around 1415, Brunelleschi used a mirror and a pinhole to prove lines converge at a vanishing point.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'By anchoring every floor tile and pillar to that dot, artists mapped 3D space with math.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'The same vanishing-point rules power architectural blueprints, comics, and 3D video games today.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Depth on a screen starts with one dot on the horizon.',
      },
    ],
  },
  {
    id: 'clip-art-6',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Northern Renaissance Symbolism',
    title: 'The hidden skull in Holbein’s The Ambassadors',
    hookText:
      'There’s a bizarre smudge at the bottom of this 1533 portrait—until you tilt your head to the side.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Hans Holbein painted The Ambassadors in 1533, filled with scientific and musical instruments.',
      'The elongated grey shape at the bottom is an anamorphic (stretched) human skull.',
      'Viewed from a sharp side angle, it snaps into proportion as a memento mori—a reminder of mortality.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'A 1533 masterpiece hides an optical illusion right at the viewer’s feet.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'It’s like those 3D street chalk drawings that only make sense from one angle.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Why did Hans Holbein paint a weird diagonal smear beneath two wealthy diplomats?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Surrounded by globes and lutes, the smear is actually an anamorphic—stretched—human skull.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Stand sharply to the right, and the skull snaps into crisp 3D: a reminder that power fades.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Artists used hidden perspective tricks to slip deep philosophy past casual viewers.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Sometimes you have to change your angle to see the real message.',
      },
    ],
  },
  {
    id: 'clip-art-7',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Pigments & Trade',
    title: 'How ultramarine blue was worth more than gold',
    hookText:
      'In the Renaissance, painting a sky blue could bankrupt your patron faster than covering it in gold.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'True ultramarine pigment was ground from lapis lazuli mined in Badakhshan, Afghanistan.',
      '"Ultramarine" literally means "beyond the sea," reflecting its long trade journey to Europe.',
      'Its extreme cost meant patrons reserved it for high-status figures like the Virgin Mary.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Renaissance painters treated one shade of blue as more precious than gold.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Today you can buy blue paint anywhere—so why was it once a luxury flex?',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Where did that electric, deep ultramarine blue actually come from?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'It was crushed from lapis lazuli stone mined in Afghanistan and shipped "beyond the sea" to Europe.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Extracting pure blue took weeks of labor, so patrons saved it for the Virgin Mary’s robes.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Color choices in old paintings aren’t just aesthetic—they’re receipts of global trade and wealth.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Every brushstroke of ultramarine carried a continent-spanning journey.',
      },
    ],
  },
  {
    id: 'clip-art-8',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Modern Art & Craft',
    title: 'Why Picasso mastered realism before abstracting',
    hookText:
      'People joke that "my kid could paint a Picasso"—until they see what Picasso painted at age 15.',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'At 15, Pablo Picasso painted academic realism like Science and Charity (1897).',
      'He trained rigorously in anatomy, light, and classical proportion.',
      'Cubism and abstraction were deliberate distillations of form, not shortcuts.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Before Picasso broke the rules of painting, he mastered every single one.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'It’s easy to look at Cubist faces and think, "Anyone could draw that."',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'So what did Picasso’s early work look like before he reinvented modern art?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'At just 15, he painted Science and Charity—a lifelike, classical hospital scene with flawless anatomy.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'He knew how to paint like Raphael, then spent decades stripping realism down to pure emotion and geometry.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Whether in art, coding, or writing, true minimalism comes after mastering the fundamentals.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Learn the rules deeply—then you’ll know exactly which ones to break.',
      },
    ],
  },
  {
    id: 'clip-art-9',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Cross-Cultural Influence',
    title: 'How Japanese woodblock prints reshaped Impressionism',
    hookText:
      'Without Japanese woodblock prints, Monet’s water lilies and Van Gogh’s style might never have existed.',
    level: 'intermediate',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'When Japan opened to Western trade in the 1850s, ukiyo-e prints by Hokusai and Hiroshige flooded Paris.',
      'European painters adopted bold flat colors, cropped edges, and high-angle viewpoints.',
      'This wave, called Japonisme, helped spark Impressionism and Post-Impressionism.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Japanese woodblock prints quietly rewired European Impressionism.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'Notice how modern photos crop people at the edge of the frame? That wasn’t always normal in art.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'What changed European painting in the late 1800s so suddenly?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'After Japan opened trade in the 1850s, prints by Hokusai and Hiroshige reached Paris studios.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Monet, Degas, and Van Gogh borrowed their flat color blocks, asymmetric framing, and bold outlines.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Creative breakthroughs often happen when two distant visual traditions collide.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Look outside your own tradition, and you might find your next big style.',
      },
    ],
  },
  {
    id: 'clip-art-10',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Composition & Visual Design',
    title: 'Why the rule of thirds & golden ratio guide the eye',
    hookText:
      'Ever wonder why putting your subject dead-center feels stiff, while shifting it slightly feels alive?',
    level: 'beginner',
    durationSeconds: 38,
    language: 'English',
    status: 'approved',
    createdAt: '2026-11-30T10:00:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Dead-center placement creates static symmetry, while off-center placement invites eye movement.',
      'The rule of thirds divides a frame into a 3x3 grid and places focal points on intersections.',
      'Both the golden ratio (~1.618) and rule of thirds balance tension and breathing room.',
    ],
    captions: [
      {
        startSec: 0,
        endSec: 4,
        text: 'Shift your subject off-center, and an image instantly feels more dynamic.',
      },
      {
        startSec: 4,
        endSec: 9,
        text: 'That’s why your phone camera gives you a faint 3-by-3 grid overlay.',
      },
      {
        startSec: 9,
        endSec: 14,
        text: 'Why do our eyes prefer off-center balance over dead-center symmetry?',
      },
      {
        startSec: 14,
        endSec: 23,
        text: 'Centering locks the eye in place; placing subjects on third lines or golden proportions creates flow.',
      },
      {
        startSec: 23,
        endSec: 29,
        text: 'Asymmetry gives the viewer space to scan the scene—from focal point to background context.',
      },
      {
        startSec: 29,
        endSec: 34,
        text: 'Use the rule of thirds in photos, slides, and UI cards to make layouts feel effortless.',
      },
      {
        startSec: 34,
        endSec: 38,
        text: 'Good composition doesn’t force the eye—it gently leads it.',
      },
    ],
  },
  {
    id: 'clip-hist-11',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Medieval Architecture',
    title: 'Why Castles Had Clockwise Spiral Stairs',
    hookText: 'Nearly every medieval castle staircase spirals clockwise—not for beauty, but to stop swords.',
    level: 'beginner',
    durationSeconds: 34,
    videoUrl: '/videos/clip-hist-11.mp4',
    language: 'en',
    status: 'approved',
    createdAt: '2026-12-01T12:06:00Z',
    visualTheme: 'writing',
    keyTakeaways: [
      'Most medieval fighters were right-handed and swung wide arcs from their right shoulder.',
      'Climbing a clockwise spiral put the central stone pillar directly in front of the attacker’s sword arm.',
      'Defenders above had the open outer wall on their right, giving them full room to swing downward.',
    ],
    captions: [
      { startSec: 0, endSec: 4, text: 'Nearly every medieval castle staircase spirals clockwise—not for beauty, but to stop swords.' },
      { startSec: 4, endSec: 9, text: 'Walk up a tight spiral today and your right shoulder hugs the inner stone wall.' },
      { startSec: 9, endSec: 14, text: 'Why would builders force climbers to twist clockwise on every single step?' },
      { startSec: 14, endSec: 23, text: 'Nine out of ten knights fought right-handed, swinging wide arcs from their right shoulder.' },
      { startSec: 23, endSec: 29, text: "Here's the secret: climbing clockwise puts the thick stone pillar directly in front of your sword arm." },
      { startSec: 29, endSec: 34, text: "Architecture as armor—turning every clockwise step into a knight's worst trap." },
    ],
  },
  {
    id: 'clip-hist-12',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Roman Engineering',
    title: 'Why Ancient Roman Roads Lasted 2,000 Years',
    hookText: 'Roman roads are 2,000 years old—yet many modern highways crumble in 10.',
    level: 'beginner',
    durationSeconds: 33,
    videoUrl: '/videos/clip-hist-12.mp4',
    language: 'en',
    status: 'approved',
    createdAt: '2026-12-01T12:43:00Z',
    visualTheme: 'writing',
    keyTakeaways: [
      'Romans built roads in four compacted layers of sand, gravel, and heavy stone.',
      'A curved center crown (camber) drained rainwater straight into side ditches.',
      'Keeping water out of the foundation prevented freeze-thaw and mud collapse.',
    ],
    captions: [
      { startSec: 0, endSec: 4, text: 'Roman roads are 2,000 years old—yet many modern highways crumble in 10.' },
      { startSec: 4, endSec: 9, text: 'Every spring, rainwater seeps into tiny asphalt cracks and tears up your commute.' },
      { startSec: 9, endSec: 14, text: 'How did ancient builders stop water from destroying their stone highways?' },
      { startSec: 14, endSec: 23, text: 'Romans dug deep trenches and packed four distinct layers of gravel, sand, and heavy stone.' },
      { startSec: 23, endSec: 29, text: "Here's the secret: they curved the top surface into a gentle arch so rain rolled straight into ditches." },
      { startSec: 29, endSec: 33, text: 'Beat the water, beat time—engineered to outlast empires for 2,000 years.' },
    ],
  },
  {
    id: 'clip-hist-13',
    sourceId: 'src-hist-open',
    topicId: 'topic-history',
    subtopic: 'Everyday History',
    title: 'Why Pocket Watches Had Chains',
    hookText: 'You still carry a pocket watch feature on your jeans—even without a watch.',
    level: 'beginner',
    durationSeconds: 33,
    videoUrl: '/videos/clip-hist-13.mp4',
    language: 'en',
    status: 'approved',
    createdAt: '2026-12-01T12:45:00Z',
    visualTheme: 'writing',
    keyTakeaways: [
      'Early pocket watches held fragile glass and brass gears worth months of wages.',
      'A fob chain tethered the watch to a buttonhole so one slip never shattered it.',
      "Levi's stitched the tiny fifth watch pocket into denim in 1873—and it still remains today.",
    ],
    captions: [
      { startSec: 0, endSec: 4, text: 'You still carry a pocket watch feature on your jeans—even without a watch.' },
      { startSec: 4, endSec: 9, text: 'Look at the tiny fifth pocket above your right front pocket; nothing modern fits inside.' },
      { startSec: 9, endSec: 14, text: 'Why did tailors sew that miniature pocket and pair watches with metal chains?' },
      { startSec: 14, endSec: 23, text: 'Early pocket watches held delicate glass and brass gears worth months of wages.' },
      { startSec: 23, endSec: 29, text: "Here's the twist: a metal fob chain clipped the watch to your vest so one slip never shattered it." },
      { startSec: 29, endSec: 33, text: 'Fragile gears vanished—leaving that tiny watch pocket on your jeans forever.' },
    ],
  },
  {
    id: 'clip-art-12',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Color Theory',
    title: 'Why Pointillism Uses Dots Instead of Mixing Paint',
    hookText: 'Georges Seurat painted masterpieces without ever blending two colors on his brush.',
    level: 'beginner',
    durationSeconds: 33,
    videoUrl: '/videos/clip-art-12.mp4',
    language: 'en',
    status: 'approved',
    createdAt: '2026-12-01T12:48:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Mixing pigments physically absorbs more light and makes colors look dull or muddy.',
      'Placing pure color dots side by side lets the viewer’s eye blend them optically.',
      'Modern RGB phone and TV screens use the exact same optical dot-mixing principle.',
    ],
    captions: [
      { startSec: 0, endSec: 4, text: 'Georges Seurat painted masterpieces without ever blending two colors on his brush.' },
      { startSec: 4, endSec: 9, text: 'Mix yellow and blue paint on paper and you often get a dull, muddy green.' },
      { startSec: 9, endSec: 14, text: 'How did tiny separate dots create brighter light than smooth brushstrokes?' },
      { startSec: 14, endSec: 23, text: 'Every time you stir pigments together, they absorb more light and look darker.' },
      { startSec: 23, endSec: 29, text: "Here's the secret: Seurat placed pure yellow and blue dots side by side so your eye mixes them." },
      { startSec: 29, endSec: 33, text: 'Pure dots on canvas—blended into glowing light inside your eyes.' },
    ],
  },
  {
    id: 'clip-art-13',
    sourceId: 'src-art-open',
    topicId: 'topic-art',
    subtopic: 'Gothic Architecture',
    title: 'Why Gothic Cathedrals Needed Flying Buttresses',
    hookText: 'Gothic cathedrals soar 40 meters high on walls punched full of glass windows.',
    level: 'beginner',
    durationSeconds: 33,
    videoUrl: '/videos/clip-art-13.mp4',
    language: 'en',
    status: 'approved',
    createdAt: '2026-12-01T12:50:00Z',
    visualTheme: 'design',
    keyTakeaways: [
      'Heavy pointed stone vaults press both downward and outward, pushing tall walls apart.',
      'Exterior flying buttresses catch that outward thrust and carry it safely to outer piers.',
      'Moving structural support outside freed interior walls for towering stained glass.',
    ],
    captions: [
      { startSec: 0, endSec: 4, text: 'Gothic cathedrals soar 40 meters high on walls punched full of glass windows.' },
      { startSec: 4, endSec: 9, text: 'Cut big windows into any heavy stone wall and the roof should collapse outward.' },
      { startSec: 9, endSec: 14, text: 'How did medieval builders hold up tons of stone without thick walls?' },
      { startSec: 14, endSec: 23, text: 'Pointed stone vaults press both downward and sideways, shoving tall walls apart.' },
      { startSec: 23, endSec: 29, text: "Here's the secret: exterior stone arches leap out from the roof, bracing the walls from outside." },
      { startSec: 29, endSec: 33, text: 'Skeletons on the outside—lifting 40 meters of stone into pure light.' },
    ],
  },
];

export const HISTORY_ART_QUIZZES: Quiz[] = [
  {
    id: 'quiz-hist-1',
    clipId: 'clip-hist-1',
    question:
      'Roughly how old was the Great Pyramid of Giza when Cleopatra VII ruled Egypt?',
    options: [
      'About 500 years old',
      'About 2,500 years old',
      'Built during her lifetime',
    ],
    correctOptionIndex: 1,
    explanation:
      'The Great Pyramid was completed around 2560 BCE, roughly 2,530 years before Cleopatra’s death in 30 BCE.',
  },
  {
    id: 'quiz-hist-2',
    clipId: 'clip-hist-2',
    question:
      'Which was established earlier: teaching at Oxford University or the Aztec Empire?',
    options: [
      'Oxford University (teaching by ~1096 CE)',
      'The Aztec Empire (Triple Alliance in 1428 CE)',
      'They started in the exact same century',
    ],
    correctOptionIndex: 0,
    explanation:
      'Teaching at Oxford began around 1096 CE, more than 200 years before Tenochtitlan (1325) and 300+ years before the Aztec Empire (1428).',
  },
  {
    id: 'quiz-hist-3',
    clipId: 'clip-hist-3',
    question:
      'How do reactive lime clasts help Roman concrete last for millennia?',
    options: [
      'They make the concrete completely waterproof so water never touches it',
      'They dissolve when water enters a crack and recrystallize to heal it',
      'They turn the concrete into pure steel over time',
    ],
    correctOptionIndex: 1,
    explanation:
      'Hot-mixed lime clasts react with infiltrating water to precipitate new calcium-rich minerals that seal cracks.',
  },
  {
    id: 'quiz-hist-4',
    clipId: 'clip-hist-4',
    question: 'How long did the 1896 Anglo-Zanzibar War last?',
    options: ['38 minutes', '38 hours', '38 days'],
    correctOptionIndex: 0,
    explanation:
      'British naval bombardment began at 9:02 a.m. and ended by 9:40 a.m. on August 27, 1896.',
  },
  {
    id: 'quiz-hist-5',
    clipId: 'clip-hist-5',
    question:
      'What key innovation made Gutenberg’s 1440s printing press so transformative?',
    options: [
      'Hand-carved wooden pages used once per book',
      'Reusable movable metal type paired with oil-based ink and a press',
      'Electric rollers powered by waterwheels',
    ],
    correctOptionIndex: 1,
    explanation:
      'Reusable cast metal letters allowed printers to assemble, print, and re-sort pages rapidly at low cost.',
  },
  {
    id: 'quiz-hist-6',
    clipId: 'clip-hist-6',
    question: 'Where did the popular image of Vikings wearing horned helmets come from?',
    options: [
      'Surviving Norse battle helmets from Norway',
      '19th-century Romantic art and Wagner’s 1876 opera costumes',
      'Roman military manuals',
    ],
    correctOptionIndex: 1,
    explanation:
      'No horned Viking battle helmets have been found; Carl Emil Doepler’s 1876 costumes for Wagner’s Ring cycle popularized the myth.',
  },
  {
    id: 'quiz-hist-7',
    clipId: 'clip-hist-7',
    question: 'What did the Silk Road carry besides silk and physical goods?',
    options: [
      'Only horses and gold coins',
      'Religions like Buddhism and Islam, plus technologies like paper and the compass',
      'Nothing else—caravans banned books and scholars',
    ],
    correctOptionIndex: 1,
    explanation:
      'The Silk Road network connected Eurasia culturally and technologically, spreading faiths, papermaking, printing, and navigation tools.',
  },
  {
    id: 'quiz-hist-8',
    clipId: 'clip-hist-8',
    question: 'Why was Napoleon Bonaparte’s height misunderstood as very short?',
    options: [
      'Pre-metric French inches were longer than British inches, plus wartime cartoons',
      'He never stood up in public portraits',
      'He actually measured under 4 feet 8 inches',
    ],
    correctOptionIndex: 0,
    explanation:
      '5 foot 2 in French units equaled roughly 5 foot 6–7 inches (1.69 m) in modern measure—average for his time.',
  },
  {
    id: 'quiz-hist-9',
    clipId: 'clip-hist-9',
    question: 'What was the Antikythera Mechanism designed to do?',
    options: [
      'Generate steam power for trireme ships',
      'Predict astronomical positions, eclipses, and Olympic cycles using bronze gears',
      'Decrypt Roman military ciphers',
    ],
    correctOptionIndex: 1,
    explanation:
      'Its ~30 interlocking bronze gears modeled solar, lunar, and eclipse cycles with remarkable precision.',
  },
  {
    id: 'quiz-hist-10',
    clipId: 'clip-hist-10',
    question:
      'What best describes how the Library of Alexandria was lost?',
    options: [
      'A single fire in 48 BCE burned every scroll in one night',
      'A gradual decline over centuries from multiple conflicts, budget cuts, and uncopied scrolls',
      'It was relocated intact to Rome',
    ],
    correctOptionIndex: 1,
    explanation:
      'Caesar’s 48 BCE harbor fire hit dockside stores, while later wars, the 391 CE Serapeum destruction, and falling patronage caused a slow decline.',
  },
  {
    id: 'quiz-art-1',
    clipId: 'clip-art-1',
    question:
      'Which 1911 event catapulted the Mona Lisa into global fame?',
    options: [
      'Its restoration with brighter varnish',
      'Its theft from the Louvre by Vincenzo Peruggia and two-year manhunt',
      'Its auction in New York',
    ],
    correctOptionIndex: 1,
    explanation:
      'The 1911 theft sparked international newspaper coverage and crowds lining up to see the empty wall.',
  },
  {
    id: 'quiz-art-2',
    clipId: 'clip-art-2',
    question:
      'What physical phenomenon did researchers find mirrored in Van Gogh’s The Starry Night?',
    options: [
      'Radioactive decay',
      'Kolmogorov’s statistical scaling of fluid turbulence',
      'Tectonic plate drift',
    ],
    correctOptionIndex: 1,
    explanation:
      'Luminance fluctuations across the swirling brushstrokes match the mathematical scaling of turbulent fluid eddies.',
  },
  {
    id: 'quiz-art-3',
    clipId: 'clip-art-3',
    question: 'Why do most ancient Greek marble statues look plain white today?',
    options: [
      'Greek sculptors outlawed paint on stone',
      'Their original bright pigments weathered away over centuries',
      'They were carved from glowing alabaster',
    ],
    correctOptionIndex: 1,
    explanation:
      'Ancient statues were vividly painted (polychromy); UV and spectroscopic scans still reveal trace pigments.',
  },
  {
    id: 'quiz-art-4',
    clipId: 'clip-art-4',
    question:
      'What optical clue in Vermeer’s paintings suggests he may have used a camera obscura?',
    options: [
      'Neon outlines around every figure',
      'Soft-focus specular highlights ("circles of confusion") like those from a lens',
      'Identical grid lines drawn in ink on the canvas',
    ],
    correctOptionIndex: 1,
    explanation:
      'Vermeer’s defocused light dots and foreshortening resemble images projected through a glass lens.',
  },
  {
    id: 'quiz-art-5',
    clipId: 'clip-art-5',
    question:
      'In linear perspective, where do parallel lines receding into the distance meet?',
    options: [
      'At the bottom edge of the frame',
      'At a vanishing point on the horizon line',
      'They never converge',
    ],
    correctOptionIndex: 1,
    explanation:
      'Brunelleschi and Alberti showed that parallel orthogonals converge at a vanishing point to create 3D depth.',
  },
  {
    id: 'quiz-art-6',
    clipId: 'clip-art-6',
    question:
      'How do you see the hidden skull in Holbein’s The Ambassadors properly?',
    options: [
      'By viewing the painting from a sharp side angle',
      'By shining ultraviolet light on the canvas',
      'By flipping the canvas upside down',
    ],
    correctOptionIndex: 0,
    explanation:
      'The anamorphic skull is stretched diagonally and snaps into normal proportion when viewed from an oblique angle.',
  },
  {
    id: 'quiz-art-7',
    clipId: 'clip-art-7',
    question:
      'Why was ultramarine blue often more expensive than gold in Renaissance Europe?',
    options: [
      'It was made from lapis lazuli mined in Afghanistan and painfully refined',
      'It could only be mixed during solar eclipses',
      'It was taxed by every European guild at 500%',
    ],
    correctOptionIndex: 0,
    explanation:
      'Lapis lazuli traveled from Badakhshan ("beyond the sea") and required labor-intensive extraction.',
  },
  {
    id: 'quiz-art-8',
    clipId: 'clip-art-8',
    question:
      'What does Picasso’s teenage painting Science and Charity (1897) prove about his later abstract art?',
    options: [
      'He turned to Cubism because he couldn’t draw realistically',
      'He mastered academic realism first, then deliberately abstracted form',
      'He only started painting in his thirties',
    ],
    correctOptionIndex: 1,
    explanation:
      'Picasso painted lifelike academic works at 15 before intentionally breaking form down in Cubism.',
  },
  {
    id: 'quiz-art-9',
    clipId: 'clip-art-9',
    question:
      'Which artistic elements did Impressionists adopt from Japanese ukiyo-e woodblock prints?',
    options: [
      'Thick gold-leaf halos and symmetrical altars',
      'Flat color planes, cropped off-center framing, and bold high-angle perspectives',
      'Strictly black-and-white charcoal shading',
    ],
    correctOptionIndex: 1,
    explanation:
      'Prints by Hokusai and Hiroshige inspired Monet, Degas, and Van Gogh to break away from traditional Western framing.',
  },
  {
    id: 'quiz-art-10',
    clipId: 'clip-art-10',
    question:
      'Why does placing a focal point on a rule-of-thirds intersection often feel more engaging than dead-center?',
    options: [
      'It creates dynamic asymmetry and natural eye movement across the frame',
      'It hides half the subject from the viewer',
      'Human eyes cannot focus on the center of an image',
    ],
    correctOptionIndex: 0,
    explanation:
      'Off-center placement balances tension and breathing room, inviting the eye to explore the whole composition.',
  },
];
