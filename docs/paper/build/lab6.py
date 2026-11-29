"""Builds docs/paper/paper-lab6.docx (ITSD 85 Lab 6 paper). Numbers come from the GitHub Actions API (2026-11-29)."""
import sys
from pathlib import Path
from ieee import Paper

HERE = Path(__file__).parent
SHOTS = Path(sys.argv[1])  # folder with the captured screenshots
REPO = HERE.parents[2]
OUT = Path(__import__("os").environ.get("PAPER_OUT_DIR", HERE.parents[1])) / "paper-lab6.docx"

d = Paper()
d.title(
    "A Zero-Cost CI/CD Pipeline for a Multiplayer Game Server Using GitHub Actions and a Self-Hosted Runner",
    [
        "Jopur Jay Montecillo II",
        "ITSD 85, Section 4C, Department of Information Technology",
        "College of Information Sciences and Computing, Central Mindanao University, Musuan, Bukidnon, Philippines",
    ],
)

d.abstract(
    "Manual deployment of a student project is slow, easy to get wrong, and hard to undo, while commercial CI/CD and "
    "hosting services cost more than students can spend. This study built and measured a pipeline that uses only free "
    "tools to test and deploy the Node.js and TypeScript game server of Still Water, a multiplayer Android game. Every "
    "pull request and every push to the main branch ran a test job on a GitHub-hosted runner (dependency install, "
    "ESLint, type check and 175 automated tests). Only after that job passed on main did a deploy job run on a "
    "self-hosted runner inside an Ubuntu Server virtual machine behind NAT. The job built a Docker image tagged with "
    "the commit ID and refused to finish until the /health endpoint reported that ID. Across 19 successful deployments between 3 and 17 November "
    "2026, the median time from merge to a verified live release was 98 s (mean 135 s, SD 101 s, range 60–436 s). "
    "A deliberately broken change was stopped by the quality gate and never reached the server. A bad release was "
    "restored in 60 s through a revert pull request and in 0.48 s by restarting the previous image. Four deploy runs "
    "failed because the virtual machine lost network access during the image build, before the running release was "
    "replaced. The results show that a fully free toolchain can deliver continuous deployment for a student project "
    "with lead times under two minutes.",
    "continuous integration, continuous deployment, DevOps, GitHub Actions, Docker, software engineering education",
)

d.h("Introduction")
d.p(
    "Deploying a server by hand means copying files, installing dependencies and restarting a process on another "
    "machine. Each step can be skipped or done in the wrong order, and nothing records which version is running. "
    "Continuous integration (CI) and continuous deployment (CD) replace these steps with an automated pipeline that "
    "tests every change and releases only the ones that pass [1], [2]. Industry surveys link this practice to shorter "
    "lead times and faster recovery from failures [3], [4]. Students, however, rarely have the budget for paid CI "
    "plans, cloud servers or container hosting, and DevOps educators report dozens of challenges in planning and "
    "running such courses [5]."
)
d.p(
    "This paper reports a pipeline built for ITSD 85 Laboratory 6. Instead of the sample web API in the lab handout, "
    "the application under test was the real game server of Still Water, an Android horror platformer whose online "
    "mode runs on the Colyseus framework [6]. The server holds the authoritative state of 2–4 player matches, so "
    "a broken release would break every online match; this made the quality gate meaningful rather than symbolic. "
    "Three research questions guided the evaluation:"
)
d.bullets([
    "*RQ1*: Can a fully free toolchain automatically test and deploy a server application from a student laptop to a "
    "server without a public IP address?",
    "*RQ2*: How long does a change take from merge to live (lead time), and how long does a rollback take (time to restore)?",
    "*RQ3*: Does the quality gate stop failing changes from reaching the server (change failure rate)?",
])
d.p(
    "The contributions are a working two-job pipeline for a stateful game server, a deployment check that proves the "
    "exact commit is live, and measurements over 23 deploy runs in two weeks rather than a single demonstration."
)

