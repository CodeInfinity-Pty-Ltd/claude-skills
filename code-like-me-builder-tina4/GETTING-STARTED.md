# Getting Started - Code Like Me Builder - Tina4

A first-time walkthrough **for people who have never used a skill before.** It explains what this skill does, the words you'll see, and exactly what happens - step by step - the first time you run it.

This is the **Tina4 edition** of `code-like-me-builder`. It does everything the plain builder does, and **additionally fills any gaps in your style with Tina4's engineering paradigms** - more on that below.

---

## New to skills? Read this first

- **What is a skill?** A skill is a folder of instructions that teaches your AI agent (Claude Code) how to do one kind of task well. You don't install software - the agent reads the instructions and follows them.
- **What does *this* skill do?** `code-like-me-builder-tina4` is a skill that **builds another skill** - a personal one called `code-like-{your-name}` that teaches an agent to write code **the way you do**. Where you *haven't* shown a way of your own yet, it **seeds Tina4's proven ways of working** as sensible, changeable defaults. This builder does *not* write your actual code; it creates the skill that will.
- **What's "Tina4" about it?** It carries a set of **language-agnostic engineering paradigms** (ways of working - not code syntax) drawn from the Tina4 framework's approach: things like *decide before you build*, *test with real dependencies*, *security by default*, and *keep it simple*. It is a **mindset set, not a coding tutorial.**
- **How do I run a skill?** In your Claude Code session, just ask for it in plain language - e.g. *"Set up a skill that codes like me the Tina4 way"* or *"use code-like-me-builder-tina4"*. The agent loads it and follows it.
- **How do I know it's running?** While the skill is active, the agent's replies **begin with a small marker** - for this builder, `✍️🤖` plus a version, like `✍️🤖 v<version>`. No marker means it isn't active - ask for it by name.
- **A few words you'll see:**
  - **session / session context** - your current chat with the agent, plus any files or folders you've opened in it. "Add a repo to the session context" just means open that project in your session so the agent can read it.
  - **repo** - a code project (a folder, usually under git).
  - **reference files / `example-files/`** - copies of your real code the builder studies to learn your style. They stay on your machine and are never shared.
  - **seeded default** - a Tina4 way the builder fills in for a topic where you haven't shown your own preference. It's clearly marked as a default and you can accept or replace it.
  - **release** - a frozen, numbered copy of a finished skill, ready to hand to others or re-import.
  - **SessionStart hook** - a small setting that makes a skill switch on automatically every time you start a session.

That's all the background you need. Here's the walkthrough.

---

## Before you start: add the skill to Claude

Before you can load it, `code-like-me-builder-tina4` has to be somewhere Claude can find it. Pick whichever fits how you use Claude:

- **Claude Code (desktop app or CLI) - copy the skill folder into your skills directory.** Take the skill folder (the `code-like-me-builder-tina4/` folder inside a release, or the `skill-itself/` folder renamed to `code-like-me-builder-tina4`) and drop it in:
  - **Just for you, in every project:** `~/.claude/skills/code-like-me-builder-tina4/`
  - **Shared with a team through git:** `<your-repo>/.claude/skills/code-like-me-builder-tina4/`
  The skill is recognised by its `SKILL.md` - so the file at `…/skills/code-like-me-builder-tina4/SKILL.md` must exist.
- **Upload it in the app's Skills settings.** Open your Skills/Capabilities settings in Claude and upload the skill's `.zip` (the `code-like-me-builder-tina4.zip` that lives in the release folder). The zip is built so `SKILL.md` sits at its root - if you ever rebuild one yourself, use `tools/package_skill.py`, never a hand-made zip.

After you add it, **start a fresh session** so Claude picks it up.

> Not sure which? If you use the Claude Code desktop app or CLI, the folder copy into `~/.claude/skills/` is the simplest. If you use Claude in the browser, upload the zip.
>
> Pairs well with the Tina4 framework skills: if you also have the `tina4-*` skills installed, your finished `code-like-{name}` skill will defer the framework mechanics to them. They're optional - the general paradigms work without them.

## 1. Open a new session and load the skill

Start a **new session**, then load the builder by asking for it in plain language:

> **load code-like-me-builder-tina4**

(or describe the goal - *"set up a skill that codes like me the Tina4 way"* - which also triggers it). You'll know it worked when the agent's reply **starts with the `✍️🤖` marker**. If no marker appears, say the name again, and check you added the skill (previous section) and started a fresh session.

## 2. You'll be prompted to create a new project - accept

The first thing the builder does is ask whether you already have a **skill-manager project** (a repo that stores your skills). If you don't, it **offers to create one. Accept.** It sets up the folders your skills will live in:

- `development/` - where a skill is built and kept up to date,
- `releases/` - where finished, numbered versions go,
- plus a release packaging tool and a couple of README/guide files.

If you already have a skill-manager repo, just tell the builder where it is and it works there instead.

## 3. Name your skill

