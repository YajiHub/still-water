"""Builds docs/paper/paper-lab5.docx (ITSD 85 Lab 5 paper).

Everything about the game comes from the repository. Playtest numbers do NOT exist yet: every value that must come
from real testers is a highlighted [fill-in]. Never replace them with invented data.
"""
from pathlib import Path
from ieee import Paper

HERE = Path(__file__).parent
REPO = HERE.parents[2]
OUT = HERE.parents[1] / "paper-lab5.docx"
F = "[[fill in]]"

d = Paper()
d.title(
    "Design and Player Evaluation of Still Water: A Level-Based Mobile Horror Platformer with Offline and Online Multiplayer",
    [
        "Jopur Jay Montecillo II",
        "ITSD 85, Section [[SECTION]] — [[School / College]]",
        "[[email address]]",
    ],
)

d.abstract(
    "Mobile horror games usually rely on jump scares, while mobile platformers rarely give the player a reason to move "
    "carefully. Still Water joins the two: the player memorizes a path of glowing platforms, then crosses a flooded "
    "hall by running and jumping, and every fall into the water makes a splash that a blind creature, the Listener, "
    "hunts by sound. The game was built for Android with Unity 6.3 and has five levels that add moving, crumbling, "
    "one-way and fake platforms. Each level unlocks only after the previous one is cleared, and progress is saved on "
    "the phone. An offline solo campaign runs with no network code, and two to four players can race through all five "
    "rooms together, either on two phones over a hotspot with one phone hosting, or over the internet on a free "
    "Colyseus server whose state is authoritative. The game was evaluated by [[n]] testers from outside the project, "
    "who played Levels 1–3 offline and one online match while thinking aloud, then rated 15 statements on a "
    "five-point scale. The overall mean rating was [[M = x.xx, SD = x.xx]]; the highest item was [[item, M]] and the "
    "lowest was [[item, M]]. [[Number]] issues were fixed and checked with [[n]] new testers. The results suggest that "
    "[[one-sentence conclusion from the data]].",
    "mobile game, level design, multiplayer, playtesting, Unity, user experience",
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
    "paper reports the design, the implementation, and an evaluation with players. It addresses three research questions:"
)
d.bullets([
    "*RQ1*: Does the level-unlocking system motivate players to continue? (form items 5 and 14, completion rates)",
    "*RQ2*: How usable are the offline and online modes on a real phone? (items 3, 7, 8, 9, 12 and 13)",
    "*RQ3*: Which design changes did playtest feedback lead to, and did they improve the retest results?",
])
d.p(
    "The contributions are a complete level-based horror platformer with an offline campaign and two kinds of "
    "multiplayer, a server-authoritative co-op race built on free tools, and the playtest findings with the changes "
    "they led to. The project was built by one student [[confirm: individual work approved by the instructor]]."
)

d.h("Related Work")
d.p(
    "Fullerton describes playtesting as the core of an iterative design process, in which a prototype is played, "
    "observed and changed until it meets its goals [2]. Several instruments measure what players experience. The "
    "GameFlow model adapted flow theory into eight elements, including concentration, challenge and clear goals [3]. "
    "The Game User Experience Satisfaction Scale (GUESS) includes usability, narrative, enjoyment and audio "
    "aesthetics among its factors [4], and the Player Experience Inventory separates functional "
    "consequences, such as ease of control, from psychosocial ones, such as mastery and curiosity [5]. The 15-item form "
    "used here, supplied by the lab handout, covers similar ground in a shorter form suited to a classroom playtest."
)
d.p(
    "Level progression and unlocking are commonly explained through self-determination theory: games are motivating "
    "when they satisfy needs for competence, autonomy and relatedness [6]. Unlocking the next level after a clear is a "
    "direct signal of competence, which RQ1 tests. For mobile games, Korhonen and Koivisto proposed playability "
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
d.figure(REPO / "docs/screenshots/hybrid-horror.jpg",
         "In-game view on an Android phone during development: glowing outlines mark platforms in the dark pool; the "
         "joystick is on the left and the Jump button on the right. [[Replace with a capture of the final build.]]")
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
    "APK in fixed landscape orientation. The handout recommends Godot; Unity was used instead "
    "[[confirm the instructor's approval]]. Fig. 3 shows the architecture. One reusable "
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
    "The server's 175 automated tests run on every pull request in a GitHub Actions pipeline [14], which also deploys the "
    "server automatically (Laboratory 6). The client compiles for Android and has 13 EditMode test files."
)