d.h("Related Work")
d.p(
    "Humble and Farley described the deployment pipeline as the central pattern of continuous delivery, in which "
    "every change passes through automated stages before release [1]. Shahin *et al.* reviewed 69 studies of "
    "continuous integration, delivery and deployment and found that testing effort and build time are the most common "
    "obstacles, and that secure deployment pipelines need more research [2]. Hilton *et al.* surveyed 442 developers "
    "and analyzed 34,544 open-source projects to measure how CI is used and what it costs and brings [7]."
)
d.p(
    "Forsgren *et al.* proposed four delivery metrics (deployment frequency, lead time for changes, change failure "
    "rate and time to restore) [3]; the DORA program still uses them in its 2024 report [4]. This study reports the "
    "same metrics at the scale of one student project. On the tooling side, Docker packages an application with its "
    "dependencies so the same image runs on any Linux host [8]. GitHub Actions became the dominant CI service on "
    "GitHub within 18 months of its release [9], and Decan *et al.* found its workflows in 43.9% of about 68,000 "
    "repositories they studied [10]. Kinsman *et al.* studied how developers adopted Actions [11], and Wessel *et al.* found that adoption "
    "changed how pull requests were reviewed and merged [12]. Koishybayev *et al.* defined four security properties for "
    "CI workflows, including who may trigger code and access to secrets, and analyzed 447,238 workflows against them [13], which matters when a "
    "runner sits on a student's own machine. Fernandes *et al.* interviewed 14 DevOps educators and reported 83 "
    "challenges and 185 recommendations for teaching it [5]. Unlike most of these studies, which observe many repositories, this work builds one "
    "pipeline end to end, applies it to a stateful multiplayer server, and measures it over two weeks of real development."
)

d.h("System Design")
d.p(
    "Fig. 1 shows the architecture. Code was written on a Windows 11 laptop and pushed over SSH to a public GitHub "
    "repository. A ruleset named `protect-main` blocked direct pushes, force pushes and deletion of `main`, and required "
    "a pull request whose `test` check had passed. The test job ran on GitHub's free `ubuntu-latest` runner. The deploy "
    "job ran on a self-hosted runner installed as a service inside an Ubuntu Server virtual machine. The runner opened "
    "an outbound HTTPS connection to GitHub and waited for jobs, so the VM needed no public IP address, port forwarding "
    "on the router, or domain name [14]."
)
d.figure(HERE / "lab6-fig1-pipeline.png",
         "Pipeline architecture. A red test job returns the change to the developer; only a green test on main "
         "reaches the self-hosted runner, which pulls work from GitHub over outbound HTTPS.")
d.p(
    "Table I lists the tools and the paid products they replaced. The handout recommends VirtualBox; VMware "
    "Workstation, free for personal use, was already installed and filled the same role. The server's own Dockerfile "
    "built a Node 24 image, and `compose.yaml` tagged it `stillwater-server:<commit SHA>` so that every deployed "
    "version stayed on disk for rollback. Port 8080 on the VM mapped to the server's port 2567, which served both the "
    "HTTP status pages and the game's WebSocket traffic."
)
d.table(
    "Free tools used and the paid tools they replace",
    [
        ["Layer", "Tool used (cost)", "Paid alternative"],
        ["Editor", "VS Code (free)", "JetBrains IDEs"],
        ["Version control", "Git, GitHub Free (public repo)", "GitHub Team, Bitbucket"],
        ["Runtime / tests", "Node.js 24, node:test, ESLint, tsc", "Paid test services, SonarCloud"],
        ["CI", "GitHub Actions hosted runner", "CircleCI, Travis CI plans"],
        ["CD agent", "Actions self-hosted runner (MIT)", "Paid cloud deploy services"],
        ["Virtualization", "VMware Workstation (personal)", "Cloud VPS"],
        ["Server OS", "Ubuntu Server 26.04.1 LTS", "Windows Server"],
        ["Containers", "Docker Engine + Compose plugin", "Docker Desktop business, Heroku"],
    ],
    widths=[0.85, 1.45, 1.1],
)

