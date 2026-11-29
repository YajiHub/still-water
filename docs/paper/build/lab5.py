"""Builds docs/paper-lab5.docx (ITSD 85 Lab 5 paper).

Everything comes from the repository, the session notes in docs/sessions/, the save file and the test runs of
29 Nov 2026. No outside playtest was run, so the paper reports developer testing only and says so; never add
invented tester data.
"""
from pathlib import Path
from ieee import Paper

HERE = Path(__file__).parent
REPO = HERE.parents[2]
SHOTS = REPO / "docs/screenshots"
OUT = Path(__import__("os").environ.get("PAPER_OUT_DIR", HERE.parents[1])) / "paper-lab5.docx"

d = Paper()
d.title(
    "Design and Evaluation of Still Water: A Level-Based Mobile Horror Platformer with Offline and Online Multiplayer",
    [
        "Jopur Jay Montecillo II",
        "ITSD 85, Section 4C, Department of Information Technology",
        "College of Information Sciences and Computing, Central Mindanao University, Musuan, Bukidnon, Philippines",
    ],
)

d.abstract(
    "Mobile horror games usually rely on jump scares, while mobile platformers rarely give the player a reason to move "
    "carefully. Still Water joins the two: the player memorizes a path of glowing platforms, then crosses a flooded "
    "hall by running and jumping, and every fall into the water makes a splash that a blind creature, the Listener, "
    "hunts by sound. The game was built for Android with Unity 6.3 and has five levels that add moving, crumbling, "
    "one-way and fake platforms. Each level unlocks only after the previous one is cleared, and progress is saved on "
    "the phone. An offline solo campaign runs with no network code, and two to four players can race through all five "
    "rooms, either on two phones over a hotspot or over the internet on a Colyseus server whose state is "
    "authoritative. The game was evaluated by the developer in three ways: automated tests (175 server tests and 112 "
    "Unity EditMode tests, all passing), a walkthrough of the main screens and failure paths in the Unity Editor, and "
    "play sessions in the Editor and on an Android phone during development, which led to six recorded changes such as "
    "a 60 fps target. The developer cleared Levels 1–4 within their time limits. Seven of the ten requirements are "
    "shown by tests, screens or session notes; a phone force-close, an airplane-mode run and a full two-phone race "
    "are not yet recorded, and a playtest with outside players is still needed to judge enjoyment and difficulty.",
    "mobile game, level design, multiplayer, software testing, Unity, Colyseus",
)

d.h("Introduction")
d.p(
    "Horror works on a phone when the player feels responsible for what happens next. Many mobile horror titles "
    "frighten the player with sudden events, but the player's own choices matter little. Platformers, on the other "
    "hand, reward speed and seldom punish noise. Still Water asks one question: what if every mistake made a sound, "
    "and something in the room was listening? Many players report enjoying the fear that games create [1], and "
    "a threat that reacts to the player's own actions keeps the player responsible for it."
)
d.p(
    "The game was made for ITSD 85 Laboratory 5, which requires at least five levels, locked progression saved on the "
    "device, an offline mode playable in airplane mode, an online mode on two devices, and a structured playtest. This "
    "paper reports the design, the implementation, and the developer's evaluation of the game. It addresses three "
    "research questions:"
)
d.bullets([
    "*RQ1*: Does the game meet the ten minimum requirements (R1–R10) of the laboratory?",
    "*RQ2*: Do the rules for unlocking, stars, saving and the Listener behave as designed, offline and online?",
    "*RQ3*: Which problems did play on a real phone reveal during development, and what changed because of them?",
])
d.p(
    "The contributions are a complete level-based horror platformer with an offline campaign and two kinds of "
    "multiplayer, a server-authoritative co-op race built on free tools, and an evaluation that ties each requirement "
    "to its evidence or marks it as not yet shown. The project was built by one student."
)