d.h("Evaluation Method")
d.p("[[This section describes the planned procedure. Edit it to match what was actually done before submitting.]]", indent=0, after=2)
d.hh("Participants")
d.p(
    "[[n]] players who were not involved in the project took part (Table III). [[Describe how they were recruited, e.g. "
    "classmates from other sections, friends, family.]] Testers are identified only by codes T1–T[[n]]."
)
d.table(
    "Participant profile",
    [
        ["Code", "Age range", "Plays mobile games", "Phone used"],
        ["T1", F, F, F],
        ["T2", F, F, F],
        ["T3", F, F, F],
        ["T4", F, F, F],
        ["T5", F, F, F],
    ],
    widths=[0.45, 0.8, 1.05, 1.1],
)
d.hh("Procedure and instrument")
d.p(
    "Each session took 15–20 minutes on a phone with a fresh install. The tester heard one sentence: “Please "
    "play as you normally would and say out loud what you are thinking.” The controls and the goal were not "
    "explained. Testers played Levels 1–3 offline, then one online match against the developer on a second phone. "
    "The developer observed silently, filled in the observation sheet, and helped only after a tester had been stuck "
    "for more than two minutes, recording any help given. Afterwards each tester completed the handout's feedback form: "
    "15 statements rated from 1 (strongly disagree) to 5 (strongly agree) and six open questions. The procedure "
    "followed the handout and common games user research practice, which small developers often have to adapt to "
    "limited time and resources [15]."
)
d.hh("Analysis and ethics")
d.p(
    "For each statement the mean (M) and sample standard deviation (SD) were computed; a mean below 3.5 marked a problem "
    "area. Means were read as strongly agree (4.20–5.00), agree (3.40–4.19), neutral (2.60–3.39), "
    "disagree (1.80–2.59) or strongly disagree (1.00–1.79). Per level, the completion rate and the mean "
    "number of attempts were computed from the observation sheets; a level below 60% completion or above four "
    "attempts on average was treated as too hard. Open answers were grouped into themes and counted. [[Every tester "
    "gave consent before playing; a parent or guardian consented for any tester under 18.]] No names, faces or "
    "phone numbers were recorded, in line with the Philippine Data Privacy Act of 2012 (RA 10173)."
)

d.h("Results")
d.hh("Ratings")
d.p(
    "Table IV lists the ratings. [[Summarize: overall mean, which items were at or above 4.20, which fell below 3.5.]]"
)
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
rows = [["#", "Statement", "M", "SD", "n"]] + [[i, s, "[[ ]]", "[[ ]]", "[[ ]]"] for i, s in enumerate(items, 1)]
d.table("Feedback form results (1–5 scale)", rows, widths=[0.25, 2.25, 0.35, 0.35, 0.25], size=7)
d.hh("Completion and observations")
d.p(
    "Fig. 4 shows the completion rate and mean attempts per level. [[Report each level, e.g. “Level 1 was "
    "cleared by 5 of 5 testers (M = 1.8 attempts); Level 3 by 3 of 5 (M = 4.2).”]] [[Name the places where "
    "testers got stuck, with quotes in quotation marks and tester codes, e.g. (T3).]]"
)
d.placeholder_figure("Completion rate (bars) and mean attempts (line) for Levels 1–3.",
                     "Fig. 3: chart from the observation sheets (LibreOffice Calc), added after the playtest")
d.hh("Themes, fixes and retest")
d.p(
    "[[Count how many testers mentioned each theme: controls, difficulty, clarity, bugs, online, art and sound.]] "
    "Table V lists the issues, the changes made, and the results with [[2+]] new testers."
)
d.table(
    "Action plan and retest",
    [
        ["Issue", "Testers", "Severity", "Fix", "Retest"],
        [F, "[[x/n]]", F, F, F],
        [F, "[[x/n]]", F, F, F],
        [F, "[[x/n]]", F, F, F],
    ],
    widths=[0.9, 0.5, 0.55, 0.85, 0.6],
)