d.h("Implementation")
d.hh("Workflow and quality gate")
d.p(
    "The workflow file `.github/workflows/ci-cd.yml` ran on every pull request, every push to `main`, and on manual "
    "dispatch. The test job installed exact dependency versions with `npm ci`, then ran ESLint, the TypeScript type "
    "checker and the `node:test` suite, which grew to 175 tests in 25 suites covering movement validation, scoring, "
    "race rules and level data. Listing 1 shows the deploy job. The line `needs: test` made it wait for the test job, "
    "and the `if:` condition limited it to pushes on `main`, so pull requests never deployed. A `concurrency` group "
    "queued deploys instead of running two at once. Actions were pinned to commit SHAs instead of tags, "
    "because a tag can be moved to different code [13]."
)
d.listing(
    "Listing 1. Deploy job from ci-cd.yml (checkout, messages and clean-up omitted).",
    """deploy:
  needs: test
  if: github.event_name == 'push' && github.ref == 'refs/heads/main'
  runs-on: [self-hosted, deploy]
  concurrency:
    group: deploy-vm
    cancel-in-progress: false
  env:
    APP_VERSION: ${{ github.sha }}
  steps:
    - name: Build and start (image tagged with the commit SHA)
      run: docker compose -p stillwater up -d --build
    - name: Health check
      run: |
        for i in $(seq 1 30); do
          if curl -fsS http://localhost:8080/health \\
            | grep -q "\\"version\\":\\"$APP_VERSION\\""; then
            exit 0
          fi
          sleep 2""",
    size=6.3,
)
d.hh("Health check and versioning")
d.p(
    "The image received the commit SHA as a build argument and exposed it at `/health` as "
    "`{\"status\":\"ok\",\"version\":\"<SHA>\"}`. The health step polled this endpoint up to 30 times, two seconds "
    "apart, and passed only when the reported version equaled the commit being deployed. A container that crashed on "
    "start, or an old container still answering, therefore turned the job red. The final step removed only untagged "
    "layers, so earlier SHA-tagged images stayed available."
)
d.hh("Rollback design")
d.p(
    "Two rollback methods were prepared. Method 1 reverted the bad commit in a new pull request, so the normal pipeline "
    "rebuilt and redeployed the earlier code under a new commit ID. Method 2 restarted a previous image on the server "
    "with `APP_VERSION=<old SHA> docker compose -p stillwater up -d --no-build`, which needed no build and no CI, but "
    "had to be followed by a revert so the next deploy would not bring the bad code back."
)

d.h("Evaluation")
d.hh("Procedure")
d.p(
    "The handout's three end-to-end tests were run on 3 November 2026. In Test A, a pull request changed the server's "
    "status page text. In Test B, a pull request reversed a comparison in the move-validation function "
    "`isMovePlausible` (`<=` to `>=`). In Test C, a pull request that still passed all tests added an obvious "
    "“DEBUG” banner to the status page; it was merged, deployed, and then rolled back with both methods. "
    "After the tests, the pipeline stayed in use for normal development until 17 November. Lead time was measured from "
    "the GitHub API for every push run on `main` as the time from the push event created by the merge to the "
    "completion of the deploy job, which includes the health check. Method 2 was timed on the VM with the shell's "
    "`time` command. Earlier hand timings in the repository's notes (for example 1:13 for Test A) were taken from "
    "the merge click and differ from these by a few seconds."
)
d.hh("Results")
d.p(
    "Table II summarizes the three tests. All four expected outcomes occurred. In Test B the test job failed after 30 s "
    "with four failing `isMovePlausible` tests, the deploy job was skipped, the ruleset disabled the merge button, and "
    "the server kept serving the Test A version. The pull request was closed without merging."
)
d.table(
    "Results of the end-to-end tests (Part 7.5)",
    [
        ["Test", "Expected", "Actual", "Time"],
        ["A good change (PR #3)", "test and deploy green; new text and SHA live", "As expected; 5bf732e live", "70 s"],
        ["B broken change (PR #4)", "test red; merge blocked; server unchanged", "As expected; PR closed", "n/a"],
        ["C bad release (PR #5)", "bad text live", "Banner live (0b946bb)", "72 s"],
        ["C rollback, Method 1 (PR #6)", "old content, new SHA live", "Banner gone; 1fc7ded live", "60 s"],
        ["C rollback, Method 2", "previous SHA live in seconds", "5bf732e live, no CI", "0.48 s"],
    ],
    widths=[1.0, 1.05, 0.95, 0.4],
)
d.p(
    "Fig. 2 plots all 23 deploy runs on `main`, and Table III splits the time by job. Nineteen succeeded. Their lead time had a median of 98 s and a mean "
    "of 135 s (SD 101 s, n = 19), with a minimum of 60 s and a maximum of 436 s. The test job took 50 s on average "
    "on the hosted runner, and the median deploy job took 36 s. Fifteen of the 19 deployments finished in under 2.2 "
    "minutes (median 86 s). The other four took 220–436 s; in each of them the deploy job alone ran for 131–354 s, "
    "which points to image layers being rebuilt on the VM rather than to the tests."
)
d.table(
    "Job durations over the 19 successful deploys (s)",
    [
        ["Stage", "Mean", "Median", "Min", "Max", "SD"],
        ["test job (hosted runner)", "50", "52", "26", "92", "22"],
        ["deploy job (VM, incl. health check)", "71", "36", "24", "354", "84"],
        ["Merge to verified live", "135", "98", "60", "436", "101"],
    ],
    widths=[1.6, 0.4, 0.45, 0.35, 0.35, 0.3],
)
d.figure(HERE / "lab6-fig2-times.png",
         "Time from merge to a verified live release for every deploy run on main, 3–17 November 2026. White bars "
         "deployed; hatched bars failed during the image build on the VM. The dashed line is the median of the 19 "
         "successful runs.")
