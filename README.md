<h1 align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/hero-mobile.png">
    <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/hero.png" width="1200" alt="BeyondSEO. Help customers find you on Google and AI. Tell your AI one sentence. Get a clear plan, useful words and checked fixes.">
  </picture>
</h1>

<p align="center">
  <a href="https://github.com/beyondtahir/beyondseo/releases/latest"><img src="https://img.shields.io/github/v/release/beyondtahir/beyondseo?style=for-the-badge&label=latest&color=991B1B" alt="Latest release"></a>
  <a href="https://github.com/beyondtahir/beyondseo/stargazers"><img src="https://img.shields.io/github/stars/beyondtahir/beyondseo?style=for-the-badge&color=151515" alt="GitHub stars"></a>
  <a href="https://github.com/beyondtahir/beyondseo/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/beyondtahir/beyondseo/tests.yml?branch=main&style=for-the-badge&label=tests" alt="Test status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/free-MIT_license-151515?style=for-the-badge" alt="Free, MIT license"></a>
  <a href="docs/questions.md#does-it-need-tokens-apis-or-paid-scraping-services"><img src="https://img.shields.io/badge/no_API_key-needed-991B1B?style=for-the-badge" alt="The native engine needs no API key"></a>
</p>

<h3 align="center">
  <a href="#quick-start">Install</a> &nbsp;·&nbsp;
  <a href="#what-is-beyondseo">See how it works</a> &nbsp;·&nbsp;
  <a href="#give-it-a-goal">Copy a prompt</a> &nbsp;·&nbsp;
  <a href="#our-academy-after-using-beyondseo">Real results</a> &nbsp;·&nbsp;
  <a href="#common-questions">Questions</a>
</h3>

**BeyondSEO is a free, open-source AI SEO skill for website audits, AI search, content, competitors and backlinks.** Add it to the AI assistant you already use, such as Claude, ChatGPT, Codex or Cursor. Give it your website. It reads your pages, compares real competitors, checks your backlinks and tells you exactly what to fix for Google (SEO), answers (AEO) and AI search (GEO).

## What is BeyondSEO?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/explainer-still.png">
  <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/explainer.gif" width="1200" alt="Illustrated explainer: a 3D paper box turns through each step. You have a website, but customers can't find it. Tell your AI one sentence. It reads your pages, then checks rivals and links, shown as small boxes flying in and being ticked. It shows what to fix and writes the words. You stay in control: nothing changes until you approve. Free and open source.">
</picture>

*An illustration of the workflow, not a recording of a real audit.*

## Quick start

### Use it in your assistant

**[Download BeyondSEO for Work](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip)**. In your assistant, open **Skills → Add or Import** and select the ZIP. Start a new chat, choose **beyondseo-work** and try the prompt below. All playbooks and the backlink library are included. No terminal or Python setup is needed.

> Use BeyondSEO to review my homepage at https://example.com and give me three fixes I can verify.

Replace the example URL with your own. If your assistant cannot open websites, paste the page text.