d.h("Discussion")
d.p(
    "*RQ1:* [[Use items 5 and 14 and the completion rates: did unlocking motivate testers to continue?]] *RQ2:* "
    "[[Use items 3, 7, 8, 9, 12 and 13: how usable were offline and online play on a real phone?]] *RQ3:* [[Which "
    "changes came from the feedback, and did the retest improve?]]"
)
d.p(
    "Several design decisions can be judged without the playtest data. Sharing one level set between solo, local and "
    "online play kept the five rooms consistent, but every change to a level had to be checked in all three modes. "
    "Keeping results on the server or host phone made scoring fair and simple to test, at the cost of a sleeping free "
    "server that needs up to 90 s to wake. The control layout can be edited because no single touch scheme suits every player: in a 12-participant study "
    "of four movement interfaces on Android, directional buttons produced far less off-path movement than a soft "
    "joystick [16]. The study has limits: a small sample, [[who the testers were]], one platform (Android), [[number and models of phones]], and a single developer who also ran the sessions, "
    "which may bias the observations."
)

d.h("Conclusion and Future Work")
d.p(
    "Still Water met the laboratory's requirements with five levels of rising difficulty, saved progression, an offline "
    "campaign, and multiplayer on two to four phones decided by an authoritative host or server. [[Main finding from "
    "the playtest in one sentence.]] Future work includes the planned offline rival, a tutorial, adjustable text size, "
    "and a larger study with players outside the developer's circle."
)

d.h("Acknowledgment")
d.p(
    "The author thanks [[instructor name]] and the playtesters (T1–T[[n]]). AI tools were used in this work: Claude "
    "(Anthropic) and ChatGPT (OpenAI) assisted with writing and reviewing code, art-generation scripts and "
    "documentation, and Claude drafted this paper from the repository and the author's notes. [[The playtest data were "
    "collected and entered by the author.]] The author reviewed and is responsible for all content."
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
    "Release with APK: [[https://github.com/YajiHub/still-water/releases/tag/lab5-v1.0 — create it, attach the APK and this PDF]]",
    "Demo video (2–3 min): [[Google Drive or unlisted YouTube link]]",
    "Online server: https://still-water-server.onrender.com (free tier; wakes in up to 90 s).",
])
d.h("B. Requirement checklist (R1–R10)")
d.table("Table A-I. How the game meets each minimum requirement", [
    ["#", "Requirement", "How Still Water meets it", "Shown on phone"],
    ["R1", "5+ levels, each harder or different", "Five levels (Table I)", F],
    ["R2", "Clear goal per level", "Goal banner at level start", F],
    ["R3", "Win/lose + result screen with Retry/Next/Menu", "Door = win; caught or time up = lose; stars", F],
    ["R4", "Level n+1 locked until n cleared", "Level Select shows “Locked”", F],
    ["R5", "Progress survives closing the app", "save.json written before the Result screen", F],
    ["R6", "Offline mode in airplane mode", "Solo campaign; no network code", F],
    ["R7", "Online match on two devices", "Local Multiplayer (hotspot) and Online (Colyseus), 2–4 players", F],
    ["R8", "Mode select + clear error if server unreachable", "Title = Solo / Local / Online; error message, back to menu", F],
    ["R9", "Real phone, fixed orientation, touch", "Android APK, landscape, joystick + buttons, editable layout", F],
    ["R10", "Title, pause, sound on/off, readable text", "Pause: Resume/Retry/Sound/Menu; Sound in Settings", F],
], widths=[0.4, 2.0, 3.0, 1.0], size=8.5)
d.p("Accepted deviations: solo developer; Unity and Colyseus instead of Godot and Nakama; co-op race for 2–4 "
    "players instead of 1-vs-1; no separate offline AI rival (the Listener is the computer opponent); locked levels "
    "show the word “Locked” instead of an icon; the repository is shared with Lab 6.", indent=0, after=4)