d.p(
    "The four failed runs all occurred on 6 November and all failed in the build step on the VM, not in the tests. "
    "Their logs show `npm ci` inside the image build ending with network errors (`ECONNRESET`, `EIDLETIMEOUT`) and, "
    "in one run, a TLS handshake timeout while pulling the Node base image from Docker Hub. Because Compose stops at a "
    "failed build before it replaces the container, the earlier release should have stayed live; this was not checked "
    "at the time. Later pushes "
    "deployed normally once the network recovered."
)
d.p(
    "Over the whole period the workflow ran 26 times on pull requests: 24 passed, one failed on purpose (Test B), and "
    "one stopped after 3 s before any step ran, for a reason the run did not record; the same commit passed on a later run. "
    "No change with a failing test reached `main`. Of the 19 releases, one was deliberately bad (Test C), giving a "
    "change failure rate of 1/19 (5.3%). On 4 November the account's billing page showed USD 0.16 of metered usage "
    "for the month, all from this repository and all discounted as free usage, so the net cost was zero."
)

d.h("Discussion")
d.p(
    "The pipeline did what the handout asked and more. The health check made deployments honest: a job was green only "
    "when the server reported the exact commit, so the version on `/health` could be compared with GitHub at any time. "
    "Tagging images by SHA made the emergency rollback a restart instead of a rebuild, which explains why Method 2 was "
    "more than 100 times faster than Method 1. Method 1 remained the safer default, because it left the repository and "
    "the server in agreement."
)
d.p(
    "Several limitations apply. The VM ran on the student's laptop, so deployments happened only while the laptop and VM "
    "were on, and Fig. 2 shows that its home network was the weakest part of the system: all four failures were network "
    "faults during the build. Pre-built images in a free registry, or a retry around `npm ci`, would reduce this. A "
    "single server also means downtime during the container swap and no staging environment. A self-hosted runner on a "
    "public repository can run code from strangers; this risk was reduced by requiring approval for workflows from all "
    "outside contributors, by limiting the deploy job to pushes on `main`, by a dedicated `deploy` user and label, by "
    "pinned actions, and by not storing any secrets in the workflow [13]."
)
d.p(
    "The results also have threats to validity. The sample is one application, one developer and one network, "
    "measured over two weeks (n = 19 successful deploys). Lead time depended on the size of each change and on GitHub's "
    "queue, which the study did not control. The measured start point was the push event created by the merge, which "
    "excludes the seconds between clicking merge and that event."
)

d.h("Conclusion and Future Work")
d.p(
    "*RQ1:* Yes. GitHub Free, the self-hosted runner, Docker and Ubuntu tested and deployed the game server with no paid "
    "service and no public IP address; the VM pulled its jobs over outbound HTTPS. *RQ2:* The median lead time was 98 s "
    "(n = 19); time to restore was 60 s through a revert pull request and 0.48 s by restarting the previous image. "
    "*RQ3:* Yes. The required `test` check stopped the deliberately broken change, no failing change reached `main`, and "
    "the change failure rate was 1/19, the intended bad release of Test C. Future work includes a staging environment, "
    "building images in CI and pushing them to a registry so the VM only pulls, notifications on failed deploys, and a "
    "self-hosted forge such as Forgejo to remove the dependence on GitHub."
)

d.h("Acknowledgment")
d.p(
    "The author thanks the ITSD 85 instructor for the laboratory design. AI tools were used in this work: Claude "
    "(Anthropic) and ChatGPT (OpenAI) assisted with writing and reviewing code and configuration, and Claude drafted "
    "this paper from the repository, the GitHub Actions records and the author's notes. The author reviewed and is "
    "responsible for all content and all measurements."
)