d.h("Related Work")
d.p(
    "Fullerton describes playtesting as the core of an iterative design process, in which a prototype is played, "
    "observed and changed until it meets its goals [2]. Several instruments measure what players experience. The "
    "GameFlow model adapted flow theory into eight elements, including concentration, challenge and clear goals [3]. "
    "The Game User Experience Satisfaction Scale (GUESS) includes usability, narrative, enjoyment and audio "
    "aesthetics among its factors [4], and the Player Experience Inventory separates functional "
    "consequences, such as ease of control, from psychosocial ones, such as mastery and curiosity [5]. The 15-item form "
    "prepared for this project from the lab handout covers similar ground in a shorter form suited to a classroom playtest."
)
d.p(
    "Level progression and unlocking are commonly explained through self-determination theory: games are motivating "
    "when they satisfy needs for competence, autonomy and relatedness [6]. Unlocking the next level after a clear is a "
    "direct signal of competence, which is why every level in Still Water must be cleared before the next opens. For mobile games, Korhonen and Koivisto proposed playability "
    "heuristics in three groups, game usability, mobility and gameplay, and validated them in expert evaluations of "
    "five mobile games [7]."
)
d.p(
    "Horror research shows that fear can be enjoyable: in a survey of college students, Lynch and Martins found that "
    "44.1% of the students surveyed enjoyed feeling scared by games [1]. For networked play, Claypool and Claypool showed that "
    "the tolerable delay depends on the type of action [8], and Liu *et al.* classified more than 80 latency "
    "compensation techniques, including client prediction [9]. The choice between peer hosting and a dedicated server "
    "is a trade-off between cost and authority: a dedicated server decides results in one place and can reject "
    "impossible moves. Still Water uses both: a phone can host a local match, and an internet match runs on a Colyseus "
    "room [10] on the free tier of Render [11]. Unlike the games in these studies, Still Water makes sound the main "
    "risk the player manages, and it shares one level set between offline, local and online play."
)

d.h("Game Design")
d.hh("Core mechanic and rules")
d.p(
    "Each level starts with a goal banner and, in most levels, a Reveal: the camera looks down on the pool and the safe "
    "platforms glow one after another. The player then crosses in first or third person with a virtual joystick and a "
    "Jump button (Fig. 1 shows the screen flow). Fake platforms look the same as safe ones but sink. Falling in makes a "
    "splash; the Listener swims toward the last sound it heard, and the player must climb out before it arrives. "
    "Reaching the exit door wins; being caught in the water or running out of time loses. A loss plays a short close-up "
    "of the Listener before the result screen, which offers Retry and Menu, and a win also offers Next."
)
d.figure(HERE / "lab5-fig1-flow.png",
         "Screen flow. The title page is also the mode select. Online and local errors end on a message and return to "
         "the menu, never a crash.")
d.hh("Levels and unlocking")
d.p(
    "Table I lists the five levels. Each adds a new mechanic or makes an old one harder, and the time limit and par "
    "time come from each level's configuration asset. Level n+1 opens only after Level n is cleared. A win earns one "
    "star; a second star requires at most one splash; the third requires no splashes and a time under par."
)
d.table(
    "Level plan",
    [
        ["Level", "What is new or harder", "Limit (par)"],
        ["1 Shallow End", "Wide platforms, short gaps, slow Listener", "120 s (60 s)"],
        ["2 Deep End", "Wider gaps, faster Listener", "110 s (55 s)"],
        ["3 Current", "Moving ferries, bigger map", "180 s (95 s)"],
        ["4 Undertow", "Crumbling and one-way tiles; instant reaction", "200 s (120 s)"],
        ["5 The Drain", "All mechanics, biggest map, fastest Listener", "220 s (140 s)"],
    ],
    widths=[0.8, 1.85, 0.75],
)
d.p(
    "The Listener's behavior is data, not code. Table II shows its tuning per level. The client reads it from each level's "
    "configuration asset and the server from a JSON file, and an EditMode test checks that the two match. From Level 2 "
    "on, it reacts to a splash at once, and every splash after the first makes it hunt 10% faster for the rest of the "
    "level, so careless play becomes harder to recover from. In Levels 4 and 5 it drifts slowly while roaming, which makes the room quiet until a mistake."
)
d.table(
    "Listener tuning per level",
    [
        ["Level", "Roam (m/s)", "Reaction delay (s)", "Hunt (m/s)", "Per splash"],
        ["1", "3", "0.6", "8", "+10%"],
        ["2", "3", "0", "11", "+10%"],
        ["3", "3", "0", "14", "+10%"],
        ["4", "1", "0", "18", "+10%"],
        ["5", "1", "0", "20", "+10%"],
    ],
    widths=[0.45, 0.65, 0.9, 0.65, 0.65],
)
d.figure(SHOTS / "unity-play.jpg",
         "Level 3 in the final build (Unity Editor, Android target, landscape): timer and splash count at the top, "
         "pause at the top left, joystick on the left and the Jump button on the right.")
