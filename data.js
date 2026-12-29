/* Original TOEFL practice content written for this project.
   Not copied from Barron's or any ETS test. */

const VOCAB = [
  { w: "prerequisite", p: "noun", d: "Something you must complete before you can take a more advanced course.", e: "Basic chemistry is a prerequisite for organic chemistry." },
  { w: "syllabus", p: "noun", d: "An official outline of topics, assignments, and dates for a course.", e: "Check the syllabus for the date of the final exam." },
  { w: "tuition", p: "noun", d: "Money a student pays to attend a college or university.", e: "Tuition rises almost every year at private universities." },
  { w: "deadline", p: "noun", d: "The last time or date by which something must be finished.", e: "The scholarship deadline is March 1." },
  { w: "seminar", p: "noun", d: "A small class where students discuss a topic closely with a teacher.", e: "In the graduate seminar, everyone presents one article each week." },
  { w: "curriculum", p: "noun", d: "All the subjects and lessons that a school or program teaches.", e: "The new curriculum adds two courses in data science." },
  { w: "plagiarism", p: "noun", d: "Presenting someone else's words or ideas as your own without crediting them.", e: "Plagiarism can lead to failing a course." },
  { w: "cite", p: "verb", d: "To mention where information or words came from.", e: "You must cite every source in your essay." },
  { w: "hypothesis", p: "noun", d: "A proposed explanation that can be tested by research.", e: "Their hypothesis predicted that warmer water would slow growth." },
  { w: "empirical", p: "adjective", d: "Based on observation or experiment, not just theory.", e: "The claim needs empirical evidence before it is accepted." },
  { w: "phenomenon", p: "noun", d: "An observable fact or event, especially one that is hard to explain.", e: "Lightning is a natural phenomenon that scientists still study." },
  { w: "contribute to", p: "phrase", d: "To help cause something.", e: "Air pollution contributes to many health problems." },
  { w: "consequence", p: "noun", d: "A result or effect of an action or event.", e: "One consequence of the drought was a smaller harvest." },
  { w: "significant", p: "adjective", d: "Important, large, or noticeable in amount.", e: "The survey found a significant increase in remote students." },
  { w: "analyze", p: "verb", d: "To examine something carefully, in detail.", e: "Students analyze the data before writing their conclusions." },
  { w: "allocate", p: "verb", d: "To set aside or distribute resources for a specific purpose.", e: "The library allocated more funds to digital journals." },
  { w: "implement", p: "verb", d: "To put a plan or rule into action.", e: "The university will implement the new schedule in fall." },
  { w: "evaluate", p: "verb", d: "To judge the value or quality of something.", e: "Teachers evaluate group projects using a shared rubric." },
  { w: "maintain", p: "verb", d: "To keep something in good condition or at the same level.", e: "The city must maintain the hiking trails every spring." },
  { w: "submit", p: "verb", d: "To formally send or present work for consideration.", e: "Please submit your application before the deadline." },
  { w: "postpone", p: "verb", d: "To move something to a later time.", e: "The field trip was postponed because of the storm." },
  { w: "enroll", p: "verb", d: "To officially register as a student in a course or school.", e: "She enrolled in two evening classes this term." },
  { w: "facility", p: "noun", d: "A building or place with equipment for a particular activity.", e: "The sports facility includes a pool and a gym." },
  { w: "essential", p: "adjective", d: "Absolutely necessary; very important.", e: "Regular practice is essential for language learning." },
  { w: "approximately", p: "adverb", d: "Roughly, or close to an amount but not exact.", e: "The lecture lasts approximately fifty minutes." },
  { w: "subsequent", p: "adjective", d: "Coming after something else, later in time.", e: "Subsequent experiments confirmed the first result." },
  { w: "illustrate", p: "verb", d: "To explain or make something clearer, often with examples.", e: "Two charts illustrate how prices changed over time." },
  { w: "conclude", p: "verb", d: "To reach a decision or judgment after considering evidence.", e: "The researchers conclude that sleep improves memory." },
  { w: "establish", p: "verb", d: "To create something permanent, or to prove something true.", e: "The college established a new research center in 2010." },
  { w: "monitor", p: "verb", d: "To watch something regularly to check its condition or progress.", e: "Doctors monitor the patient's heart during surgery." },
  { w: "presume", p: "verb", d: "To assume something is true without having proof.", e: "Do not presume that silence means agreement." },
  { w: "previous", p: "adjective", d: "Existing or happening before the present time.", e: "Previous studies focused only on coastal cities." },
  { w: "feasible", p: "adjective", d: "Possible to do without difficulty.", e: "It is not feasible to finish the project this week." },
  { w: "indicate", p: "verb", d: "To point out, show, or suggest something.", e: "Dark clouds indicate that rain is likely." },
  { w: "retain", p: "verb", d: "To keep or continue to have something.", e: "Libraries retain old newspapers on microfilm." },
  { w: "diminish", p: "verb", d: "To become smaller, less, or weaker.", e: "The pain will diminish as the injury heals." },
];