d.h("C. Phone test matrix")
d.table("Table A-II. Phone test matrix", [
    ["Test", "Phone 1 ([[model, Android version]])", "Phone 2 ([[model, Android version]])"],
    ["App installs and opens", F, F],
    ["Layout fits the screen, nothing cut off", F, F],
    ["Touch controls respond correctly", F, F],
    ["Progress saved after force-close", F, F],
    ["Offline mode in airplane mode", F, F],
    ["Online match between the two phones", F, F],
    ["Frame rate smooth (no visible stutter)", F, F],
    ["Battery/heat acceptable after 10 minutes", F, F],
], widths=[2.6, 2.0, 2.0], size=8.5)
d.h("D. Observation sheet (one per tester)")
d.table("Table A-III. Observation sheet", [
    ["Tester", "Level", "Attempts", "Time to clear", "Stuck or confused", "Quotes", "Bugs", "Help given"],
    ["T1", "1", "", "", "", "", "", ""],
    ["T1", "2", "", "", "", "", "", ""],
    ["T1", "3", "", "", "", "", "", ""],
    ["T1", "Online", "", "", "", "", "", ""],
], widths=[0.5, 0.55, 0.6, 0.8, 1.4, 1.3, 0.7, 0.75], size=8.5)
d.h("E. Feedback form")
d.p("Tester code: ____  Age range: ☐ under 18 ☐ 18–24 ☐ 25+  Plays mobile games: ☐ daily "
    "☐ weekly ☐ rarely. Part A: rate each statement in Table IV from 1 (strongly disagree) to 5 (strongly "
    "agree). Part B: (1) What did you like most? (2) What was the most frustrating or confusing moment? (3) Which "
    "level was too easy or too hard, and why? (4) Did anything not work as expected? (5) If you could change one "
    "thing, what would it be? (6) Overall rating, 1–5 stars. [[Attach the completed forms (scans or spreadsheet), "
    "anonymized.]]", indent=0, after=4)
d.h("F. Guide questions")
qa = [
    ("How does your level-unlocking system decide which levels are open, and where is that information stored on the phone?",
     "Level 1 is always open. Any other level is open only if the level before it in the catalog has a saved record "
     "with cleared = true (`ProgressRules.IsUnlocked`, Listing 1). Records are kept in `save.json` in the app's "
     "private folder (`Application.persistentDataPath`); each holds the level id, cleared, best stars and best time. "
     "The file is written before the result screen, through a temporary file, so force-closing the app keeps the unlock."),
    ("What happens in your game if the internet drops in the middle of an online match? How did you handle it?",
     "The client notices the closed connection and, unless the race had already finished, shows “Disconnected "
     "from server.” and returns to the multiplayer menu; in Local Multiplayer it shows “The other phone "
     "disconnected.” A failed join times out with a message that suggests checking the server address and Wi-Fi. "
     "The game never freezes, and offline progress is not affected because multiplayer never writes unlocks."),
    ("Why should the host or server, not each phone, decide the winner of an online match?",
     "If each phone decided, two phones could disagree because of lag, and a modified client could claim a win. The "
     "server (or host phone) sees every player's validated position, runs the Listeners, and is the single source of "
     "truth for catches, scores and places, so every phone shows the same result and cheating is harder."),
    ("Which playtest finding surprised your team the most, and what did you change because of it?", "[[Answer from the playtest.]]"),
    ("Which statement in the feedback form scored lowest, and what would you do with one more week?",
     "[[Name the item and its M, SD and n from Table IV, then the change you would make and how you would test it.]]"),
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
d.h("G. Contribution log")
d.p("Solo project. All commits came from the author's GitHub account YajiHub and the author's own Git name. "
    "AI tool use is stated in the Acknowledgment. Commit history: https://github.com/YajiHub/still-water/commits/main", indent=0, after=4)
d.h("H. Screenshots")
d.p("[[Add phone screenshots of every screen (Checkpoint 6): title, level select with a locked level, level with goal banner, pause, win result, lose result, settings, credits, multiplayer lobby, race result, and the connection-error message.]]", indent=0)
d.save(OUT)
print("wrote", OUT)