d.hh("Offline and online modes")
d.p(
    "Offline play is the solo campaign; the Listener is the computer-controlled opponent, and no network code runs in "
    "this mode. Multiplayer is a real-time co-op race for two to four players through all five rooms joined end to end. "
    "Players score points for each door and for their finishing place, lose points for splashes and catches, and earn a "
    "team bonus if everyone finishes in time. Each room has its own Listener; a caught player restarts at the start of "
    "that room. A PUSH button shoves a nearby player. In Local Multiplayer one phone hosts over a hotspot and the other "
    "joins by IP address, with no internet needed. In Online mode every phone connects to the server. Multiplayer "
    "results never change offline unlocks."
)
d.hh("Art and sound")
d.p(
    "The setting is a liminal “poolroom”: pale tiled halls, still water, harsh light and fog. The Listener's "
    "model and animations and all of the music were made for this project with Python scripts in Blender and in code. "
    "Player bodies and animations are CC0 assets by Quaternius with original clothing and textures; pool tiles are CC0 "
    "from ambientCG; and the splash sound is credited in CREDITS.md."
)

d.h("Implementation")
d.hh("Engine, structure and tools")
d.p(
    "The client was built with Unity 6.3 LTS and the Universal Render Pipeline in C# [12], and exported as an Android "
    "APK in fixed landscape orientation. The handout recommends Godot; Unity was used instead, which the instructor "
    "allows when the game has a frontend and a backend and meets the requirements. Fig. 3 shows the architecture. One reusable "
    "`LevelController` runs every level; the differences between levels live in `LevelConfig` assets and in level "
    "layouts generated by a seeded script, so no gameplay number is hard-coded. Game rules that do not need a scene, "
    "such as unlocking, stars and Listener tuning, are pure functions covered by EditMode tests."
)
d.figure(HERE / "lab5-fig2-arch.png",
         "Architecture. Offline play touches only the save file; multiplayer connects to a host phone or a Colyseus server.")
d.hh("Saving and unlocking")
d.p(
    "Progress is stored as `save.json` in the app's private folder (`Application.persistentDataPath`). It holds one "
    "record per level: whether it was cleared, the best star count and the best time. Listing 1 shows the unlock rule "
    "and the save on a win. The save is written before the result screen appears, and it is written to a temporary "
    "file that then replaces the old one, so closing the app during a save cannot corrupt progress. A missing or "
    "broken file falls back to a fresh save instead of crashing."
)
d.listing(
    "Listing 1. Unlock rule and save on a win (C#, abridged).",
    """static bool IsUnlocked(string id,
    IReadOnlyList<string> order,
    IReadOnlyList<LevelRecord> records) {
  int i = IndexOf(order, id);
  if (i == -1) return false;
  if (i == 0) return true;          // Level 1
  var prev = FindRecord(records, order[i - 1]);
  return prev != null && prev.cleared;
}
static int Stars(int splashes, float t, float par) {
  int s = 1;                            // cleared
  if (splashes <= 1) s++;
  if (splashes == 0 && t <= par) s++;
  return s;
}
static void RecordWin(LevelConfig lv, int stars,
                      float time) {
  var best = MergeBest(RecordFor(lv), lv.id,
                       stars, time);   // never lowers
  Save.levels.RemoveAll(r => r.id == lv.id);
  Save.levels.Add(best);
  SaveSystem.Save(Save, persistentDataPath);
}""",
)
d.hh("Networking and who decides the winner")
d.p(
    "Online play uses Colyseus, an open-source Node.js framework for room-based multiplayer [10], written in TypeScript. "
    "Clients send their position 15 times per second plus events such as ready and push. The server validates each move "
    "against maximum horizontal and vertical speeds, runs every Listener, decides catches, scores and places, and sends "
    "snapshots at 10 Hz; clients interpolate other players and predict the Listeners between snapshots [9]. Because "
    "only the server decides results, a modified or lagging phone cannot award itself a win. The free Render instance "
    "sleeps after 15 minutes without traffic [11], so the client first polls the server's health endpoint for up to "
    "90 s while showing a message, then joins over a secure WebSocket. In Local Multiplayer the host phone plays the "
    "server's role over its Wi-Fi hotspot [13]. If the connection fails or drops before the race ends, the player sees a message such as "
    "“Disconnected from server” and returns to the multiplayer menu."
)
d.p(
    "The server's automated tests run on every pull request in a GitHub Actions pipeline [14], which also deploys the "
    "server automatically (Laboratory 6). The client's rules are covered by Unity EditMode tests."
)