const READING = [
  {
    id: "r1", title: "Why Cities Are Planting More Trees", tag: "Environment · Passage 1",
    body: [
      "On a hot afternoon, two streets in the same city can feel like different places. One, lined with mature trees, may be several degrees cooler than a nearby street with little shade. Urban foresters call this the heat island effect: built surfaces such as asphalt and concrete absorb sunlight during the day and release heat slowly at night. Trees counteract this effect in two ways. Their leaves shade streets and buildings, and they release water vapor through a process called transpiration, which cools the surrounding air much as sweat cools skin.",
      "The benefits extend beyond temperature. Tree roots slow rainwater runoff, reducing pressure on storm drains during heavy rain. Leaves also trap dust and some air pollutants, although the amount depends on the species and the season. For residents, shaded sidewalks encourage walking, and studies in several cities have linked tree-lined streets with more neighbourhood activity and lower crime. Even small parks can provide these advantages, which is why many cities now set targets such as planting every year enough trees to replace those lost to disease or construction.",
      "Choosing the right trees, however, is not simple. A species that thrives in one climate may struggle in another, and a fast-growing tree may become weak or invasive within a decade. Cities therefore consult arborists — specialists in tree care — before planting. They also consider future conditions: a tree planted today must survive the hotter, drier summers predicted for coming decades. Maintenance matters as much as planting. Young trees need regular watering for their first few years, and neglected trees often die before they can provide shade. Successful programmes thus treat planting as a long-term investment, combining species selection, community volunteers, and scheduled care. When these elements come together, a row of new saplings becomes, within twenty years, the coolest street in the neighbourhood."
    ],
    questions: [
      { q: "What is the main idea of the passage?", opts: ["Trees are the cheapest way to cool a city", "Cities plant trees for several benefits, but success requires careful choice and long-term care", "Heat islands are caused mainly by factories", "New trees shade streets within a few years"], a: 1, why: "The passage discusses benefits (cooling, water, health) and then stresses selection and maintenance, so the final option is too narrow and the second captures both halves." },
      { q: "According to the passage, why are tree-lined streets cooler?", opts: ["Their leaves block sun and they release water vapor", "Their roots absorb heat from asphalt", "Residents there use less air conditioning", "Storm drains carry heat away"], a: 0, why: "Paragraph 1 names shading and transpiration as the two cooling mechanisms." },
      { q: "The word \"mitigate\" is closest in meaning to which word below?", opts: ["cause", "observe", "reduce", "measure"], a: 2, why: "In context, trees counteract/reduce the heat island effect. (Note: if you saw 'counteract' in the passage, it means the same here.)" },
      { q: "Why might a fast-growing tree be a poor choice for a city?", opts: ["It uses too little water", "It may become weak or invasive within a decade", "It provides no shade", "It attracts too many volunteers"], a: 1, why: "Paragraph 3 warns that fast-growing trees may become weak or invasive." },
      { q: "What can be inferred about young trees?", opts: ["They survive best without help", "They need ongoing care for a few years to become established", "They cool streets immediately", "They are planted mainly by arborists"], a: 1, why: "The passage says young trees need regular watering for their first few years, and neglected ones often die." },
    ]
  },
  {
    id: "r2", title: "Honeybees and the Work of Pollination", tag: "Biology · Passage 2",
    body: [
      "When a bee visits a flower to collect nectar, pollen sticks to tiny hairs on its body. At the next flower, some of that pollen rubs off, allowing the plant to produce seeds and fruit. This transfer, called pollination, is essential for roughly one in every three bites of food humans eat. Apples, almonds, coffee, and many vegetables depend heavily on pollinators, and wild plants in forests and grasslands depend on them too.",
      "In recent decades, beekeepers in North America and Europe have reported losing large numbers of honeybee colonies each year. No single cause explains the losses. Parasitic mites weaken bees and spread viruses. Some pesticides, particularly certain insecticides used on flowering crops, can harm bees even at low doses. Landscapes have also changed: when diverse meadows are replaced by vast fields of a single crop, bees may find plenty of food for a few weeks and almost none for the rest of the season.",
      "Scientists disagree about the relative importance of each factor, but most now describe colony losses as a combination of stresses rather than a single threat. That conclusion has practical consequences. Farmers who protect field margins, plant flower strips, and time pesticide spraying for evenings — when bees are less active — often report healthier pollinators. Cities, meanwhile, have begun monitoring wild bee species, which nest in soil and old wood and receive far less attention than honeybees. Protecting pollinators, researchers argue, means protecting whole habitats, not merely keeping bees in boxes."
    ],
    questions: [
      { q: "What is the main purpose of the passage?", opts: ["To argue that honey is becoming too expensive", "To explain pollination and why bee losses concern scientists and farmers", "To describe how to keep bees at home", "To compare wild bees with honeybees only"], a: 1, why: "The passage explains pollination, describes losses and their causes, and ends with practical responses." },
      { q: "Why are meadows important for bees, according to the passage?", opts: ["They provide food across a longer season", "They contain pesticides", "They block the wind", "Bees nest only in meadows"], a: 0, why: "Replacing diverse meadows with single-crop fields leaves food for a few weeks and almost none later." },
      { q: "The word \"essential\" is closest in meaning to:", opts: ["unusual", "necessary", "expensive", "hidden"], a: 1, why: "Pollination is essential = necessary for seeds, fruit, and much of our food." },
      { q: "According to the passage, scientists now view colony losses mainly as:", opts: ["A mystery with no known causes", "The result of one single stress", "A combination of several stresses", "A normal yearly event"], a: 2, why: "Paragraph 3: losses are a combination of stresses rather than a single threat." },
      { q: "Which of these would the author most likely support?", opts: ["Planting flower strips along farm fields", "Spraying pesticides at noon on flowering crops", "Replacing all meadows with one crop", "Keeping bees only in boxes"], a: 0, why: "The passage lists flower strips and field margins as helpful farming practices." },
    ]
  },
];