It asks for your name or handle and creates a folder `development/code-like-{name}/` - for example `code-like-sam`. That folder is your workspace for this skill.

## 4. Pick an "active" emoji (optional)

It asks if you have a favourite emoji. Your finished skill will show it as a marker whenever it's guiding the agent, so you can tell at a glance that your style is switched on. Pick one, or skip it. (It will also offer to add a small 💥 "win" marker that appears only when something is genuinely verified working - a Tina4 habit worth keeping.)

## 5. Give it your real code to learn from

This is the important part - it's how the skill learns **you**. There are two ways, and you can use both:

- **Add reference files to the reference folder.** Drop a handful of your real code files - representative routes, services, config, tests - into `development/code-like-{name}/example-files/`. The builder sorts them into dated batches for you. **This folder is private:** it's ignored by git, so your real code is never committed or shipped inside the skill.
- **Add repos to the session and ask for them to be analysed.** Open one of your projects in the session (add the repo to the session context), then say **"analyse these and capture how I code."** The builder reads the code, saves representative snippets as reference material, and works out your conventions from them.

Give it code that genuinely looks like your everyday work. The more representative the examples, the more the skill will sound like you.

## 6. Confirm what it learned - and review the Tina4 defaults

The builder splits what it produces into two clear groups and asks you to confirm both:

- **Captured from your code** - the conventions it actually saw you use. **Your way always wins.** Anything it's unsure about becomes an open question (in the workshop file `SUGGESTIONS-AND-QUESTIONS.md`), never a guess.
- **Seeded Tina4 defaults** - for the topics your code *didn't* cover (say you showed nothing about testing or logging), it fills in Tina4's way as a **default you can accept or override**. These are marked so you always know they're defaults, not claims about how you code. It shows them as a simple approve / pick / comment list.

One exception: a small **security floor** (safe error messages, secrets kept out of code, and so on) is seeded as non-negotiable even if you said nothing - because skipping it is a bug regardless of taste.

As you keep coding, any seeded default gets **replaced by your real way** the moment your code shows one. A default is just a starting point.

## 7. (Optional) Make the skill run automatically every session

The builder offers to make your new `code-like-{name}` skill **turn on by itself at the start of every session**, instead of only when the task obviously matches. This uses a **SessionStart hook** (a small entry in your Claude Code settings). Say yes if you'd like your style always on. It takes effect the **next** session, and you can turn it off anytime.

## 8. Use it - and let it keep learning

From now on, load `code-like-{name}` whenever you write code and the agent will follow your style (with the Tina4 defaults quietly filling any gaps you haven't addressed). The skill is **living**: as you work, it notices new habits, saves examples, checks them against your real code, and asks before adding them - and it promotes or replaces seeded defaults as your real preferences emerge. When a work session is wrapping up, it offers **once** to capture what it learned before the context is gone - say yes to keep the skill current.

## 9. Release the skill when it's ready

You're in control of releases - the builder offers, it never does it behind your back. When the skill has settled, just ask it to **"cut a release"** and it will:

1. **Self-test** - run a representative task and check the output really matches your conventions (and that seeded defaults still read as defaults, not as claims about you).
2. **Freeze a copy** - copy `development/code-like-{name}/skill-itself/` into `releases/code-like-{name}/code-like-{name}_{version}_{date}/`, with short release notes.
3. **Build the upload file** - package a clean `.zip` you can import or share (`python tools/package_skill.py <release-folder>`). The zip is a rebuildable artifact, not committed to git.
4. **Update the trackers** so the latest version is easy to find.

Version numbers follow semver: a small fix bumps the last number, a new convention bumps the middle, and a big change to how it tells the agent to write code bumps the first.

---

## Where everything lives (so nothing surprises you)

- **`skill-itself/`** - the actual skill (`SKILL.md` + `references/`). **This is the only part that ships.** The Tina4 paradigms it draws on are explained in `references/tina4-paradigms.md`.
- **`example-files/`** - your real code, kept as private reference material. Git-ignored, never shipped.
- **`SUGGESTIONS-AND-QUESTIONS.md`** - the workshop: open questions, decisions, and a record of which Tina4 defaults were seeded vs set aside. Not shipped.

## Good to know

- **It won't write your actual code.** That's the job of the `code-like-{name}` skill it produces - load *that* when you want code in your style.
- **It's a mindset set, not a language guide.** The Tina4 layer never writes framework code for you; for the actual framework mechanics (if your stack is Tina4) your skill defers to the dedicated `tina4-*` skills, with your conventions on top.
- **Your way wins; Tina4 only fills the gaps.** Seeded defaults are always changeable and get replaced by your real code.
- **You control git and releases.** The builder scaffolds and offers; it doesn't commit or publish on its own.
- **Not a Tina4 user?** That's fine - the general paradigms (test for real, security by default, keep it simple, decide before you build) still help. The parts that are specifically about the Tina4 framework simply won't switch on.
