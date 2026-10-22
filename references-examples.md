# Guidebook examples

## robotic or tech guidebooks

* [Mobile Sensing and Robotics 1](https://www.ipb.uni-bonn.de/msr1-2021/): shows the order in which
  Cyrill Stachniss teaches our core topics at Bonn. The 2021 course page runs week by week over 15
  weeks, with exercise sheets on motion models, observation models, EKF localization, Monte Carlo
  localization and control, and several topics come in pairs, a "5 Minutes with Cyrill" clip and
  then the full lecture (the pairing our State Estimation route already uses). It is the order the
  BACKLOG asks us to align with, and it differs from ours in one telling place: occupancy grid maps
  come straight after the Bayes filter, before motion models, as its first application. Start Here
  already says occupancy grids run "a tiny Bayes filter (Lesson 1) in every cell of a map", so
  Mapping could move to the top of its "After the path" list.
* [Introduction to Robotics and Perception](https://www.roboticsbook.org/): anchors every topic in
  one robot. Frank Dellaert and Seth Hutchinson's introductory text is "entirely written in
  executable notebooks" and was first developed for Georgia Tech's CS3630. Each chapter is one robot
  (trash sorter, robot vacuum, warehouse robots in 2D, differential-drive robot, autonomous car,
  drone in 3D) and follows the same arc: state, actions, sensing, perception, decision or planning,
  learning, summary. Localization arrives with the warehouse robots, SLAM with the car, visual SLAM
  with the drone. We could anchor our topics in robots from our three domains (a field robot for
  GNSS and RTK, a warehouse robot for localization, an inspection robot in an energy plant for
  SLAM), and a fixed arc like theirs would give `TEMPLATE.md` more to hold than three lists of links.
* [Underactuated Robotics](https://underactuated.csail.mit.edu/) and
  [Robotic Manipulation](https://manipulation.csail.mit.edu/): course notes that live on the web and
  improve every semester. In Russ Tedrake's MIT notes the HTML is updated through each term while a
  PDF is released on GitHub less often, examples run as notebooks on Google Colab, and every chapter
  ends with exercises. Underactuated also loads a hypothes.is layer so readers can annotate the
  text; its [etiquette](https://underactuated.csail.mit.edu/misc.html#annotation) wants "a
  completely open dialogue on the intellectual content of the text" and sends typo reports to a
  separate "editorial" group, so fixed typos don't leave stale highlights. The same appendix shows a
  sample of students' final projects. Annotations would catch questions about a single sentence,
  which our issue templates don't, and a showcase of club projects would give Start Here graduates
  somewhere to go.
* [Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python):
  teaches filtering by running code rather than proving theorems. Roger Labbe's book is written in
  Jupyter notebooks "so that you can run and modify the code in your browser" through Binder (text
  CC BY 4.0, about 19,000 stars); it "focuses on building intuition and experience, not formal
  proofs", and prints its answers: "This book has exercises, but it also has the answers. I trust
  you." It is already the practice half of our State Estimation route, and Start Here's closest
  relative. Lessons 3 and 4 have no browser demo: a Binder button, or a
  [marimo notebook](https://docs.marimo.io/guides/wasm/) that runs "entirely in the browser" on
  Pyodide and embeds in MkDocs through [mkdocs-marimo](https://github.com/marimo-team/mkdocs-marimo)
  (still "under active development"), would run them in Python, without a second implementation in
  JavaScript.
* [KalmanFilter.NET](https://kalmanfilter.net/): makes mistakes visible in numbers. Alex Becker's
  tutorial works through "hands-on numerical examples" with real numbers at every step, including
  "examples with bad design scenarios where Kalman Filter fails to track the object correctly" and
  how to repair them. It comes at three depths (a one-page overview, a free online tutorial with the
  derivations, a book with "14 fully solved numerical examples") and in six languages besides
  English, German among them. Our lessons have "Work it out by hand" and "Common mistakes"; a
  mistake shown as a worked example, whose numbers you watch go wrong, teaches more than a warning.
* [PythonRobotics](https://atsushisakai.github.io/PythonRobotics/): shows the classic algorithms
  running, in short readable code. Atsushi Sakai's collection (about 31,000 stars, MIT,
  [paper](https://arxiv.org/abs/1808.10703)) follows three rules, "Easy to read for understanding
  each algorithm's basic idea", "Widely used and practical algorithms" and "Minimum dependency", and
  most algorithms come with an animated GIF of them running. Our `examples/` follow the same rules.
  For topics where we have no example of our own (A\*, RRT, pure pursuit, EKF-SLAM), its page and
  animation are the cheapest way to let a reader see the algorithm run.
* [Modern Robotics](https://hades.mech.northwestern.edu/index.php/Modern_Robotics): ties one book to
  videos, code and courses, chapter by chapter. Kevin Lynch and Frank Park's textbook is free online
  as a preprint of the Cambridge edition, with lecture videos filmed on Northwestern's Lightboard,
  code in Python, MATLAB and Mathematica written for teaching rather than speed, and a linear algebra
  refresher appendix; a Coursera specialization of six four-week courses lists the chapters each one
  covers. A MoRo student starts from a module, not a topic: a table from each module to its
  guidebook pages would be the reverse view of our *At Bonn* boxes, and the one a student wants at
  the start of a semester.
* [Elements of Robotics](https://www.epfl.ch/labs/mobots/elements-of-robotics/): pairs every
  activity with a cheap robot and a Python fallback. Moti Ben-Ari and Francesco Mondada's
  open-access Springer book is for readers from "secondary school through university" and covers
  odometry, feedback control, localization, mapping and swarms with the math kept at first-year
  level. Most of its more than 100 activities run on an inexpensive educational robot (programs for
  the Thymio are provided), and the ones that need more computation come as standalone Python
  programs. Our lessons only have the Python track; a robot track, for workshops where the club
  brings hardware, is the half we could add.
* [SLAM Handbook](https://github.com/SLAM-Handbook-contributors/slam-handbook-public-release): a
  current textbook drafted in public. Edited by Luca Carlone, Ayoung Kim, Timothy Barfoot, Daniel
  Cremers and Frank Dellaert for Cambridge University Press, it was released in three parts
  (November 2024, March 2025, May 2025) "to accommodate feedback from the public" through the
  repository's issues and discussions (about 4,700 stars). The newest overview on our SLAM page is
  the 2016 survey by Cadena et al.; this covers the decade since, in 18 chapters that can be cited
  one by one, and it asks readers for corrections the way our issue templates do.
* [QUT Robot Academy](https://robotacademy.net.au/about): tells you before you press play whether you
  can follow a lesson. Peter Corke's "over 200 lessons" are videos under ten minutes with captions
  and transcripts, taken one at a time or as a curated masterclass. Lessons carry one of five skill
  levels (general knowledge, high-school mathematics, MATLAB experience, undergraduate mathematics,
  undergraduate engineering), and the about page spells out what each level assumes and links
  refreshers for it. Our "Requires" column works per topic; a level on every resource would let a
  first-semester student pick the videos they can follow today.
* [RoboRacer course kit](https://f1tenth-coursekit.readthedocs.io/en/latest/): turns a course into a
  season that ends in a race. RoboRacer, the 1/10-scale autonomous racing platform called F1TENTH
  until its rename (f1tenth.org now redirects to roboracer.ai), runs seven modules of lectures and
  tutorials alongside ten labs, from emergency braking and wall following to SLAM, pure pursuit,
  model predictive control and reinforcement learning, graded by three races, the last a "RoboRacer
  Grand Prix" (CC BY-NC-SA 4.0). Its Module C (filtering, particle filter, graph SLAM) is our core
  curriculum. A race gives the reading a date and an audience, which suits Year 2's events. In our
  own domains the Field Robot Event plays that part, with 2026 tasks such as navigating curved maize
  rows and detecting plant health
  ([results](https://www.dlg.org/en/detail/-field-robot-event-2026-winners-announced-international-FRE)).
* [Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course/unit0/1): bridges
  classical robotics and robot learning in one free course. It runs "from classical robotics to
  modern learning-based approaches", is distilled from the
  [Robot Learning tutorial](https://arxiv.org/abs/2510.12403) (October 2025) and uses the LeRobot
  library, with simulations and datasets standing in for a robot; units 0–2 are out, and the units
  on reinforcement learning, imitation learning and foundation models are "Coming Soon". It is the
  nearest public course to our Machine Learning page. Its older sibling, the
  [Deep RL Course](https://huggingface.co/learn/deep-rl-course/unit0/introduction), has parts worth
  copying (week-long units of 3–4 hours, certificates at 80% and 100% of assignments, Discord study
  groups) and a warning: "The leaderboard is no longer operational". Whatever we add should keep
  working without someone to run it, as the weekly link check does.
* [Visual-SLAM roadmap](https://github.com/changh95/visual-slam-roadmap): maps a whole field in
  levels without scaring off a beginner. This community roadmap (about 1,800 stars) leads through 11
  levels, from "Beginner" (math, programming, cameras) through monocular, RGB-D, visual-inertial and
  LiDAR SLAM to "World Models & Spatial AI", each topic on its own page with systems listed by
  author and year, and it opens with "Don't feel overwhelmed - you don't need to learn everything if
  you are just getting started." [roadmap.sh](https://roadmap.sh/) hosts 90 role and skill roadmaps
  (370,000 GitHub stars) and none for robotics or ROS, so the BACKLOG's "ROS2 learning roadmaps" are
  ours to write. The levels also show how our SLAM page could continue past ORB-SLAM3 and KISS-ICP.
* [Mithi's Robotics Coursework](https://github.com/mithi/robotics-coursework): a broad, tagged list
  of where to learn robotics online. "Places where you can learn robotics (and stuff like that)
  online" gathers about 100 links to courses, series and blogs (about 5,300 stars), tagged
  "Fundamental Knowledge (Curated)", "Requires Money" or "Videos". It lists without judging, so it
  is the contrast case to our one sentence on why *this* resource, and a good pool of candidates for
  that sentence. Its cost tag is worth borrowing: we write "free online" or "Not free" inside each
  entry's prose, where a reader scanning the list misses it.
* [Robotics Knowledgebase](https://roboticsknowledgebase.github.io/): collects the practical know-how
  that textbooks leave out. "The Wiki for Robot Builders" is a Jekyll wiki from Carnegie Mellon's
  robotics community for "people in various stages of their career, including absolute beginners",
  with sections from state estimation and simulation to project management and fabrication. Its
  article template asks for an excerpt (the first 100 words appear on the index), a summary, See
  Also and Further Reading, and tells writers "You do not need to be an expert to produce useful
  content." It is also a warning: its .com domain expired in August 2026 and was bought by a third
  party who rebuilt the homepage from Internet Archive snapshots
  ([PR #275](https://github.com/RoboticsKnowledgebase/roboticsknowledgebase.github.io/pull/275)).
  Every old link now lands on that homepage and answers 200, so a link check like ours would call
  it healthy; robonn.de, which our pages link to, needs its renewal watched.
* [Game Manual 0](https://gm0.org/en/latest/): covers running a team, not only building the robot.
  The guide for FIRST Tech Challenge teams is written with "veteran championship level teams" for
  "rookie and veteran teams alike"; next to robot design, electronics and software it has a part on
  "Being a Team" ("how to start, organize, and run an effective team"), a glossary called "Know Your
  Lingo", and a contributor's guide with a style guide. A glossary would serve us twice, for German
  study terms (Modulhandbuch, Prüfungsamt, Zulassung) as much as for EKF and log-odds, and a
  one-page style guide would keep pages by many contributors alike.
* [Zero to Robot](https://docs.wpilib.org/en/stable/docs/zero-to-robot/introduction.html): gets a
  newcomer to a working result before any theory. The FIRST Robotics Competition's official path
  goes "from zero to a working basic robot": wiring, installing software, configuring hardware and
  loading an example program, one page after the other, promising a running robot "without
  knowledge of the programming language" and only then pointing to the language guides. The
  BACKLOG's "How to ace your first day in MoRo" is the same promise for a student: from a new laptop
  to a cloned repository, a working Python environment and a first ROS 2 node.
* [Teach Yourself Computer Science](https://teachyourselfcs.com/): picks one best book and one best
  video series per subject, and says why. Each of its nine subjects gets a "Why study?" line,
  fallbacks for when the first pick doesn't suit you, and a budget of "100-200 hours of study of
  each topic"; it says plainly who it is for and who not ("NOT designed for those who are entirely
  new to programming"), and offers a two-book shortcut for anyone overwhelmed. It is our curation
  rule in another field. Three things we could add: an hours estimate per topic (only State
  Estimation has one), a line on who each page is for, and a shortcut for the student with one week
  before an exam.
* [Diátaxis](https://diataxis.fr/): sorts documentation by what the reader is trying to do. Daniele
  Procida's framework splits it into four kinds with different jobs (tutorials, how-to guides,
  reference, explanation) and keeps them apart; Cloudflare's docs team called it "our north star for
  information architecture". Our pieces already sort this way: Start Here is the tutorial, the
  course pages and *At Bonn* boxes are mostly reference, and the BACKLOG's "Other resources"
  (Docker, simulators, LaTeX, the first day in MoRo) are how-to guides that deserve a section of
  their own rather than a place inside a course page.
* [The Carpentries lessons](https://swcarpentry.github.io/shell-novice/02-filedir.html): give every
  lesson the same frame, so a learner always knows where they are. Each episode opens with an
  overview of "Questions" and "Objectives", puts exercises in "Challenge" boxes with the answer
  behind "Show me the solution", and ends with "Key Points"; the lessons are built with
  [The Workbench](https://carpentries.github.io/workbench/), which keeps the tooling apart from the
  lesson content. Our lessons already open with "You will be able to" and end with "Check
  yourself". The missing piece is the Key Points summary, the three lines to carry away, which would
  also be the outline of a recorded workshop (BACKLOG).
* [Raspberry Pi Foundation projects](https://projects.raspberrypi.org/en/projects/build-a-buggy):
  make a beginner's next step obvious. A project such as "Build a robot buggy" opens with "What you
  will make" and a parts list and ends with a "Challenge" and "What can you do now?", which points
  to the next project, a line-following robot. Behind each project is a
  [metadata file](https://github.com/raspberrypilearning/build-a-buggy/blob/master/en/meta.yml) with
  a duration rating, a level per curriculum strand (design, programming, physical computing,
  manufacture, community), interests, hardware and a `last_tested` date. Front matter like that
  would let our site list lessons by time and level, and a "last checked" date would tell readers
  how fresh a page is, which matters on a site made of links.
* [Dive into Deep Learning](https://d2l.ai/): shows the same code in several frameworks, side by
  side. In this open textbook every section is a runnable notebook, every code cell has tabs for
  PyTorch, MXNet, JAX and TensorFlow, and each section ends with a link to its discussion thread; it
  reports adoption at 500 universities in 70 countries. We teach Python and C++ on separate pages.
  With tabs, and `content.tabs.link` already on in our `mkdocs.yml`, a reader's choice of language
  could follow them through every example. A discussion link per section is the lighter cousin of
  our issue templates.
* [Nand2Tetris](https://www.nand2tetris.org/): tells learners they are done by running a test.
  Noam Nisan and Shimon Schocken's course builds a computer in 12 projects, from logic gates to an
  operating system, and is "taught at 400+ universities, high schools, and bootcamps". Each project
  comes with [test scripts and compare files](https://www.nand2tetris.org/software), and a chip is
  right when the simulator reports "End of script - Comparison ended successfully".
  [Rustlings](https://github.com/rust-lang/rustlings) does the same for Rust: small exercises that
  fail until fixed, a watch mode that reruns them on every save, and hints on request. Our `tests/`
  already guard the lesson code; a copy of each example with `TODO`s, plus the tests to pass, would
  turn every lesson's exercises into this kind of task.
* [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/): teaches the tools that
  every course assumes and none teaches. This MIT January-term course covers the shell, editors,
  Git, debugging and packaging, with recorded lectures and notes under CC BY-NC-SA; the 2026 edition
  added a lecture on "Agentic Coding" and, since "there is not a standalone AI lecture", brings AI
  tools into every lecture. Community translations exist in 20 languages. It is the template for the
  BACKLOG's "How to ace your first day in MoRo", and a model for its LLM item: AI inside each
  practical guide rather than on a page of its own.
* [CS50 Duck](https://cs50.readthedocs.io/cs50.ai/): AI help that tutors instead of handing out
  answers. Harvard CS50's duck is "designed to behave more like a good tutor, leading students
  toward answers rather than spoiling them outright", next to a course rule that puts other AI tools
  that complete answers off limits
  ([SIGCSE 2024 paper](https://cs.harvard.edu/malan/publications/V1fp0567-liu.pdf)). The BACKLOG's
  LLM guide could take the same line for MoRo exercise sheets, which count toward exam admission:
  prompts that ask for a hint, a check of your derivation or a counterexample, not the solution.
* [Tech Interview Handbook](https://www.techinterviewhandbook.org/): keeps career advice to the
  minimum that works. Yangshun Tay's open-source guide runs in four steps (resume, interviews,
  offers, next steps) and "goes straight to the point and tells you the minimum you need to know".
  The BACKLOG's "Job-ready tips" could be the robotics version, just as short: the resume, the
  questions robotics teams ask, where to look (our Industry Map) and how to read an offer.
* [Spinning Up in Deep RL](https://spinningup.openai.com/en/latest/): leads a student from the basics
  to the research literature. OpenAI's teaching resource has an introduction to the field, exercises
  including a problem set on "Algorithm Failure Modes", an essay on becoming a researcher, and
  [Key Papers in Deep RL](https://spinningup.openai.com/en/latest/spinningup/keypapers.html) sorted
  into 13 topics. The BACKLOG's literature item could be a key-papers list per topic in the same
  form, and the essay is a model for its thesis item.
* [The Turing Way](https://book.the-turing-way.org/): grows a handbook through its community. This
  open handbook on "reproducible, ethical and collaborative data science" (five guides and a
  Community Handbook) is written in
  [Book Dashes](https://book.the-turing-way.org/community-handbook/bookdash/): five-day online events
  of 2.5-hour "contribution sessions", with local hubs in cities such as London and Delft, where new
  and returning contributors write and review chapters with mentors. Its illustrations, by
  Scriberia, are shared on Zenodo under CC BY 4.0, our own license. A guidebook dash at a club
  evening, one topic page per table, would fit Year 2. For credit, [All Contributors](https://allcontributors.org/)
  sets out to "Recognize all contributors - including those that don't push code": our contributors
  image only shows people with merged commits, so whoever shares an exam experience through an
  issue, the contribution our CONTRIBUTING calls "the most valuable page-edit available on this
  project", never appears in it.

## other Creative guidebooks

* [Physics Travel Guide](https://physicstravelguide.com/): explains every concept at three depths.
  Jakob Schwichtenberg's wiki gives each concept an intuitive, a concrete and an abstract layer,
  with reading recommendations, "to lower the entry barrier to technical topics for laymen, students
  and researchers alike". It hasn't been updated since 2020, but the layers fit our range of
  readers, from Start Here's "No robotics background needed" to a graduate exam: a topic page could
  open with the intuition, carry the course resources, and close with where research stands now.
* [Introduction to A\*](https://www.redblobgames.com/pathfinding/a-star/introduction.html): builds an
  algorithm one small change at a time, with a demo for each change. In Amit Patel's Red Blob Games
  tutorial (2014, revised up to 2023) you drag the start and the goal and watch the frontier grow as
  breadth-first search turns into Dijkstra's algorithm, greedy best-first search and finally A\*,
  with side-by-side comparisons. It is the model for a Control & Planning demo, or simply the link
  for A\* on that page; one change at a time is also how Start Here gets from the Bayes filter to
  the particle filter.
* [Up and Down the Ladder of Abstraction](https://worrydream.com/LadderOfAbstraction/): shows a
  control law's behavior for every parameter at once. Bret Victor's 2011 interactive essay follows
  a car that must stay on a road with a simple steering rule: the reader first drags time with a
  slider, then sees the whole trajectory at once, then the trajectories for a range of turning rates
  and a plot of the outcome against that rate, and can point at any curve to step back down to a
  single run. It is a ready-made design for a path-following or pure-pursuit demo: not one run with
  one gain, but every gain at once. More in this spirit is collected at
  [Explorable Explanations](https://explorabl.es/).
* [GPS](https://ciechanow.ski/gps/): builds intuition for a hard system out of everyday objects.
  Bartosz Ciechanowski's 2022 article uses dozens of interactive 3D demos to build GPS up from
  measuring tapes and time of flight to receiver clock bias and pseudoranges, and only then to
  satellites, orbits and signals. Our GNSS page goes as far as RTK, double differencing and LAMBDA;
  this is the intuition to put in front of it, and its order (the clock problem before the
  satellites) suits any explanation of GNSS.
* [How a Kalman filter works, in pictures](https://www.bzarg.com/p/how-a-kalman-filter-works-in-pictures/):
  explains the filter in colored pictures before matrices. Tim Babb's 2015 post starts from a robot
  in the woods that combines a rough GPS fix with its own motion prediction, and draws every step as
  colored Gaussian blobs, with the same colors in the equations, assuming only "a basic
  understanding of probability and matrices". The color coding carries over to our pages: MathJax
  can color the prediction and measurement terms of an equation to match the curves in our light
  and dark figures.
* [Seeing Theory](https://seeing-theory.brown.edu/): makes probability something you can play with.
  Daniel Kunin's visual introduction to probability and statistics, built with D3.js as an
  undergraduate project at Brown, runs in six chapters from basic probability to Bayesian inference
  and regression, in English, Chinese and Spanish. It is archived now, but it is still the
  friendliest way into the probability that our Math & Probability page and Lesson 1 rely on, and
  each chapter is a handful of small visualizations rather than one big demo, a size we could match.
* [A Visual Exploration of Gaussian Processes](https://distill.pub/2019/visual-exploration-gaussian-processes/):
  lets the reader build a Gaussian process by hand. Jochen Görtler, Rebecca Kehlbeck and Oliver
  Deussen (University of Konstanz) wrote it for *Distill* in 2019: readers drag handles to condition
  a Gaussian, move sliders to change kernel parameters, click to add training points and hover over
  the covariance matrix to see each point's influence. Gaussian processes open our Machine Learning
  page, and this is the visual way in that the textbook chapters listed there can't give. The same
  journal published [Research Debt](https://distill.pub/2017/research-debt/) (2017), whose line
  "Research debt is the accumulation of missing interpretive labor" is the case for this guidebook,
  worth quoting in CONTRIBUTING next to "The value here is *curation*".
* [The Nature of Code](https://natureofcode.com/autonomous-agents/): puts code you can edit and run
  next to every explanation. Daniel Shiffman's book is free to read online under Creative Commons,
  and each example is a live p5.js sketch on the page, with Reset and Pause buttons and an "Open in
  Web Editor" link. The Autonomous Agents chapter builds Craig Reynolds's steering behaviors (seek
  and arrive, flow fields, path following, flocking), with exercises along the way, and its path
  following is a gentle lead-in to pure pursuit.
* [Rerun web viewer](https://rerun.io/docs/howto/integrations/embed-web): not a guidebook, but the
  piece that would put real robot data inside one. The open-source viewer for robotics and vision
  recordings can be embedded in a web page, as an iframe pointing at a recording file or through the
  `@rerun-io/web-viewer` package, with a light or dark theme. A recorded run of a real robot (lidar
  scans, poses, camera frames) could sit inside the Mapping or SLAM page for readers to scrub
  through and toggle, with nothing to install.
* [Thing Explainer](https://xkcd.com/thing-explainer/): explains complicated machines with drawings
  and only the thousand most common English words. Randall Munroe's 2015 book labels large drawings
  of everything from datacenters ("computer buildings") to airliner cockpits and cells in plain
  words. Writing each topic's one-line summary under the same rule would test the opening sentence
  our `TEMPLATE.md` asks for, and a field robot drawn and labeled the same way would make a poster
  for club events.
* [Google Chrome comic](https://www.google.com/googlebooks/chrome/): explains a software architecture
  as a story. For Chrome's 2008 launch, Scott McCloud turned the engineers' own explanations ("Words
  by the Google Chrome team") into a comic under a Creative Commons license, including why every tab
  runs as its own process, so that one crash doesn't take down the rest. ROS 2 builds on a similar
  idea, a robot's software split into nodes that talk over topics, and a few drawn pages could walk
  a newcomer through a navigation stack (sensors, localization, planner, controller) on their first
  day.
* [Wizard Zines](https://wizardzines.com/): turns intimidating command-line tools into friendly
  drawings. Julia Evans's illustrated "programming zines" cover Linux, Git, networking and
  debugging, 21 titles of which 6 are free, with cheat sheets such as the one for "How Git Works"
  given away as posters. A one-page drawn cheat sheet for the first week of MoRo (shell, Git, Python
  environments, ROS 2 commands) would work on the site and printed at club events.
* [How To Remember Anything Forever-ish](https://ncase.me/remember/): teaches a study technique by
  making you use it while you read. Nicky Case's 2018 interactive comic explains spaced repetition
  with playable simulations of the forgetting curve and a Leitner box, and ends with a 64-day review
  calendar and a printable box to build. Our "Check yourself" questions and the State Estimation
  checkpoints, turned into flashcards on such a schedule, would be revision for the MoRo exams.
* [Learn Git Branching](https://learngitbranching.js.org/): makes Git's invisible commit graph
  visible. It is "a git repository visualizer, sandbox, and a series of educational tutorials and
  challenges", where the commit tree redraws as you type and each level counts how few commands you
  needed (about 34,000 stars, MIT). [Oh My Git!](https://ohmygit.org/) teaches the same as a card
  game played on a real Git, made in Germany by bleeptrack and blinry with Prototype Fund money
  from the federal research ministry (2020–21). Either is the practice step for the Git part of a
  first-day guide.
* [Hack Club Jams](https://jams.hackclub.com/): packages a lesson so that any member can teach it.
  The 26 "collaborative coding workshops" from Hack Club's network of student-led clubs can be
  filtered by length (30 or 60 minutes) and difficulty, and a jam such as the
  [Hacker Card](https://jams.hackclub.com/jam/hacker-card) comes with a presentation, a recorded
  walkthrough, a poster and a step-by-step guide, edited on GitHub. A Start Here lesson packaged the
  same way (slides, video, poster, guide, one hour) is a workshop any member could run, and its
  recording covers the BACKLOG's tutorial-workshop item.
* [Advent of Code](https://adventofcode.com/): brings people back every day with one small puzzle.
  Eric Wastl's December calendar has run since 2015, "for a variety of skill levels" and solvable
  "in any programming language you like"; since 2025 it has 12 days instead of 25 and no global
  leaderboard, only private ones shared within a group. An Advent of Robotics on the club Discord,
  a small localization or planning puzzle a day built on `examples/`, would bring people back to the
  guidebook, and the 2025 changes are worth copying: short, and no public ranking.