d.references([
    "J. Humble and D. Farley, *Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment "
    "Automation*. Upper Saddle River, NJ, USA: Addison-Wesley, 2010.",
    "M. Shahin, M. Ali Babar, and L. Zhu, “Continuous integration, delivery and deployment: A systematic review on "
    "approaches, tools, challenges and practices,” *IEEE Access*, vol. 5, pp. 3909–3943, 2017, doi: 10.1109/ACCESS.2017.2685629.",
    "N. Forsgren, J. Humble, and G. Kim, *Accelerate: The Science of Lean Software and DevOps*. Portland, OR, USA: "
    "IT Revolution Press, 2018.",
    "DORA, Google Cloud, “Accelerate State of DevOps report 2024,” Oct. 2024. [Online]. Available: "
    "https://dora.dev/research/2024/dora-report/",
    "M. Fernandes, S. Ferino, A. Fernandes, U. Kulesza, E. Aranha, and C. Treude, “DevOps education: An interview "
    "study of challenges and recommendations,” in *Proc. 44th Int. Conf. Softw. Eng.: Softw. Eng. Educ. Training "
    "(ICSE-SEET)*, 2022, pp. 90–101, doi: 10.1145/3510456.3514152.",
    "Colyseus, “Colyseus documentation.” [Online]. Available: https://docs.colyseus.io/ (accessed Nov. 29, 2026).",
    "M. Hilton, T. Tunnell, K. Huang, D. Marinov, and D. Dig, “Usage, costs, and benefits of continuous integration "
    "in open-source projects,” in *Proc. 31st IEEE/ACM Int. Conf. Automated Softw. Eng. (ASE)*, 2016, pp. "
    "426–437, doi: 10.1145/2970276.2970358.",
    "D. Merkel, “Docker: Lightweight Linux containers for consistent development and deployment,” *Linux "
    "Journal*, no. 239, Mar. 2014.",
    "M. Golzadeh, A. Decan, and T. Mens, “On the rise and fall of CI services in GitHub,” in *Proc. IEEE Int. "
    "Conf. Softw. Anal., Evol. Reeng. (SANER)*, 2022, pp. 662–672, doi: 10.1109/SANER53432.2022.00084.",
    "A. Decan, T. Mens, P. R. Mazrae, and M. Golzadeh, “On the use of GitHub Actions in software development "
    "repositories,” in *Proc. IEEE Int. Conf. Softw. Maint. Evol. (ICSME)*, 2022.",
    "T. Kinsman, M. Wessel, M. A. Gerosa, and C. Treude, “How do software developers use GitHub Actions to automate "
    "their workflows?” in *Proc. IEEE/ACM 18th Int. Conf. Mining Softw. Repositories (MSR)*, 2021, pp. 420–431, "
    "doi: 10.1109/MSR52588.2021.00054.",
    "M. Wessel, J. Vargovich, M. A. Gerosa, and C. Treude, “GitHub Actions: The impact on the pull request "
    "process,” *Empirical Softw. Eng.*, vol. 28, Art. no. 131, 2023, doi: 10.1007/s10664-023-10369-w.",
    "I. Koishybayev *et al.*, “Characterizing the security of GitHub CI workflows,” in *Proc. 31st USENIX "
    "Security Symp.*, Boston, MA, USA, 2022, pp. 2747–2763.",
    "GitHub, “About self-hosted runners,” GitHub Docs. [Online]. Available: https://docs.github.com/en/actions/"
    "hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners (accessed Nov. 29, 2026).",
])

