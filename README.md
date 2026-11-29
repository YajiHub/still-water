# Still Water — ITSD 85 Labs 5 & 6

Student: Jopur Jay Montecillo II (solo; commits as `YajiHub` and under my name)  Section: 4C  Instructor: _TBD_  Platform: Android

This repository holds two labs:
- **Lab 5:** a mobile game with level progression and offline/online multiplayer (`client/` Unity game + `server/` Colyseus server). Release: `lab5-v1.0` (to be published).
- **Lab 6:** automated CI/CD. The game server is linted, tested and deployed automatically by GitHub Actions to a self-hosted Ubuntu server. Release: `lab6-v1.0` (to be published).

For project context, start at [AGENTS.md](AGENTS.md).

---

# Lab 5: Mobile Game

## About the game
Memorize the glowing safe platforms, then jump across a flooded "poolrooms" hall without splashing, because the Listener, a blind creature in the water, hunts by sound. Five levels add moving, crumbling, one-way and fake platforms and a faster Listener. Details: [docs/GDD.md](docs/GDD.md).

![Level 3 in the final build](docs/screenshots/unity-play.jpg)

## How to play
- **Left thumb:** joystick to move. **Right thumb:** drag to look; **Jump** button (and **PUSH** in multiplayer). The layout can be edited in Settings → Edit control layout.
- **Goal:** reach the exit door. Falling in makes a splash; climb out before the Listener reaches you. You lose if it catches you or the timer runs out.
- **Unlocking:** clearing level *n* opens level *n+1*. Stars: ★ clear · ★★ at most 1 splash · ★★★ no splashes and under par time. Progress is saved on the phone.

## Offline and online modes
- **Solo:** play the five-level campaign on one phone in airplane mode.
- **Local Multiplayer:** one phone hosts the five-room race and the other joins by IP on the same hotspot. See [two-phone setup](docs/SETUP.md#8-playing-without-internet-on-a-phone-hotspot).
- **Online:** 2–4 players through Colyseus. Enter the server URL (for example `https://still-water-server.onrender.com`, without `/health`), then use **Quick Match** or **Join Room**. The free server can take up to 90 s to wake.

## How to build
- **Game:** Unity 6000.3.27f2 with Android Build Support. Open `client/`, then File → Build Profiles → Android → Build (landscape, APK).
- **Server:** `cd server && npm install && npm start` (port 2567). Docker: `docker compose -p stillwater-local up -d --build` (port 8080).

## Download
The APK is attached to the `lab5-v1.0` release _(to be published)_.

## Playtest results
No playtest with outside players has been run yet. The developer's own testing (details in the paper, Section VI):
1. **Frame rate:** the phone ran at Android's default 30 fps; a 60 fps target at start-up gave 55–60 fps while moving.
2. **Jumps:** quick taps cut jumps short; the low-jump multiplier went from 2.5 to 1.5.
3. **Difficulty:** Level 2 took 2–3 tries and was retuned (50 platforms, gaps 2.2–2.7 m, 110 s limit); the generated Level 3 felt "very easy" and was hand-tuned (3–4 tries).

Automated tests on 29 Nov 2026: 175/175 server tests and 112/112 Unity EditMode tests pass.

## Credits
See [docs/CREDITS.md](docs/CREDITS.md).

## Paper
[docs/paper-lab5.pdf](docs/paper-lab5.pdf) · contribution log: [docs/contribution-log-lab5.pdf](docs/contribution-log-lab5.pdf)

---

# Lab 6: Automated CI/CD Pipeline

## What this project does
The game server (`server/`, Node.js 24 + TypeScript + Colyseus) is linted, type-checked and tested on every push and pull request. When the tests pass on `main`, it is deployed automatically to an Ubuntu Server VM through a self-hosted GitHub Actions runner, and the deploy only succeeds when `/health` reports the new commit ID.

## Pipeline diagram
![Pipeline](docs/pipeline.png)

## How to run locally
```
cd server
npm ci
npm run lint
npm run typecheck
npm test        # 175 tests
npm start       # http://localhost:2567 and /health
```

## How the deployment works
1. **test** job on GitHub's `ubuntu-latest` runner: `npm ci`, lint, typecheck, test.
2. **deploy** job (`needs: test`, pushes to `main` only) on the self-hosted runner `stillwater-vm` (label `deploy`): `docker compose -p stillwater up -d --build`, image tagged `stillwater-server:<commit SHA>`.
3. Health check: polls `http://localhost:8080/health` until `version` equals the commit SHA, else the job fails.
4. Rollback: revert PR (Method 1) or `APP_VERSION=<old SHA> docker compose -p stillwater up -d --no-build` (Method 2).

The `protect-main` ruleset requires a pull request and a green `test` check. Workflow: [.github/workflows/ci-cd.yml](.github/workflows/ci-cd.yml).

## Results
| Test | Result | Time |
|---|---|---|
| A – good change (PR #3) | test ✓, deploy ✓, new text and SHA live | 70 s merge to live |
| B – broken change (PR #4) | test ✗, merge blocked, server unchanged | n/a |
| C – bad release (PR #5) | bad text live | 72 s |
| C – rollback, Method 1 (PR #6) | old content, new SHA live | 60 s |
| C – rollback, Method 2 | previous SHA live, no CI | 0.48 s |

Over 19 successful deploys (3–17 Nov 2026), median merge-to-live time was **98 s** (mean 135 s, range 60–436 s). Every run: [docs/paper-lab6.pdf](docs/paper-lab6.pdf), Appendix B.

## Screenshots
[docs/screenshots/](docs/screenshots/): `cp2-npm-test.png`, `cp2-hello-dev.png`, `cp2-health-dev.png`, `cp3-repo.png`, `cp4-test-green.png`, `cp5-vm-dry-run.png`, `cp6a-runner-api.png`, `cp6-deploy-green.png`, `cp6c-health-log.png`, `cp-testA-run.png`, `cp-testB-run.png`, `cp-testB.png`, `cp-testC-m1.png`, `cpC-revert-health-log.png`, `cp-testC-m2.png`. Game screens: `unity-*.jpg`.

## Paper
[docs/paper-lab6.pdf](docs/paper-lab6.pdf)