const LISTENING = [
  {
    id: "l1", title: "Lecture: Sleep and Memory", tag: "Lecture · Biology",
    script: [
      "Professor: Good morning. Last week we discussed how memories are first formed in the hippocampus, a structure deep inside the brain. Today I want to focus on what happens after encoding, especially during sleep.",
      "When you learn something new, the memory is initially fragile. Imagine writing in wet sand. During the day, new information keeps arriving, and the sand gets smoothed over again and again. Sleep, however, provides a quiet period in which the brain can replay the day's experiences and transfer important information to longer-term storage in the cortex.",
      "Researchers have demonstrated this in two ways. In one study, students who learned a word list and then took a ninety-minute nap remembered significantly more the next day than students who stayed awake — even though both groups had the same total time. In another experiment, people who practised a finger-tapping sequence improved overnight, but only if they slept between practice and the test.",
      "So does that mean students should nap before every exam? Not exactly. Long daytime naps can leave people groggy, and the benefit mainly applies to recently learned material. The practical advice is simple: a full night of sleep after studying matters more than one extra hour of review at midnight."
    ],
    questions: [
      { q: "What is the lecture mainly about?", opts: ["How the hippocampus works during exercise", "The role of sleep in transferring memories to long-term storage", "Why students should nap before exams", "How finger-tapping improves memory"], a: 1, why: "The professor explains replay during sleep and transfer from hippocampus to cortex." },
      { q: "Why does the professor compare memory to writing in wet sand?", opts: ["Memories disappear completely during sleep", "New memories are fragile and can be overwritten", "The brain is shaped like sand", "Sleep erases old memories"], a: 1, why: "New information arriving all day smooths over the fragile trace, like sand." },
      { q: "In the word-list study, what was the main finding?", opts: ["Students who napped remembered more than students who stayed awake", "Both groups remembered the same amount", "Sleeping reduced memory", "Frequent naps improved every skill"], a: 0, why: "The nap group remembered significantly more despite equal total time." },
      { q: "What advice does the professor give at the end?", opts: ["Study until midnight before exams", "Take very long naps daily", "Prioritise a full night of sleep after studying", "Avoid sleep after learning"], a: 2, why: "She concludes a full night of sleep matters more than extra midnight review." },
    ]
  },
  {
    id: "l2", title: "Conversation: Changing a Course", tag: "Conversation · Campus",
    script: [
      "Student: Hi, Professor Alvarez. I hope I'm not interrupting. I'm in your Introduction to Statistics class, and I'm a bit worried about my grade.",
      "Professor: Of course, come in. What's been difficult?",
      "Student: The homework sets, mainly. I understood the lectures, but when I try the problems alone, I get stuck. I'm considering dropping the course and taking it next semester instead.",
      "Professor: Before you decide, have you tried the tutoring centre? It's free for enrolled students, and they offer evening hours on Tuesdays and Thursdays. Also, the first drop deadline isn't until the end of next week, so you have time.",
      "Student: I didn't know about the evening hours. That could help, since I work afternoons. If I go twice a week, should I still drop the homework option?",
      "Professor: No — the homework is worth fifteen percent of your grade, and the practice is exactly what transfers to the exams. Come to tutoring this week, try the next assignment with them, and then decide before the deadline. And stop by my office hours on Friday if you're still unsure."
    ],
    questions: [
      { q: "Why does the student visit the professor?", opts: ["To ask for a higher grade", "Because homework is difficult and she may drop the course", "To complain about the lectures", "To request evening classes"], a: 1, why: "She understands lectures but gets stuck on homework and considers dropping." },
      { q: "What does the professor recommend first?", opts: ["Changing to another course", "Using the free tutoring centre", "Skipping the homework", "Waiting until next semester"], a: 1, why: "He suggests the tutoring centre, including evening hours." },
      { q: "Why are the evening hours useful for this student?", opts: ["She works afternoons", "She dislikes mornings", "The lectures are in the evening", "Tutoring is only open then"], a: 0, why: "She works afternoons, so evening tutoring fits her schedule — she says that could help." },
      { q: "What should the student do before the drop deadline?", opts: ["Stop doing homework", "Try tutoring and the next assignment, then decide", "Enrol in another statistics class", "Meet the dean"], a: 1, why: "He advises trying tutoring + next assignment, then deciding before the deadline." },
    ]
  },
];