# ---------------- Appendix ----------------
d.appendix("Appendix (not counted in page length)")
d.h("A. Links")
d.bullets([
    "Repository: https://github.com/YajiHub/still-water (public; shared with Lab 5, so the handout's "
    "`itsd85-lab<no>-…` name is not used).",
    "Workflow runs: https://github.com/YajiHub/still-water/actions",
    "Release: [[https://github.com/YajiHub/still-water/releases/tag/lab6-v1.0 (to be created)]]",
])
d.h("B. Results table (Part 7.5)")
d.table(
    "Table A-I. Recorded results",
    [
        ["Test", "Expected result", "Actual result", "Push-to-live (min:sec)", "Screenshot"],
        ["A – good change", "test ✓, deploy ✓, new text and commit ID live", "As expected (PR #3, 5bf732e)", "1:10", "Fig. A-10"],
        ["B – broken change", "test ✗, merge blocked, server unchanged", "As expected (PR #4, closed)", "n/a", "Fig. A-11, A-12"],
        ["C – rollback (Method 1)", "old content and a new commit ID live", "As expected (PR #6, 1fc7ded)", "1:00", "Fig. A-13, A-14"],
        ["C – rollback (Method 2)", "previous commit ID live within seconds", "As expected (5bf732e)", "0:00.48", "Fig. A-15"],
    ],
    widths=[1.3, 1.9, 1.7, 1.0, 0.9], size=8.5,
)
dep = [
    ["#", "Commit", "Change", "Result", "Merge to live (s)"],
]
import json
rows = json.load(open(Path(sys.argv[2])))
for i, r in enumerate(rows, 1):
    dep.append([i, r[0], r[6].replace("Merge pull request ", "PR ").replace(" from YajiHub/", ": ")[:55], "deployed" if r[2] == "success" else "failed (network)", int(r[5])])
d.table("Table A-II. Every deploy run on main (GitHub Actions API)", dep, widths=[0.3, 0.75, 3.6, 1.1, 1.0], size=8)

d.h("C. Guide questions")
qa = [
    ("In your own words, what is the difference between Continuous Integration, Continuous Delivery and Continuous "
     "Deployment? Which one did you build?",
     "Continuous Integration merges small changes often and checks each one automatically with a build and tests. "
     "Continuous Delivery goes further and keeps every passing change ready to release, but a person still decides "
     "when to release it. Continuous Deployment removes that last manual step: every change that passes on main is "
     "released automatically. This project built Continuous Deployment. The only human step is merging the pull request; "
     "after that, testing, deployment and verification run without anyone touching the server."),
    ("Why does the deploy job use needs: test? What would happen without it?",
     "`needs: test` makes the deploy job wait for the test job and skip if it fails. Without it, both jobs would start "
     "at the same time, and a change could be deployed even while its tests were failing, so broken code would reach "
     "the server. It is the quality gate in the pipeline."),
    ("Your server has no public IP address. Explain how GitHub was still able to deploy to it.",
     "GitHub never connects to the VM. The runner service on the VM opens an outbound HTTPS connection to GitHub and "
     "asks for jobs (long polling). When a deploy job for its labels is queued, GitHub hands it over through that "
     "connection, and the runner executes the steps locally. Outbound traffic passes through NAT, so no public IP or "
     "port forwarding on the router was needed."),
    ("Why does the workflow use npm ci instead of npm install?",
     "`npm ci` installs exactly the versions in `package-lock.json`, deletes any existing `node_modules` first, and "
     "fails if the lock file and `package.json` disagree. Every run therefore tests the same dependency tree the "
     "developer tested, and builds are repeatable. `npm install` may update the lock file and install different versions."),
    ("Why is the commit ID used as the application version? Give two benefits.",
     "(1) It proves which code is live: the health check passes only when `/health` reports the commit being deployed, "
     "and anyone can compare that ID with GitHub. (2) It makes rollback easy: each image is tagged with its commit ID, "
     "so an earlier version can be restarted by ID without rebuilding. It is also unique and needs no manual version numbering."),
    ("Compare rollback Method 1 and Method 2. When would you choose each?",
     "Method 1 (revert pull request) goes through the full pipeline, so the fix is tested, recorded in Git and deployed "
     "with a new commit ID; it took 60 s. Method 2 (restart the previous image with `--no-build`) took 0.48 s but "
     "bypasses CI and leaves `main` still containing the bad code. Method 2 is for emergencies when users are affected "
     "right now; Method 1 should always follow, and is the normal choice when a minute of delay is acceptable."),
    ("What are the security risks of a self-hosted runner on a public repository, and what did you do to reduce them?",
     "Anyone can open a pull request on a public repository. If workflows ran automatically for strangers, their code "
     "could execute on the VM, read files, use Docker (which is close to root access) or attack the home network. "
     "Mitigations: workflow runs from all outside contributors require approval; the deploy job runs only for pushes to "
     "`main`, never for pull requests; the runner uses a dedicated `deploy` user and a `deploy` label; actions are "
     "pinned to commit SHAs and checkout does not keep credentials; no secrets are stored in the repository or workflow; "
     "and `main` is protected by a ruleset."),
    ("Name one paid CI/CD or hosting product and explain which free tool in this lab replaced it.",
     "CircleCI's paid plans (or Heroku for hosting) were replaced by GitHub Actions: the free hosted runner runs the "
     "tests, and the free self-hosted runner with Docker Compose on an Ubuntu VM does the deployment that a paid "
     "platform such as Heroku would otherwise provide."),
]
for i, (q, a) in enumerate(qa, 1):
    d.p(f"**{i}. {q}**", indent=0, after=1)
    d.p(a, indent=0, after=5)