d.h("Evaluation Method")
d.p(
    "No playtest with outside players was run for this paper. The game was evaluated by the developer with the methods "
    "below, which check whether it works as designed but not whether other players enjoy it."
)
d.hh("Automated tests")
d.p(
    "On 29 November 2026 the server suite was run with `npm test` (Node.js 24, `node:test`) and the client suite with "
    "the Unity Test Runner in EditMode. The server tests cover movement validation, the race and co-op circuit rules, "
    "scoring and level data. The client tests cover unlocking, stars and saving, jumps, sinking and ferry platforms, the "
    "Listener's rules and look, level layouts, and network snapshots. One test checks that the Listener tuning in the "
    "client's level assets equals the server's JSON copy."
)
d.hh("Walkthrough of screens and failure paths")
d.p(
    "On the same day the screens in Appendix G were opened in Play mode in the Unity Editor with the Android target and a landscape "
    "Game view, following the screen flow in Fig. 1. To check locking, the save file was replaced for the session with "
    "one that held clears for Levels 1 and 2 only, and restored afterwards. A loss was produced by walking off the "
    "first platform of Level 3 and waiting in the water. A failed local join was produced by entering an unused host "
    "address, and an online match was started with Quick Match on the free Render server. Each result was captured "
    "as a screenshot (Fig. 4 and Appendix G)."
)
d.hh("Development play sessions")
d.p(
    "During development the developer played new builds in the Editor and, for some of them, on a mid-range Android "
    "phone, and wrote the number of tries, the frame rate shown on screen and any problem into dated session notes "
    "kept in the repository (4–16 November 2026). Some sessions planned for the phone, such as a full win, catch and "
    "force-close loop, were deferred and not recorded. The best time and stars of each level come from the game's own save file. "
    "This is the kind of informal, in-house playtesting that small developers often rely on when formal sessions with "
    "outside players are hard to arrange [15]."
)

d.h("Results")
d.hh("Automated tests")
d.p(
    "All 175 server tests in 25 suites and all 112 EditMode tests in 14 fixtures passed (Table III). The server suite "
    "took 23 s and the EditMode suite 0.32 s."
)
d.table(
    "Automated test results, 29 November 2026",
    [
        ["Suite", "What it covers", "Tests", "Passed"],
        ["Server (node:test)", "Movement checks, race and circuit rules, scores, levels", "175", "175"],
        ["ProgressRules, SaveSystem", "Unlocking, stars, best records, save file", "22", "22"],
        ["Jump, Sink, Ferry rules", "Jumping, sinking and moving platforms", "44", "44"],
        ["Listener rules, look, tuning", "Hunting, catches, splash speed-up, parity", "26", "26"],
        ["Layouts, snapshots, other", "Level layouts, network snapshots, look, smoke", "20", "20"],
    ],
    widths=[1.0, 1.65, 0.38, 0.42],
)
d.hh("Requirements and failure paths")
d.p(
    "Appendix B maps each requirement to its evidence. Level Select listed "
    "Levels 4 and 5 as “Locked” when only two levels were cleared (Fig. 4a). Level 3 opened with its goal banner "
    "(Fig. 4b). A fall raised the splash count and changed the Jump button to CLIMB (Fig. 4c); staying in the water "
    "triggered the catch close-up (Fig. 4d) and the result screen with Retry and Menu (Fig. 4e). The pause menu "
    "offered Resume, Retry, Sound and Menu. Joining an unused host address ended within 15 s with the message "
    "“Connection timed out. Check the host address and hotspot.” and the game kept running. Quick Match reached the "
    "Render server and opened the co-op lobby with one of four players (Fig. 4f). The Editor "
    "showed 58–60 fps on the development laptop."
)
d.figure(HERE / "lab5-fig3-screens.jpg",
         "Screens captured in Play mode in the Unity Editor on 29 November 2026 (Android target, landscape).",
         max_h_in=4.6)
d.hh("Findings from development play")
d.p(
    "Table IV lists the problems that play on the phone and in the Editor revealed, with the change made for each. "
    "The developer cleared Levels 1–4 within their limits (Table V); Level 5 had no recorded clear in the save file."
)
d.table(
    "Problems found in development play and the changes made",
    [
        ["Found (date)", "Change", "Result"],
        ["Phone ran at 30 fps, Android's default (4 Nov)", "Target 60 fps at start-up", "55–60 fps while moving"],
        ["Quick taps cut jumps short (4 Nov)", "Low-jump multiplier 2.5 → 1.5", "Not re-measured"],
        ["First phone test of the dark look (4 Nov)", "Brightened; headlamp and lamp grid (5 Nov)", "Not re-measured"],
        ["Level 2 first layout: 2–3 tries (5 Nov)", "Retuned: 50 tiles, gaps 2.2–2.7 m, limit 110 s", "★★★ in 43 s"],
        ["Generated Level 3 “very easy” (6 Nov)", "Made harder, then hand-tuned (max gap 3.1 m)", "3–4 tries"],
        ["Level 4 missing on the phone (6 Nov)", "Added the scene to the build list", "Not re-checked"],
    ],
    widths=[1.3, 1.25, 0.9],
)
d.table(
    "Developer's best clears from the save file",
    [
        ["Level", "Time limit (par)", "Best time", "Stars"],
        ["1 Shallow End", "120 s (60 s)", "22.2 s", "3"],
        ["2 Deep End", "110 s (55 s)", "17.1 s", "3"],
        ["3 Current", "180 s (95 s)", "87.7 s", "2"],
        ["4 Undertow", "200 s (120 s)", "78.8 s", "3"],
        ["5 The Drain", "220 s (140 s)", "not recorded", "–"],
    ],
    widths=[1.0, 1.0, 0.8, 0.5],
)