- **Your app asks for a plugin?** Import [the full plugin ZIP](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-plugin.zip) where supported. [ChatGPT, MiniMax and other apps](docs/agent-installation.md#install-a-plugin) have different import controls.
- **No install button?** Attach [this one file](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.md) or paste its contents with your request. This compact version works for the current chat.
- **Need the native crawler in a skill uploader?** Get the [full skill](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-skill.zip) with Python source and reports. Keep an existing working installation.

**[Install in ChatGPT](docs/agent-installation.md#chatgpt-work) · [Install in MiniMax](docs/agent-installation.md#minimax) · [Copy the install prompt](docs/agent-installation.md#if-an-assistant-offers-installation-tools)**

<p align="center">
  <a href="docs/agent-installation.md#claude-code"><img src="https://img.shields.io/badge/Claude_Code-install-151515?style=for-the-badge" alt="Install in Claude Code"></a>
  <a href="docs/agent-installation.md#claude-website-and-desktop-skills"><img src="https://img.shields.io/badge/Claude_Desktop-install-151515?style=for-the-badge" alt="Install in Claude Desktop"></a>
  <a href="docs/agent-installation.md#chatgpt-work"><img src="https://img.shields.io/badge/ChatGPT_Work-install-151515?style=for-the-badge" alt="Install in ChatGPT Work"></a>
  <a href="docs/agent-installation.md#codex"><img src="https://img.shields.io/badge/Codex-install-151515?style=for-the-badge" alt="Install in Codex"></a>
  <a href="docs/agent-installation.md#cursor"><img src="https://img.shields.io/badge/Cursor-install-151515?style=for-the-badge" alt="Install in Cursor"></a>
  <a href="docs/agent-installation.md#hermes-agent"><img src="https://img.shields.io/badge/Hermes-install-151515?style=for-the-badge" alt="Install in Hermes"></a>
  <a href="docs/agent-installation.md#openclaw"><img src="https://img.shields.io/badge/OpenClaw-install-151515?style=for-the-badge" alt="Install in OpenClaw"></a>
  <a href="docs/agent-installation.md#lovable"><img src="https://img.shields.io/badge/Lovable-install-151515?style=for-the-badge" alt="Install in Lovable"></a>
  <a href="docs/agent-installation.md#vercel-and-v0-projects"><img src="https://img.shields.io/badge/Vercel_v0-install-151515?style=for-the-badge" alt="Install in Vercel v0"></a>
</p>

<p align="center">
  <a href="https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip"><img src="https://img.shields.io/badge/Download_the_skill_ZIP-991B1B?style=for-the-badge&logo=github&logoColor=white" height="44" alt="Download the latest skill ZIP"></a>
</p>

[Full installation guide](docs/agent-installation.md) | [Permissions](docs/permissions.md)

Use one download that matches your app. GitHub’s automatic source archive is for developers. The Work package uses the pages and files the assistant can read. Uploading a package does not grant access to a computer, browser or website.

<details>
<summary><strong>Prefer the terminal? Four commands to start.</strong></summary>

You need Python 3.10+ and Git; Python 3.12 is recommended for this version.

```sh
git clone https://github.com/beyondtahir/beyondseo.git
cd beyondseo
python3 scripts/setup.py
python3 scripts/run.py crawl https://example.com --include-www --out ../client-runs/example
```

Setup installs the crawler without downloading Chromium. For automatic JavaScript rendering, add `--with-browser` or run `python3 scripts/run.py browser-setup` later. On Windows use `py -3` instead of `python3`. Open `report.md`, `readiness.md` and `coverage.json` in your output folder.

For a supported local assistant, run the matching installer from the checkout, for example:

```sh
python3 scripts/install_skill.py --host codex --setup
```

[All host commands](docs/agent-installation.md) | [Setup and troubleshooting](docs/setup.md) | [Local practice site](examples/README.md)

</details>

## What you get

<table>
<tr>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/card-find.png" height="170" alt="Paper helper with a magnifying glass"><br><br><strong>See what is wrong</strong><br><br>See the pages inspected, what to fix first, why it matters and how to check the result.</td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/card-write.png" height="170" alt="Paper helper writing with a pencil"><br><br><strong>Get the words written</strong><br><br>Page copy, clear answers for AI search and complete article drafts based on your real business.</td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/card-trust.png" height="170" alt="Paper helper pulling a large paperclip"><br><br><strong>Build real trust</strong><br><br>Compare real competitors, check backlinks and get a plan for where to contribute next.</td>
</tr>
</table>

You also get a branded PDF report and a 30/60/90-day plan. It needs no API key or paid SEO tool, and it never promises rankings: it shows the evidence, and what it could not check.

## Give it a goal

You do not need to learn commands. Copy a prompt into your assistant after installing BeyondSEO, replace `https://example.com` with your website, and add anything it should know about your business.

**The conversation is simple:** share the website and goal, review the evidence and plan, then choose the work you want it to carry out.

<details open>
<summary><strong>“Show me where to start.”</strong></summary>

```text
Use BeyondSEO to audit https://example.com.
Understand what we sell, who we help and which markets we serve.
Give me the five most useful next actions, with affected pages,
suggested changes and a clear way to check each one.
```

**You get:** a business brief and a prioritised action list tied to inspected pages.

</details>

<details>
<summary><strong>“Help Google and AI search understand us.”</strong></summary>

```text
Use BeyondSEO on https://example.com.
Check whether search engines and AI tools can access and understand
our main pages. Review our answers, business identity and structured
data. Show the evidence and draft the most useful improvements.
```

**You get:** access and content findings, clearer answers and proposed structured-data changes. Readiness does not prove indexing or AI citations.

</details>

<details>
<summary><strong>“Find the competitors we should learn from.”</strong></summary>

```text
Use BeyondSEO to understand https://example.com first.
Find up to five businesses with comparable services, customers and
markets. Verify their pages, explain why each belongs in the comparison,
and turn the useful gaps into a plan for us.
```

**You get:** verified comparison sources, relevant differences and actions suited to your business. If fewer competitors qualify, it explains why.

</details>

<details>
<summary><strong>“Give me a backlink plan I can actually follow.”</strong></summary>

```text
Use BeyondSEO for https://example.com.
Find 15 relevant publishing and reputation opportunities. Give me
the destination links, what to contribute, the page each could support,
current eligibility checks and a realistic four-week calendar.
```

**You get:** a shortlist from the publishing library and current research, with topics, links and next steps. Opportunities and verified backlinks remain separate.

</details>

<details>
<summary><strong>“Write the next useful article.”</strong></summary>

```text
Use BeyondSEO to review https://example.com and suggest a useful
customer question we have not answered well. Write the full article
with a direct opening answer, clear headings, trustworthy sources
and relevant internal links. Flag facts you need us to confirm.
```

**You get:** a complete article draft based on the business and inspected content, ready for your review.

</details>

<details>
<summary><strong>“Apply the plan without disturbing our design.”</strong></summary>

```text
Use BeyondSEO to apply the agreed on-site fixes to https://example.com
through the editing tools available here. Keep the layout, design and
concise paragraph sizes. Back up changes and show what was verified.
Ask before adding pages or publishing anything outside this scope.
```

**You get:** supported website changes, a change log and verification results. Your agent needs authorised access to the site or project.

</details>

<details>
<summary><strong>“Turn this into a client-ready report.”</strong></summary>

```text
Use our BeyondSEO audit to make a branded PDF report.
Include the business brief, evidence-backed findings, relevant
competitors and a 30/60/90-day plan. Make the priorities easy to
understand and show what was checked and what remains unknown.
```

**You get:** a BeyondSEO report using the branded report layout. Native PDF output needs the report renderer in your execution environment.

</details>

Be as brief or specific as you like. An audit alone does not edit your website or start background jobs; implementation and recurring work follow the scope you authorise.

## See a real report
<a id="beyondseo-at-work"></a>

**From a website question to a report you can use.** The report walks through priorities, comparable businesses, specific page findings and the next actions.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/report-preview-still.png">
  <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/report-preview.gif" width="1120" alt="Actual BeyondSEO HTML report replay: cover, priorities, competitor comparison, page evidence and action plan. Uses the included fictional Example Studio input.">
</picture>

*Real report output, fictional example business. This demonstrates the report format, not a client's rankings or growth.* [Static preview](https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/report-preview-still.png) | [See the example input](examples/report-content.json) | [PDF and HTML reports](docs/branded-reports.md)

Start with one request:

```text
Use BeyondSEO to audit https://example.com.
Understand our business first. Tell me what to fix, which competitors
really matter, and what to write next. Give me a clear 30/60/90-day plan.
```

You get the **affected pages, the reason each change matters, useful drafts and a way to check the result**. A normal audit starts with 15 priority page attempts. Choose a homepage, exact pages or a deeper review, and see what remains unchecked.

## Our Academy, after using BeyondSEO

**These are our Academy’s real search results, shared after using BeyondSEO on the site.** Google Search Console shows **5,371 clicks and 222,268 impressions** across the selected three-month period.

![Genuine cropped Google Search Console performance view for academy.beyondtahir.com. Web search, 28 July to 27 October 2026: 5.37K clicks, 222K impressions, 2.4% average CTR and 6.3 average position.](https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/academy-search-console-20261030.jpg)

*Shared by BeyondSEO creator Tahir. Google Search Console, Web search, 28 July–27 October 2026; captured on 30 October 2026. The screenshot rounds the totals to 5.37K clicks and 222K impressions.* [Image provenance](https://github.com/beyondtahir/beyondseo/blob/main/media/README.md)

BeyondSEO helps turn performance evidence into better questions: **Which pages deserve attention? Which searches fit the business? What should we check after a change?**

Use a Search Console export now. The optional Google connection can read Search Console and Organic Search landing-page reports from Analytics, with your consent and property access. An existing suitable connector may be usable; native OAuth requires your own Google client setup. Real-account consent has not been verified in every host. [Google connection and export guide](docs/operations.md#google-account-access)

[See what has changed](CHANGELOG.md).

## Go deeper

Everything else is here when you want the detail.

<details>
<summary><strong>Your complete SEO house: the specialists</strong></summary>

## Your complete SEO house

Your customer sees one business. Your website, answers, identity and reputation should tell the same story.

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/workshop-mobile-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/workshop-still.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/workshop-mobile.gif">
  <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/workshop.gif" width="1200" alt="Illustrated workflow: a paper helper scans a page with a magnifier, another writes an answer, and a third pulls a connection. They represent connected SEO work, not a recording of agent execution.">
</picture>

*Illustrated workflow: inspect the page, write a useful answer and build a connection.*

**Look closely. Make it useful. Build trust.** Small actions in the workshop represent a larger job: understand the website, answer real customer questions and check the proof behind the business.

SEO/AEO, SEO/GEO, Entity, Authority, Reputation and Backlink specialists bring their findings into one practical plan. Your host can run independent work in parallel where supported. The characters illustrate the idea; they do not certify simultaneous execution.

<details>
<summary><strong>Inside the house: each specialist's job</strong></summary>

| Specialist | What it helps you decide |
|---|---|
| SEO / AEO | Which customer questions need clearer, direct answers? |
| SEO / GEO | Can AI search access, understand and trace the information? |
| Entity | Do your name, business facts, profiles and structured data agree? |
| Authority | Where can your genuine expertise and original proof be stronger? |
| Reputation | What do inspected third-party sources actually establish? |
| Backlinks | Which links exist, and which publishing opportunities fit? |
| Content | Which pages and articles should you write or improve next? |
| Competitors | Who offers something comparable, and what can you learn? |
| Technical SEO | Which crawling, indexing signals or delivery issues need attention? |
| Measurement | What changed, and what evidence would demonstrate progress? |
| Publishing, when requested | How do approved original articles reach suitable destinations? |

These are responsibilities using your host's available model. Independent work can run in parallel where the host permits it; otherwise it runs sequentially. The lead reconciles one plan. Installing definitions or generating a plan does not launch agents. [Specialist setup and coordination](docs/operations.md#install-specialist-definitions)

</details>

[Explore every capability](references/capabilities.md) | [How a complete engagement works](playbooks/core/seo-house-workflow.md)

</details>

<details>
<summary><strong>How competitors are chosen</strong></summary>

## Compare businesses that belong together

An AI agency should be compared with agencies serving similar customers and needs. A shared keyword alone is not enough.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/comparison-still.png">
  <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/comparison.gif" width="1200" alt="Illustrated comparison: two equivalent paper pages, a shared ruler and inspected notes. A helper checks both sides before a writer records the comparison.">
</picture>

*Illustrated workflow: compare equivalent pages, then record what the evidence supports.*

**Your business comes first.** BeyondSEO reads the main pages to establish services, customers, location and markets. Then it looks for comparable businesses, checks their supporting pages and explains both the similarities and the differences.

Direct competitors, search competitors and aspirational examples stay separate. If the evidence supports only two useful comparisons, it reports two. A search snippet starts the investigation; inspected pages support the conclusion.

[How business profiles and competitor research work](docs/browser-search.md)

</details>

<details>
<summary><strong>Backlinks and reputation</strong></summary>

## Our backlink and reputation system

A useful backlink plan tells you **where to contribute, what to write and why that audience fits your business**.

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/links-mobile-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/links-still.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/links-mobile.gif">
  <img src="https://raw.githubusercontent.com/beyondtahir/beyondseo/main/media/paperworks/links.gif" width="1200" alt="Illustrated backlink work: a helper pulls a paperclip toward the gap between the website and an outside page while another inspects the evidence. A planned contribution still needs publication and actual link verification.">
</picture>

*Illustrated workflow: a planned connection still needs a suitable contribution, publication and a check of the actual link.*

Ask for **15 or 20 relevant destinations**. Get actual links, an article topic or contribution, the page to support, posting instructions and a capacity-based calendar. The library includes article sites, newsletters, professional networks, answers and communities; each has a different purpose.

```text
Find 15 relevant places for our business to contribute.
Give me the links, what to write, which page to support and when to post.
Write the first article using our real expertise and useful sources.
```

When you request a publishing campaign, the optional Publishing Agent can write complete original articles, help you sign up or use an authorised login, and submit through supported browser tools within your approved scope. Five articles a week is a proposed target across suitable destinations; actual rules, quality and your capacity take precedence.

**A prospect is not a backlink.** The crawler checks actual source pages. Mentions, owned posts, independent recognition and verified target links stay separate. The library's historical DR values are unverified context, not current authority ratings. Every proposed route needs current eligibility and policy checks.

[Browse the 206-entry library](docs/backlink-source-catalog.md) | [Writing and posting guide](docs/backlink-posting-guide.md) | [Reputation scoring explained](docs/scoring-explained.md)

</details>

<details>
<summary><strong>Keep your design while you improve the site</strong></summary>

## Keep your design. Improve what matters.

Ask BeyondSEO to apply the agreed on-site plan through your agent's available editing or hosting tools. Preserve the layout, useful concise copy and real business facts while improving titles, answers, internal links, structured data and supported sitemap changes.

**Review the change. Keep a backup. Check the result.** New pages and publication need authorisation. An optional private dashboard can show progress while you keep giving instructions in your usual chat. Recurring work needs a real supported scheduler; a dashboard alone does not run jobs.

[Website work and design protection](docs/website-work.md) | [Progress, repeat checks and hosting](docs/operations.md)

</details>

<details>
<summary><strong>Why choose BeyondSEO?</strong></summary>

## Why choose BeyondSEO?

| What you need | What stays connected |
|---|---|
| Understand the real business | Services, customers, location, markets and language before competitor selection |
| Decide what to do next | Affected pages, practical priorities, usable copy and acceptance checks |
| Move beyond the audit | Approved on-site work, complete article drafts and relevant publishing plans |
| Explain reputation honestly | Inspected links and mentions, source context and an evidence score with limits |
| Come back and improve | Saved evidence, repeat reviews and optional private progress monitoring |

**Your evidence stays inspectable. Your plan stays specific. Your agent stays the place you work.**

</details>

<details>
<summary><strong>What's in recent releases</strong></summary>

## What's New

### Easier setup, even when a site won't load

**New in 2.13** — [Install BeyondSEO for Work](#quick-start) without a terminal. Plugin import, skill upload and single-file chat use are supported separately.

**The native crawler** starts without a Chromium download. For a site that needs JavaScript, BeyondSEO can use a browser your assistant already has access to, or you can add local browser support for unattended jobs. If the workspace's crawler can't reach a site, BeyondSEO can continue from public pages its tools can open and tell you exactly what it could check.

### Meet your more capable SEO house

**New in 2.10:** a clearer way to understand your website, write useful content and put an agreed plan into action. Your existing crawler, backlink library, reports and design protection remain part of the house.

<details>
<summary><strong>What this update adds</strong></summary>

- **A focused team around your website.** SEO, answer content, identity, reputation and competitor specialists share one business brief.
- **Your Google data, when you choose.** Optional read-only Search Console and Analytics access adds real performance evidence to the plan.
- **Useful articles, written for you.** An optional Publishing Agent prepares distinct articles and helps with approved submissions.
- **More ways to keep moving.** Permitted browser evidence, search alternatives and local performance checks help when one route fails.

</details>

[Full change notes](CHANGELOG.md) | [Download the latest skill ZIP](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-skill.zip)

</details>

## Project status

**Open source under the MIT license.** The project remains in beta. Automated tests, local live acceptance and published CI are different checks; none certifies every assistant's permissions. Test fixtures are fictional, and private audit data stays outside the repository. The only live owner-property image here was expressly requested for this README.

[Change notes](CHANGELOG.md) | [Development and validation](docs/development.md) | [Contribute](CONTRIBUTING.md)

## Documentation and support

[All guides](docs/README.md) | [Setup](docs/setup.md) | [Questions and examples](docs/questions.md) | [Complete capabilities](references/capabilities.md) | [Report design](docs/branded-reports.md)

[Report a bug](https://github.com/beyondtahir/beyondseo/issues/new?template=bug.yml) | [Request a feature](https://github.com/beyondtahir/beyondseo/issues/new?template=feature.yml) | [Security](SECURITY.md)

## Common questions

New to BeyondSEO? Start here. Open any question for a short, practical answer.

### Getting started

<details>
<summary><strong>What is BeyondSEO?</strong></summary>

BeyondSEO is a free, open-source SEO skill for your AI assistant. Give it a website and a goal. It helps inspect the site, understand the business, compare relevant competitors, write useful content and turn the findings into an actionable plan. When you authorise implementation, it can help carry out supported changes and check the result.

</details>

<details>
<summary><strong>Why call it a complete SEO house?</strong></summary>

The crawler is one part of the work. BeyondSEO also brings together technical SEO, customer questions, AI-search readiness, business identity, authority, reputation, backlinks, content and measurement. These areas share one business brief and one plan, so the conversation can continue from “what is wrong?” to “what should we write, change and check next?”

</details>

<details>
<summary><strong>Who is it for? Do I need to be technical?</strong></summary>

Business owners, consultants, agencies and website teams can ask in everyday language. Start with your domain and what you want to achieve. An assistant with the right tools can handle setup and reports; someone with authorised website access is needed to apply changes. [Try a prompt](#give-it-a-goal).

</details>

<details>
<summary><strong>What do SEO, AEO, GEO and entity optimisation mean?</strong></summary>

**SEO** helps search engines discover and understand your pages. **AEO** makes answers clearer for people and answer systems. **GEO** considers how generative search can access, interpret and support information. **Entity work** keeps your business identity and facts consistent. Authority and reputation work looks for genuine expertise, independent recognition and useful supporting evidence. These areas overlap; they are not separate guarantees of visibility.

</details>

<details>
<summary><strong>Is BeyondSEO free? Can I use it for clients?</strong></summary>

Yes. BeyondSEO is MIT-licensed, with no BeyondSEO subscription or per-website licence fee. You can use, modify and redistribute it under the licence notice, including for client work. Your assistant's plan or model usage, your hosting and any optional services keep their own costs. [MIT licence](LICENSE).

</details>

<details>
<summary><strong>Do I need API keys, tokens or paid SEO tools?</strong></summary>

The native crawler needs no API key or paid scraping subscription and makes no language-model calls. Your assistant uses its usual model when it analyses evidence or writes content. Optional Google account access needs suitable authorisation; the native OAuth route requires your own Google client setup. You can use supplied exports instead. [Costs and requirements](docs/questions.md#does-it-need-tokens-apis-or-paid-scraping-services).

</details>

<details>
<summary><strong>Which assistants can I use?</strong></summary>

There are guides for ChatGPT Work, MiniMax, Claude Desktop/Cowork, Claude Code, Codex, Hermes, OpenClaw, Cursor and agents managing Lovable or Vercel/v0 projects. They have different skill, browser and execution controls. BeyondSEO checks what the current environment can actually do. A guide does not mean every account has identical access; Vercel hosting itself does not run a skill. [Choose your assistant](#use-it-in-your-assistant).

</details>

<details>
<summary><strong>What is the easiest way to install it?</strong></summary>

[Start with the Work download](#quick-start). Use the skill uploader or the plugin importer offered by your app. Without either, attach the single Markdown file to a chat. An installed skill appears in your app’s list and can be selected in a fresh chat. The full crawler has a separate runtime check.

</details>

### Audits and AI search

<details>
<summary><strong>Can I start with just a domain?</strong></summary>

Yes. BeyondSEO starts by reading available homepage, about, contact and service evidence to establish what the business does, who it serves and where it operates. Extra context helps: your goal, customers and markets can prevent a mistaken assumption. Office location, target market and website language stay separate. Unknown or conflicting facts remain visible.

</details>

<details>
<summary><strong>How many pages does it check, and how long does it take?</strong></summary>

The normal starting point is 15 priority page attempts. You can request a homepage check, exact URLs or a deeper review with a chosen limit, then continue with another batch. Time depends on page count, JavaScript, website response, search access and host tools; there is no fixed completion time for every site. The report shows inspected, partial, blocked and unchecked coverage. A sample is not a complete-site inspection.

</details>

<details>
<summary><strong>How does the crawler read my website?</strong></summary>

It checks robots and sitemaps, follows bounded in-scope links, and captures content, titles, metadata, headings, links and JSON-LD. Local Chromium can render public JavaScript content when needed. Rendering still depends on available runtime and page behaviour. Login walls, CAPTCHAs and access restrictions remain real limits; failed captures do not become claims that content or schema is missing. [Crawler and browser guide](docs/browser.md).

</details>

<details>
<summary><strong>Will it get my website into Google and AI answers?</strong></summary>

It helps improve the things we can inspect: access, useful answers, factual structured data, identity and supporting proof. Actual indexing, rankings and AI citations need separate dated evidence from the relevant system. BeyondSEO can guide a strong plan and check implementation, but it cannot guarantee a position, citation or percentage increase. The Academy screenshot is a real owner example, not a forecast for another website.

</details>

<details>
<summary><strong>Can it work for local and international businesses?</strong></summary>

Yes. The workflow considers services, customer intent, genuine locations, markets and relevant languages. It can help plan local pages, international positioning and language-specific research when evidence and host capabilities permit it. An English website is not automatically an international business, and a country's domain extension does not establish its whole market. [Capability map](references/capabilities.md).

</details>

### Content, competitors and backlinks

<details>
<summary><strong>Will it write content or only give advice?</strong></summary>

It can write complete articles, service-page drafts, titles, descriptions, direct answers, useful FAQs and factual schema drafts through your assistant's model. Ask for finished copy. It uses the business brief and inspected sources, flags missing facts and preserves concise writing when the layout calls for it. Keyword ideas are hypotheses unless actual demand data supports them; traffic and search volumes are not invented.

</details>

<details>
<summary><strong>How does it choose competitors?</strong></summary>

It understands your business first, then researches candidates with comparable services, customers and markets. It checks supporting pages and explains relevant similarities, differences and evidence gaps. Direct competitors, search competitors and aspirational examples stay separate. Directories, publishers and software products are not automatically agency competitors. It reports fewer candidates when the evidence does not support the requested number.

</details>

<details>
<summary><strong>What do I get in a backlink plan?</strong></summary>

Ask for 15 or 20 suitable destinations. The 206-entry publishing library and current research help produce relevant links, topics, contribution formats, target pages, posting steps and a practical calendar. Eligibility, policies and free/paid terms need current checking. Articles, professional profiles, answers, communities and independent reviews serve different purposes. A shortlist is a plan, not acquired backlinks. [Library](docs/backlink-source-catalog.md) | [Posting guide](docs/backlink-posting-guide.md).

</details>

<details>
<summary><strong>Can it discover and rate existing backlinks?</strong></summary>

It can discover candidates through available permitted search/browser routes, supplied URLs and supported saved results, then verify source pages with its crawler or retained browser evidence. Links, mentions, owned posts and independent recognition remain distinct. Its documented reputation-evidence score is conservative and withholds unsupported results; sampled searches are never a complete backlink index. Library DR figures are unverified historical context, not live authority measurements. [Scoring explained](docs/scoring-explained.md).

</details>

<details>
<summary><strong>Can it help publish articles for me?</strong></summary>

The optional Publishing Agent can prepare distinct complete SEO/AEO articles and help submit them through supported, permitted browser tools within an approved campaign. It can reuse an authorised signed-in session or guide you through signup. You complete user-only authentication, verification and required agreements. Five articles a week is a proposed target across suitable destinations, subject to quality, current rules and your capacity. Submission, an observed live link, indexing and authority gains are different outcomes. [Publishing workflow](docs/backlink-posting-guide.md#write-and-publish-original-articles).

</details>

### Making improvements and following progress

<details>
<summary><strong>Can it improve my website without changing the design?</strong></summary>

Yes, when you authorise implementation and provide a supported editing route. The workflow protects the layout, useful concise copy and real business facts while improving supported titles, answers, links, schema and sitemap work. Changes need a review or agreed scope, backup and relevant checks, including rendered desktop/mobile checks for copy changes. New pages and deployments require authorisation; an audit alone makes no edits. [Design protection](docs/website-work.md).

</details>

<details>
<summary><strong>Does it work with WordPress, coding projects and hosting access?</strong></summary>

Public pages can be audited regardless of the site's builder. Editing depends on actual access: a coding agent can work in an authorised repository; a CMS needs a suitable administration/API workflow; the guarded file editor supports reviewed single-file changes locally or through encrypted SFTP/FTPS. It is not a general CMS database editor, and plain FTP is unsupported. Keep passwords and keys in the host's approved secret storage, outside reports and Git. [Website work](docs/website-work.md) | [Hosting access](docs/operations.md#connect-to-hosting).

</details>

<details>
<summary><strong>Can it make a professional PDF or client report?</strong></summary>

Yes. Ask for a branded report with the business brief, prioritised findings, affected URLs, evidence, competitor comparisons and an action roadmap. The included design uses the BeyondSEO logo and provides HTML/PDF output. Native PDF export needs the report renderer in the execution environment; HTML remains available if that renderer cannot run. [Report guide](docs/branded-reports.md).

</details>

<details>
<summary><strong>Can I connect Search Console and Google Analytics?</strong></summary>

Yes, through a suitable authorised host connector or the optional native read-only Google workflow. Native browser consent needs your own configured Google OAuth client and exact property access; there is no bundled universal Google login. Search Console CSV exports also support offline review without connecting an account. A Google login alone does not prove permission for every service or property. [Google and export setup](docs/operations.md#google-account-access).

</details>

<details>
<summary><strong>Do the SEO agents work together in parallel?</strong></summary>

The lead coordinates named SEO/AEO, SEO/GEO, Entity, Authority, Reputation, Backlink and other specialist responsibilities. Independent work can run in parallel where the host actually offers permitted delegation; otherwise those responsibilities run sequentially. A shared brief and evidence set feed one plan. Installing definitions or generating a swarm plan does not itself launch agents. [Specialist coordination](docs/operations.md#install-specialist-definitions).

</details>

<details>
<summary><strong>Can it keep checking the site and show a dashboard?</strong></summary>

Yes, within an agreed scope. Saved evidence supports repeat comparisons, and an optional private dashboard can show recorded jobs and progress while you keep using your usual chat. A downloaded dashboard is a snapshot; a live local monitor needs its process running. Recurring reviews need a real supported scheduler and available worker. The dashboard itself does not call a model, publish articles or run website edits. [Monitoring and schedules](docs/website-work.md#offer-monitoring-once).

</details>

### Privacy, troubleshooting and updates

<details>
<summary><strong>Where does my data go?</strong></summary>

The native engine saves evidence locally and sends website requests to the inspected sites. Your AI host handles any evidence you share with it under its own settings; optional Google, connector and publishing routes have their own data flows. Local files are not automatically private from the model when you ask it to analyse them. Keep client reports, exports and credentials outside public repositories. [Permissions](docs/permissions.md) | [Security](SECURITY.md).

</details>

<details>
<summary><strong>What if installation, a website or Google search is blocked?</strong></summary>

BeyondSEO distinguishes a saved skill, engine readiness, browser readiness, target access, discovery and source verification. It should retain the actual error and try another permitted available route, such as a host browser, native discovery, supplied URLs or saved evidence. DNS failure, denied execution, CAPTCHA, empty search results and parsing failure are different problems. It continues useful available work and explains coverage limits. A failed search does not mean paid tools are required. [Troubleshooting](docs/agent-installation.md#when-work-cannot-save-or-run-it) | [Browser access](docs/browser-search.md).

</details>

<details>
<summary><strong>Can I use it without live internet access?</strong></summary>

It can analyse supported saved crawls, supplied pages and imported reports when the necessary runtime is already installed. Fresh crawling, current search results, account services and publication require network access. Initial dependency installation usually needs downloads. Saved evidence is dated; an offline review cannot establish what is live today.

</details>

<details>
<summary><strong>How do I update or remove BeyondSEO?</strong></summary>

Use your host's skill controls to replace or remove the installed skill. For a local installation, follow the update guide and preserve private project files and runtime settings. Keep client work outside the skill folder before replacement. Optional Google grants, hosting access and real schedules are separate: remove or revoke the connections and jobs you no longer want. [Updates](docs/agent-installation.md#updates-and-existing-installations) | [Local runtime removal](docs/setup.md#remove-the-local-environment).

</details>

Still need help? [Read the detailed questions guide](docs/questions.md), [report a problem](https://github.com/beyondtahir/beyondseo/issues/new?template=bug.yml) or ask BeyondSEO to explain its findings in plain language.

## About the creator

**Created by Muhammad Tahir Ashraf, known as Beyond Tahir.** Based in Pakistan, Tahir works in AI consulting, development and practical training. BeyondSEO brings that hands-on approach to websites: understand the business, explain the evidence, create useful improvements and check what changed.

[Website](https://beyondtahir.com) | [Instagram](https://instagram.com/beyondtahir) | [YouTube](https://www.youtube.com/@beyondtahir) | [LinkedIn](https://linkedin.com/in/beyondtahir) | [Academy](https://academy.beyondtahir.com)

## Contributors

- **[Muhammad Tahir Ashraf — Beyond Tahir](https://beyondtahir.com)** — creator and maintainer.
- **[Codex by OpenAI](https://github.com/codex)** — AI contributor assisting with implementation, debugging, testing and documentation.
- **[Claude by Anthropic](https://claude.com/product/claude-code)** — AI contributor assisting with cross-assistant testing, failure diagnostics, installation and releases.

---

Copyright © 2026 Muhammad Tahir Ashraf — Beyond Tahir. [MIT license](LICENSE). Dependency notices: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