const SPEAKING = [
  { id: "s1", type: "Independent · 45s prep / 60s speak", prompt: "Describe a place in your city that you enjoy visiting. Explain why you like it and what you usually do there.", tips: "Name the place first. Give 2 specific reasons with small examples. End with a closing sentence." },
  { id: "s2", type: "Independent · 45s prep / 60s speak", prompt: "Some students prefer to study alone, while others prefer to study in a group. Which do you prefer, and why? Use reasons and examples to support your answer.", tips: "State your preference in sentence 1. Reason 1 + example, reason 2 + example, then conclusion." },
  { id: "s3", type: "Independent · 45s prep / 60s speak", prompt: "Technology has changed how people learn. Do you think online courses will replace traditional classrooms in the future? Give reasons for your opinion.", tips: "Take a clear position. Compare one advantage and answer one counter-point." },
  {
    id: "s4", type: "Integrated simulation · read, listen, then speak", prompt: "Read the announcement below. Then listen to a student discussing it. Summarise the announcement and explain the student's opinion and her reasons.",
    read: "UNIVERSITY NOTICE — The campus library will extend its evening hours during the final two weeks of the semester. From May 1 to May 14, the library will remain open until 2 a.m. on weekdays. Additional staff will be hired for these hours, and the silent study room on the third floor will be reserved for students preparing for final examinations.",
    listen: "Student: I heard about the extended library hours, and honestly, I think it's a great idea — but for a different reason than most people expect. Sure, it's useful during finals, but the real benefit is for students like me who work part-time. My shifts end at nine, so a library that closes at ten gives me almost no quiet study time. Staying open until two means I can actually review my notes properly. I also like that the third floor stays silent, because the main reading room gets so noisy during exam week that I can never concentrate there.",
    tips: "Structure: (1) What is changing? (2) Student agrees. (3) Reason 1: works part-time. (4) Reason 2: silent floor."
  },
];