d.h("D. Checkpoint screenshots")
d.p("Checkpoint 1 (tool versions and SSH to GitHub). Output recorded on the development laptop on 29 Nov 2026:", indent=0)
d.listing("", "$ git --version   ->  git version 2.52.0.windows.1\n$ node --version  ->  v24.13.0\n$ npm --version   ->  11.19.0", size=8)
d.p("[[Add the screenshot of `ssh -T git@github.com` showing “Hi YajiHub! You've successfully authenticated”, "
    "taken in the shell that holds the SSH key.]]", indent=0, after=4)
S = REPO / "docs/screenshots"
shots = [
    (S / "cp2-npm-test.png", "Checkpoint 2: `npm test` in `server/` on the laptop, 175 tests in 25 suites passing (output "
     "captured from the terminal on 29 Nov 2026).", 5.0),
    (S / "cp2-hello-dev.png", "Checkpoint 2: the server's status page at http://localhost:2567/ with version “dev”.", 5.0),
    (S / "cp2-health-dev.png", "Checkpoint 2: `/health` on the laptop returning `{\"status\":\"ok\",\"version\":\"dev\"}`.", 5.0),
    (SHOTS / "cp3-repo.png", "Checkpoint 3: repository file list on GitHub (no node_modules or secrets).", 5.5),
    (SHOTS / "cp4-test-green.png", "Checkpoint 4: green test job with every step (npm ci, lint, typecheck, test).", 5.5),
    (S / "cp5-vm-dry-run.png", "Checkpoint 5: /health on the VM after the manual dry-run deploy, showing version “manual”. "
     "[[Add the `docker run hello-world` screenshot from the VM.]]", 6.0),
    (S / "cp6a-runner-api.png", "Checkpoint 6(a): the self-hosted runner stillwater-vm registered with the labels "
     "self-hosted and deploy (GitHub REST API). It shows offline because the VM was shut down when this was taken; "
     "[[add Settings → Actions → Runners showing it Idle with the VM running]].", 5.0),
    (SHOTS / "cp6-deploy-green.png", "Checkpoint 6(b): a green test → deploy run on main (PR #26, ec26597).", 5.5),
    (S / "cp6c-health-log.png", "Checkpoint 6(c): the deploy job's health check for the same run, from the GitHub Actions "
     "log: /health on the VM reported ec26597dab93… after two tries.", 5.0),
    (SHOTS / "cp-testA-run.png", "Test A: the run that deployed PR #3 (5bf732e).", 5.5),
    (SHOTS / "cp-testB-run.png", "Test B: the red test run for PR #4; deploy skipped.", 5.5),
    (S / "cp-testB.png", "Test B: pull request with the failing check and the merge blocked by the ruleset.", 5.5),
    (S / "cp-testC-m1.png", "Test C, Method 1: revert pull request #6 with the test check passed and deploy skipped, "
     "ready to merge.", 5.0),
    (S / "cpC-revert-health-log.png", "Test C, Method 1 after the merge: the deploy job's health check reported "
     "1fc7ded32e6a… live (GitHub Actions log, 3 Nov 2026).", 5.0),
    (S / "cp-testC-m2.png", "Test C, Method 2: SHA-tagged images on the VM, restart of 5bf732e with --no-build (real "
     "0.478 s), and /health reporting 5bf732e.", 5.5),
    (S / "billing-overview-1.png", "GitHub billing overview (early November 2026): USD 0.16 metered "
     "usage for the month, all from still-water.", 5.5),
    (S / "billing-overview-2.png", "Included usage and credits for the same month: the USD 0.16 is "
     "discounted 100% as free usage.", 5.0),
]
for path, cap, w in shots:
    d.figure(path, cap, w)

d.save(OUT)
print("wrote", OUT)