d.h("Discussion")
d.p(
    "*RQ1:* Seven requirements (R1–R4 and R8–R10) are shown by a test, a captured screen or a session note. For R5–R7 "
    "the rules are tested, but a force-close on the phone, an airplane-mode run and a complete race between two "
    "phones were not recorded (Appendix B). *RQ2:* The rules behaved as designed in every automated test, and the failure paths ended in a "
    "message rather than a crash. Because unlocking, stars and saving are pure functions with their own tests, a "
    "change to a level cannot break them unnoticed. *RQ3:* Play on the phone found problems that the Editor hid: the "
    "default 30 fps, jumps cut short by quick taps, and a scene left out of the build list. Each was fixed, but only "
    "the frame-rate fix has a recorded re-check on the phone. The developer's times sit well under every time limit, which is expected from someone who "
    "built the levels; a first-time player will need more tries."
)
d.p(
    "Several design decisions shaped these results. Sharing one level set between solo, local and online play kept the "
    "five rooms consistent, but every change to a level had to be checked in all three modes. Keeping results on the "
    "server or host phone made scoring fair and simple to test, at the cost of a sleeping free server that needs up to "
    "90 s to wake. The control layout can be edited because no single touch scheme suits every player: in a "
    "12-participant study of four movement interfaces on Android, directional buttons produced far less off-path "
    "movement than a soft joystick [16]."
)
d.p(
    "The evaluation has clear limits. Every session was played by the developer, who knows the safe paths, so the "
    "results say little about how fun, clear or hard the game is for new players, which is what instruments such as "
    "GameFlow [3] and GUESS [4] measure. The walkthrough ran in the Editor, not on a phone, and phone frame rates were "
    "read from the on-screen counter, not logged. Only Android was tested, and the phones used were not logged by model."
)

d.h("Conclusion and Future Work")
d.p(
    "Still Water implements five levels of rising difficulty, saved progression, an offline campaign, and "
    "multiplayer for two to four phones decided by an authoritative host or server, and 287 automated tests confirm "
    "its rules. The next steps are the missing phone checks for R5–R7 and a playtest with five or more outside players using the 15-item "
    "form in Appendix D, followed by fixes and a retest. Other future work includes a tutorial, adjustable text size, "
    "logged frame rates on more phones, and the planned offline rival."
)

d.h("Acknowledgment")
d.p(
    "The author thanks the ITSD 85 instructor for the laboratory design. AI tools were used in this work: Claude "
    "(Anthropic) and ChatGPT (OpenAI) assisted with writing and reviewing code, art-generation scripts and "
    "documentation, and Claude drafted this paper from the repository and the author's notes. The author reviewed and "
    "is responsible for all content."
)