const WRITING = [
  {
    id: "w1", type: "Independent · 30 minutes · 300+ words ideal",
    prompt: "Do you agree or disagree with the following statement? \"Students should be required to take at least one course outside their major.\" Give reasons and examples to support your opinion.",
    tips: "Clear thesis in the introduction, 2–3 body paragraphs (point → explanation → example), and a conclusion that restates your position."
  },
  {
    id: "w2", type: "Independent · 30 minutes · 300+ words ideal",
    prompt: "Some people believe universities should focus mainly on preparing students for jobs. Others believe universities should also help students become well-rounded people. Which view do you agree with? Explain your reasons.",
    tips: "Acknowledge the other view briefly, then defend yours. Specific examples beat general claims."
  },
  {
    id: "w3", type: "Integrated simulation · read + listen, then write · 20 minutes · 150–225 words",
    prompt: "Read the passage. Then listen to a professor discussing it. In your response, summarise the passage and explain how the lecture responds to the points in the passage.",
    read: "Reading: A city council proposal would ban private cars from the downtown centre on weekends. Supporters argue that closing streets to cars will reduce air pollution, make shopping areas safer for pedestrians, and encourage more people to use buses and bicycles. Opponents argue that deliveries and emergency vehicles would be delayed, and that local shops would lose customers who drive there from the suburbs.",
    listen: "Professor: The proposal has real merits, but I think the council underestimates two problems. First, the pollution benefit is smaller than supporters claim, because buses idling at the edges of the closed area produce much of the same exhaust — the pollution simply moves. Second, deliveries are not a minor detail. Small shops downtown receive goods on Saturday mornings, their busiest time and the time deliveries would be blocked. A better plan might close only some streets, or allow delivery vehicles with permits before noon.",
    tips: "Paraphrase the reading in 2–3 sentences, then: lecture point 1 vs reading, lecture point 2 vs reading. Stay within 150–225 words."
  },
];

const PARAPHRASE = [
  { s: "The university will close the library early on Friday because of a power outage.", opts: ["Friday's electricity failure means the library shuts earlier than usual.", "The library opens early on Friday for students without power.", "Students prefer the library on Friday during a power outage.", "The university will open a new library on Friday."], a: 0, why: "Same meaning and same facts, different words and structure." },
  { s: "Repeated exercise improves memory in older adults, according to the study.", opts: ["Older adults remember less after repeated exercise.", "Older adults' memory gets better with regular exercise, the study found.", "The study was repeated by older adults with good memory.", "Memory exercises help older adults repeat studies."], a: 1, why: "Keeps subject, finding, and source — only the phrasing changes." },
  { s: "Only licensed drivers may use the campus parking lots after 6 p.m.", opts: ["Campus parking lots are open to everyone after 6 p.m.", "After 6 p.m., you need a licence to park on campus.", "Licensed drivers must leave campus parking by 6 p.m.", "Parking licences are sold near campus after 6 p.m."], a: 1, why: "Restriction + time are preserved; meaning is unchanged." },
];

const SUMMARY_ORDER = {
  instruction: "Click the sentences in the order of a good summary: main idea first, then the most important supporting points. (All of these are main points — the skill is ordering, not deleting.)",
  items: [
    { t: "Cities plant trees partly to cool streets, because shade and transpiration reduce the heat island effect.", key: 0 },
    { t: "Trees also slow rainwater runoff and encourage walking on shaded sidewalks.", key: 1 },
    { t: "Success depends on choosing suitable species and providing long-term maintenance.", key: 2 },
    { t: "With proper care, young trees become valuable shade within about twenty years.", key: 3 },
  ]
};