d.references([
    "T. Lynch and N. Martins, “Nothing to fear? An analysis of college students' fear experiences with video "
    "games,” *J. Broadcast. Electron. Media*, vol. 59, no. 2, pp. 298–317, 2015, doi: 10.1080/08838151.2015.1029128.",
    "T. Fullerton, *Game Design Workshop: A Playcentric Approach to Creating Innovative Games*, 4th ed. Boca Raton, FL, "
    "USA: CRC Press, 2018.",
    "P. Sweetser and P. Wyeth, “GameFlow: A model for evaluating player enjoyment in games,” *Comput. "
    "Entertain.*, vol. 3, no. 3, 2005.",
    "M. H. Phan, J. R. Keebler, and B. S. Chaparro, “The development and validation of the Game User Experience "
    "Satisfaction Scale (GUESS),” *Human Factors*, vol. 58, no. 8, pp. 1217–1247, 2016.",
    "V. Vanden Abeele, K. Spiel, L. Nacke, D. Johnson, and K. Gerling, “Development and validation of the player "
    "experience inventory: A scale to measure player experiences at the level of functional and psychosocial "
    "consequences,” *Int. J. Hum.-Comput. Stud.*, vol. 135, Art. no. 102370, 2020, doi: 10.1016/j.ijhcs.2019.102370.",
    "R. M. Ryan, C. S. Rigby, and A. Przybylski, “The motivational pull of video games: A self-determination "
    "theory approach,” *Motivation and Emotion*, vol. 30, no. 4, pp. 344–360, 2006.",
    "H. Korhonen and E. M. I. Koivisto, “Playability heuristics for mobile games,” in *Proc. 8th Conf. "
    "Human-Comput. Interact. Mobile Devices Services (MobileHCI)*, 2006, pp. 9–16, doi: 10.1145/1152215.1152218.",
    "M. Claypool and K. Claypool, “Latency and player actions in online games,” *Commun. ACM*, vol. 49, no. "
    "11, pp. 40–45, 2006.",
    "S. Liu, X. Xu, and M. Claypool, “A survey and taxonomy of latency compensation techniques for network computer "
    "games,” *ACM Comput. Surv.*, vol. 54, no. 11s, Art. no. 243, 2022, doi: 10.1145/3519023.",
    "Colyseus, “Colyseus documentation.” [Online]. Available: https://docs.colyseus.io/ (accessed Nov. 29, 2026).",
    "Render, “Deploy for free,” Render Docs. [Online]. Available: https://render.com/docs/free (accessed Nov. 29, 2026).",
    "Unity Technologies, “Unity 6.3 user manual,” 2025. [Online]. Available: "
    "https://docs.unity3d.com/6000.3/Documentation/Manual/ (accessed Nov. 29, 2026).",
    "Android Developers, “Local-only Wi-Fi hotspot,” 2026. [Online]. Available: "
    "https://developer.android.com/develop/connectivity/wifi/localonlyhotspot (accessed Nov. 29, 2026).",
    "T. Kinsman, M. Wessel, M. A. Gerosa, and C. Treude, “How do software developers use GitHub Actions to automate "
    "their workflows?” in *Proc. IEEE/ACM 18th Int. Conf. Mining Softw. Repositories (MSR)*, 2021, pp. 420–431.",
    "A. Denisova, S. Bromley, P. Mirza-Babaei, and E. D. Mekler, “Towards democratisation of games user research: "
    "Exploring playtesting challenges of indie video game developers,” *Proc. ACM Hum.-Comput. Interact.*, vol. 8, "
    "no. CHI PLAY, Art. no. 343, 2024, doi: 10.1145/3677108.",
    "E. Bestard Lorigados, I. S. MacKenzie, and M. Baljko, “Movement control methods for mobile devices: An empirical "
    "study of displacement interfaces,” in *HCI in Games (HCII 2022)*, LNCS 13334. Cham, Switzerland: Springer, 2022, "
    "pp. 3–21, doi: 10.1007/978-3-031-05637-6_1.",
])

# ---------------- Appendix ----------------
d.appendix("Appendix (not counted in page length)")
d.h("A. Links")
d.bullets([
    "Repository: https://github.com/YajiHub/still-water (shared with Lab 6). GDD: docs/GDD.md; credits: docs/CREDITS.md.",
    "Release with the APK: [[https://github.com/YajiHub/still-water/releases/tag/lab5-v1.0 (to be created)]]",
    "Demo video (2–3 min, Levels 4–5 and an online match): [[Google Drive or unlisted YouTube link]]",
    "Online server: https://still-water-server.onrender.com (free tier; wakes in up to 90 s).",
])
d.h("B. Requirement checklist (R1–R10)")
d.table("Table A-I. How the game meets each minimum requirement, and the evidence", [
    ["#", "Requirement", "How Still Water meets it", "Shown by", "Not yet shown"],
    ["R1", "5+ levels, each harder or different", "Five levels (Table I)", "Tables I, V; Fig. A-2", "A recorded clear of Level 5"],
    ["R2", "Clear goal per level", "Goal banner at level start", "Fig. A-3", "–"],
    ["R3", "Win/lose + result screen with Retry/Next/Menu", "Door = win; caught or time up = lose; stars", "Fig. A-7; Editor win (5 Nov note); tests", "Win screen capture"],
    ["R4", "Level n+1 locked until n cleared", "Level Select shows “Locked”", "Fig. A-2; ProgressRules tests", "–"],
    ["R5", "Progress survives closing the app", "save.json written before the Result screen", "SaveSystem tests", "Force-close on a phone"],
    ["R6", "Offline mode in airplane mode", "Solo campaign; no network code", "Design rule; solo play", "Airplane-mode run"],
    ["R7", "Online match on two devices", "Local Multiplayer (hotspot) and Online (Colyseus), 2–4 players", "Fig. A-12, A-14; server tests", "Complete two-phone race"],
    ["R8", "Mode select + clear error if server unreachable", "Title = Solo / Local / Online; error message, back to menu", "Fig. A-1, A-13", "–"],
    ["R9", "Real phone, fixed orientation, touch", "Android APK, landscape, joystick + buttons, editable layout", "Phone sessions (Appendix C)", "–"],
    ["R10", "Title, pause, sound on/off, readable text", "Pause: Resume/Retry/Sound/Menu; Sound in Settings", "Fig. A-6, A-9", "–"],
], widths=[0.35, 1.55, 2.0, 1.45, 1.15], size=8.5)
d.p("Accepted deviations: solo developer; Unity and Colyseus instead of Godot and Nakama; co-op race for 2–4 "
    "players instead of 1-vs-1; no separate offline AI rival (the Listener is the computer opponent); locked levels "
    "show the word “Locked” instead of an icon; the repository is shared with Lab 6.", indent=0, after=4)
d.h("C. Development test log")
d.p("Phone and Editor sessions recorded in the repository's session notes (docs/sessions/). Phone: one mid-range "
    "Android phone, installed with Build And Run. Frame rates were read from the on-screen counter.", indent=0, after=2)
d.table("Table A-II. Development test log", [
    ["Date", "Where", "What was played", "Observed"],
    ["4 Nov", "Phone", "Movement prototype, touch controls, both cameras", "30 fps default → 55–60 fps after the 60 fps target; jumps cut short by quick taps"],
    ["5 Nov", "Editor", "Level 1 core loop", "Win → 3 stars → save.json written (17.95 s); phone run of the loop deferred"],
    ["5–6 Nov", "Not recorded", "Levels 1–3", "Level 1: 2–4 tries; Level 2: 2–3 tries, then retuned, ★★★ in 43 s; generated Level 3 “very easy”, hand-tuned: 3–4 tries"],
    ["6 Nov", "Phone", "Levels 2–3", "Level 2: 55–60 fps; Level 3 “good”, no fps recorded"],
    ["6 Nov", "Editor, Phone", "Level 4", "Cleared in the Editor; missing from the phone build until the build list was updated"],
    ["7 Nov", "Phone", "Levels 3–4 before the visual pass", "Lowest fps in the dark look used in every level: Level 3 about 58, Level 4 about 50; not measured after"],
    ["16 Nov", "Editor, Phone", "New Listener, player bodies, settings, co-op race", "Listener facing, size and catch adjusted between rounds"],
    ["29 Nov", "Editor", "Walkthrough of all screens and failure paths", "All checks passed (Section VI); 58–60 fps in the Editor"],
], widths=[0.5, 0.85, 2.0, 3.15], size=8.5)
d.h("D. Feedback form for the outside playtest (prepared, not yet used)")
items = [
    "The game was fun to play.",
    "I understood the goal of each level without help.",
    "The touch controls were easy and responsive.",
    "Each level felt a little harder than the last, but fair.",
    "Unlocking the next level made me want to keep playing.",
    "The win/lose result screen clearly showed how I did.",
    "Offline mode worked smoothly.",
    "Joining an online match was easy.",
    "The online match felt responsive.",
    "The graphics were clear and attractive.",
    "The sound and music fit the game.",
    "Text and buttons were easy to read and tap.",
    "The game ran without crashes or freezes.",
    "I would play this game again.",
    "I would recommend this game to a friend.",
]
d.p("Tester code: ____  Age range: ☐ under 18 ☐ 18–24 ☐ 25+  Plays mobile games: ☐ daily ☐ weekly ☐ rarely. "
    "Part A: rate each statement from 1 (strongly disagree) to 5 (strongly agree):", indent=0, after=2)
d.table("Table A-III. Part A statements", [["#", "Statement", "1", "2", "3", "4", "5"]] +
        [[i, s, "☐", "☐", "☐", "☐", "☐"] for i, s in enumerate(items, 1)],
        widths=[0.35, 4.2, 0.35, 0.35, 0.35, 0.35, 0.35], size=8.5)
d.p("Part B: (1) What did you like most? (2) What was the most frustrating or confusing moment? (3) Which level was "
    "too easy or too hard, and why? (4) Did anything not work as expected? (5) If you could change one thing, what "
    "would it be? (6) Overall rating, 1–5 stars.", indent=0, after=4)
d.h("E. Guide questions")
qa = [
    ("How does your level-unlocking system decide which levels are open, and where is that information stored on the phone?",
     "Level 1 is always open. Any other level is open only if the level before it in the catalog has a saved record "
     "with cleared = true (`ProgressRules.IsUnlocked`, Listing 1). Records are kept in `save.json` in the app's "
     "private folder (`Application.persistentDataPath`); each holds the level id, cleared, best stars and best time. "
     "The file is written before the result screen, through a temporary file, so force-closing the app keeps the unlock."),
    ("What happens in your game if the internet drops in the middle of an online match? How did you handle it?",
     "The client notices the closed connection and, unless the race had already finished, shows “Disconnected "
     "from server.” and returns to the multiplayer menu; in Local Multiplayer it shows “The other phone "
     "disconnected.” A failed join times out with a message that suggests checking the server address and hotspot "
     "(Fig. A-13). The game never freezes, and offline progress is not affected because multiplayer never writes unlocks."),
    ("Why should the host or server, not each phone, decide the winner of an online match?",
     "If each phone decided, two phones could disagree because of lag, and a modified client could claim a win. The "
     "server (or host phone) sees every player's validated position, runs the Listeners, and is the single source of "
     "truth for catches, scores and places, so every phone shows the same result and cheating is harder."),
    ("Which playtest finding surprised your team the most, and what did you change because of it?",
     "No outside playtest was run; the most surprising finding from development play was that the generated Level 3 "
     "felt “very easy”. It was made harder and then edited by hand, with a maximum gap of 3.1 m, and it "
     "took 3–4 tries afterwards. The lesson was that a layout that "
     "is valid on paper still has to be played to judge its difficulty."),
    ("Which statement in the feedback form scored lowest, and what would you do with one more week?",
     "The form has not been given to testers yet, so there are no scores. With one more week the author would run the "
     "form with at least five outside players on a phone, compute the mean and SD of each statement, fix the lowest "
     "item first, and retest the fix with two new players. The weakest point found so far is the frame rate on "
     "Level 4 (about 50 fps at its lowest before the visual pass, not measured since), which would be measured again "
     "on the release build."),
    ("Compare developing for Android and iOS: what did your platform choice make easier or harder?",
     "Android made testing easy and free: the APK installs directly on any phone, there is no limit on test devices, "
     "and it was built on Windows. A local hotspot on Android also made internet-free multiplayer possible. iOS would "
     "have needed a Mac and Xcode and a free Apple ID whose builds expire after seven days. The harder part of Android "
     "is the range of screen sizes and performance, which led to a layout based on the screen's safe area, an "
     "editable control layout, and a 60 fps target instead of Android's default of 30 fps."),
]
for i, (q, a) in enumerate(qa, 1):
    d.p(f"**{i}. {q}**", indent=0, after=1)
    d.p(a, indent=0, after=5)
d.h("F. Contribution log")
d.p("Solo project. All commits came from the author's GitHub account YajiHub and the author's own Git name. "
    "AI tool use is stated in the Acknowledgment. Commit history: https://github.com/YajiHub/still-water/commits/main",
    indent=0, after=4)
d.h("G. Screenshots")
d.p("Captured in Play mode in the Unity Editor on 29 November 2026 (Android build target, landscape Game view).",
    indent=0, after=4)
for name, cap in [
    ("unity-title", "Title page, which is also the mode select (Solo, Local Multiplayer, Online)."),
    ("unity-select", "Level Select with Levels 4 and 5 locked. Level 1's menu name reads “Level 1 CI/CD” in this "
                     "build (changed in commit 2a0fe91); its design name is Shallow End."),
    ("unity-banner", "Goal banner at the start of Level 3."),
    ("unity-play", "Level 3 during play."),
    ("unity-splash", "After a fall: splash count 1 and the CLIMB button."),
    ("unity-pause", "Pause menu: Resume, Retry, Sound and Menu."),
    ("unity-lose", "Result screen after the Listener caught the player."),
    ("unity-catch", "The catch close-up of the Listener that plays before the result screen."),
    ("unity-settings", "Settings: volume, look sensitivity, control layout, camera and character."),
    ("unity-credits", "Credits: engine, libraries and asset sources with their licenses."),
    ("unity-local", "Local Multiplayer: host or join by IP address over a hotspot."),
    ("unity-online", "Online co-op menu with the Render server address."),
    ("unity-error", "Joining an unused host address ends with a time-out message instead of a crash."),
    ("unity-lobby", "Online co-op lobby on the Render server, waiting for a second player."),
]:
    d.figure(SHOTS / f"{name}.jpg", cap, 4.6, max_h_in=3.3)
d.figure(SHOTS / "unity-editmode-tests.png", "Unity Test Runner: 112 EditMode tests in 14 fixtures passing.", 3.4,
         max_h_in=4.0)
d.save(OUT)
print("wrote", OUT)
