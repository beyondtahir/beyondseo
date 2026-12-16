#!/usr/bin/env python3
"""BeyondSEO: inspect, improve and review your website's search foundations."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from contextlib import closing
from pathlib import Path


def parser(extensions=True):
    root = argparse.ArgumentParser(prog="beyondseo", description=__doc__)
    from . import __version__

    root.add_argument("--version", action="version", version="BeyondSEO " + __version__)
    sub = root.add_subparsers(dest="command", required=True)
    for name in ("crawl", "scrape", "watch"):
        p = sub.add_parser(name)
        p.add_argument("url")
        p.add_argument("--out", required=True, type=Path)
        p.add_argument(
            "--max-pages", type=int, help="Total page-attempt cap, including failed pages."
        )
        p.add_argument("--audit-depth", choices=["quick", "standard", "deep"], default="standard")
        p.add_argument(
            "--only-url",
            action="append",
            default=[],
            help="Inspect only these exact in-scope URLs; repeat for a list.",
        )
        p.add_argument("--selection", choices=["priority", "breadth"], default="priority")
        p.add_argument(
            "--next-pages",
            type=int,
            help="With --resume, add this many page attempts to the saved count.",
        )
        if name == "watch":
            p.add_argument("--cycles", type=int, default=3)
            p.add_argument(
                "--interval",
                type=int,
                default=3600,
                help="Seconds between completed runs; minimum 60.",
            )
        p.add_argument("--max-depth", type=int, default=6)
        p.add_argument("--workers", type=int, default=4)
        p.add_argument("--delay", type=float, default=0.5)
        p.add_argument("--timeout", type=float, default=20)
        p.add_argument("--retries", type=int, default=2)
        p.add_argument("--max-bytes", type=int, default=5_000_000)
        p.add_argument("--max-discovered", type=int, default=10_000)
        p.add_argument("--max-sitemaps", type=int, default=25)
        p.add_argument("--max-query-variants", type=int, default=20)
        p.add_argument(
            "--allow-host",
            action="append",
            default=[],
            help="Additional exact website host to crawl (e.g. www.example.com).",
        )
        p.add_argument(
            "--include-www",
            action="store_true",
            help="Include the seed host's exact www/non-www counterpart; retain robots and address checks.",
        )
        p.add_argument(
            "--exclude", action="append", default=[], help="Regex against full normalized URL."
        )
        p.add_argument(
            "--allow-private",
            action="store_true",
            help="Permit nonpublic IPs for an explicitly intended local/staging audit.",
        )
        p.add_argument("--no-sitemaps", action="store_true")
        p.add_argument("--keep-tracking", action="store_true")
        p.add_argument("--no-html", action="store_true")
        p.add_argument(
            "--resume",
            action="store_true",
            help="Continue the same snapshot; completed pages are not fetched again.",
        )
        p.add_argument(
            "--render",
            action="store_true",
            help="Also inspect JavaScript using local Playwright Chromium.",
        )
        p.add_argument("--render-wait-ms", type=int, default=1000)
        p.add_argument("--render-max-requests", type=int, default=100)
        p.add_argument(
            "--render-allow-host",
            action="append",
            default=[],
            help="Allow an exact additional host for browser assets/APIs only.",
        )
        p.add_argument(
            "--mode",
            choices=["auto", "http", "browser"],
            default="auto",
            help="Auto renders likely JavaScript shells; browser renders every HTML page.",
        )
        p.add_argument(
            "--robots",
            choices=["respect", "ignore"],
            default="respect",
            help="Ignore is an explicit override for authorized crawls; recorded in every run.",
        )
        p.add_argument(
            "--browser-assets",
            choices=["public", "allowlist"],
            default="public",
            help="Load public dependency hosts or restrict to the explicit host list.",
        )
        p.add_argument(
            "--wait-for-selector",
            default="",
            help="Wait for a visible CSS selector before capture.",
        )
        p.add_argument(
            "--render-settle-ms",
            type=int,
            default=1500,
            help="Maximum extra observation window for text/link stability.",
        )
        p.add_argument(
            "--scroll-steps",
            type=int,
            default=3,
            help="Bounded viewport scrolls to expose lazy content; 0 disables.",
        )
        p.add_argument(
            "--screenshot",
            action="store_true",
            help="Capture a viewport PNG; enables browser mode and image/font loading.",
        )
        p.add_argument("--headed", action="store_true", help="Show the local browser window.")
        p.add_argument(
            "--selectors",
            type=Path,
            help="JSON map of names to CSS selectors or selector/attribute/all objects.",
        )
        p.add_argument("--quiet", action="store_true")
        p.add_argument("--no-color", action="store_true")
    p = sub.add_parser("report", help="Regenerate reports from an existing local crawl database.")
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("search-performance", help="Review a private Search Console CSV offline.")
    p.add_argument("--input", type=Path, required=True, help="English Search Console table CSV.")
    p.add_argument(
        "--dimension", choices=["query", "page", "country", "device", "date"], required=True
    )
    p.add_argument("--out", type=Path, required=True)
    p.add_argument(
        "--crawl-out",
        type=Path,
        help="Optional saved crawl folder for exact page evidence (page dimension only).",
    )
    p.add_argument("--property", default="", help="Optional label for the exported property.")
    p.add_argument("--period", default="", help="Optional date-range label.")
    p.add_argument("--previous", type=Path, help="Optional separate CSV for an earlier period.")
    p.add_argument("--previous-period", default="")
    p.add_argument(
        "--comparison-context",
        default="",
        help="Describe matching property, search type and filters for both exports.",
    )
    p.add_argument("--min-impressions", type=int, default=100)
    p.add_argument(
        "--max-ctr",
        type=float,
        default=2.0,
        help="Configurable screening threshold, not a benchmark.",
    )
    p = sub.add_parser("lighthouse-review", help="Review a saved Lighthouse JSON report offline.")
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser(
        "entity-review",
        help="Review saved JSON-LD identities; candidates are not schema defects or authority scores.",
    )
    p.add_argument("--crawl", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser(
        "present", help="Export an offline BeyondSEO-branded HTML/PDF client report."
    )
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="Reviewed report-content JSON.")
    source.add_argument(
        "--audit", type=Path, help="Existing audit.json; preserve its findings and limits."
    )
    source.add_argument(
        "--performance", type=Path, help="Private search-performance.json evidence."
    )
    source.add_argument("--lighthouse", type=Path, help="Private lighthouse-review.json evidence.")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--format", choices=["both", "html", "pdf"], default="both")
    p.add_argument(
        "--overwrite",
        action="store_true",
        help="Replace the report set, retiring earlier formats verified by the manifest.",
    )
    p = sub.add_parser(
        "doctor", help="Check runtime; optionally probe target and search separately."
    )
    p.add_argument("--target")
    p.add_argument("--query")
    p.add_argument("--out", type=Path)
    p.add_argument(
        "--no-browser", action="store_true", help="Skip browser launch and rendering probes."
    )
    from .research_cli import add_commands

    add_commands(sub)
    sub.add_parser(
        "browser-setup", help="Check first; install missing free Chromium support in this runtime."
    )
    p = sub.add_parser("readiness", help="Explain search and answer readiness from saved evidence.")
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("compare", help="Compare two snapshots of the same website.")
    p.add_argument("--before", type=Path, required=True)
    p.add_argument("--after", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("backlinks", help="Check supplied source pages for links to a website.")
    p.add_argument("--sources", type=Path, required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--max-sources", type=int, default=30)
    p.add_argument("--mode", choices=["http", "auto", "browser"], default="auto")
    p.add_argument("--allow-private", action="store_true")
    p.add_argument("--brand", default="", help="Brand name to verify mentions in captured pages.")
    p.add_argument("--alias", action="append", default=[])
    p.add_argument(
        "--no-follow-redirects",
        action="store_true",
        help="Keep redirected source hosts within the initial scope.",
    )
    p = sub.add_parser(
        "search-plan",
        help="Prepare a bounded Google discovery plan; does not claim to run searches.",
    )
    p.add_argument("--target", required=True)
    p.add_argument("--brand", required=True)
    p.add_argument("--pages", type=int, default=5)
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser(
        "search-import", help="Extract candidate links from saved public search result HTML."
    )
    p.add_argument("--html", type=Path, nargs="+", required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--query", required=True)
    p.add_argument("--captured-at", required=True)
    p.add_argument("--engine", default="Google")
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser(
        "reputation", help="BeyondSEO's estimated reputation score from verified source evidence."
    )
    inputs = p.add_mutually_exclusive_group(required=True)
    inputs.add_argument(
        "--sources", type=Path, help="Discovered source CSV; pages are fetched and verified."
    )
    inputs.add_argument(
        "--evidence",
        type=Path,
        help="Reuse a prior brand-aware backlinks.json; no new live checks.",
    )
    p.add_argument("--target", required=True)
    p.add_argument("--brand", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--max-sources", type=int, default=50)
    p.add_argument("--search-pages", type=int, default=5)
    p.add_argument("--mode", choices=["http", "auto", "browser"], default="auto")
    p.add_argument("--alias", action="append", default=[])
    p.add_argument("--related-host", action="append", default=[])
    p.add_argument("--allow-private", action="store_true")
    edit = sub.add_parser("edit", help="Stage, apply or roll back a reviewed content file.")
    actions = edit.add_subparsers(dest="action", required=True)
    for action in ("plan", "apply", "rollback"):
        p = actions.add_parser(action)
        target = p.add_mutually_exclusive_group(required=True)
        target.add_argument("--site", type=Path, help="Existing local site root.")
        target.add_argument(
            "--connection",
            type=Path,
            help="SFTP/FTPS profile with environment-variable references.",
        )
        if action == "plan":
            p.add_argument(
                "--file", required=True, help="Relative path of an existing website content file."
            )
            p.add_argument("--replacement", type=Path, required=True)
            p.add_argument("--out", type=Path, required=True)
        else:
            p.add_argument("--plan", type=Path, required=True)
            p.add_argument(
                "--expect-plan", required=True, help="SHA-256 of the reviewed plan.json."
            )
    if extensions:
        from . import google_access, offsite, onsite, projects

        onsite.register(sub)
        projects.register(sub)
        google_access.register(sub)
        offsite.register(sub)
    p = sub.add_parser(
        "browser-evidence",
        help="Import actual permitted source-page browser observations; no browser is launched.",
    )
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--brand", default="")
    p.add_argument("--alias", action="append", default=[])
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser(
        "capture-import",
        help="Review supplied public page HTML or observed text offline.",
    )
    p.add_argument("--input", type=Path, required=True, help="JSON capture manifest.")
    p.add_argument("--out", type=Path, required=True, help="New private output folder.")
    return root


class OutputLock:
    def __init__(self, out):
        self.path = out / "crawl.lock"

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            raise ValueError(
                "crawl.lock exists. Stop the other crawl; remove a stale lock only after checking its recorded PID."
            )
        with os.fdopen(fd, "w") as f:
            json.dump({"pid": os.getpid()}, f)
        return self

    def __exit__(self, *args):
        self.path.unlink(missing_ok=True)


def main(argv=None):
    arguments = list(sys.argv[1:] if argv is None else argv)
    try:
        # doctor must be able to report a runtime whose dependencies are still missing.
        args = parser(extensions=arguments[:1] != ["doctor"]).parse_args(arguments)
    except ModuleNotFoundError as exc:
        print(
            f"Missing dependency: {exc.name}. Prepare the runtime with scripts/setup.py "
            "(use --venv with a writable folder if the skill folder is read-only).",
            file=sys.stderr,
        )
        return 2
    if args.command == "capture-import":
        from .evidence import import_captures

        try:
            result = import_captures(args.input, args.out)
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            print("Page capture import failed: " + str(exc), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["inspected"] else 1
    if args.command == "browser-evidence":
        from .backlinks import import_browser_evidence

        try:
            result = import_browser_evidence(
                args.input, args.target, args.out, args.brand, args.alias
            )
        except (OSError, ValueError, TypeError, KeyError) as exc:
            print("Browser evidence import failed: " + str(exc), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.command == "entity-review":
        from .review import entity_review

        try:
            result = entity_review(args.crawl, args.out)
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            print("Entity review failed: " + str(exc), file=sys.stderr)
            return 2
        print(
            json.dumps(
                {
                    "status": result["status"],
                    "observed_definitions": len(result["entities"]),
                    "review_candidates": len(result["review_candidates"]),
                    "out": str(args.out),
                },
                indent=2,
            )
        )
        return 0
    if args.command in {"google", "publish"}:
        from . import google_access, offsite

        try:
            result = (google_access if args.command == "google" else offsite).execute(args)
        except google_access.GoogleFailure as exc:
            print(json.dumps(exc.result(), indent=2))
            return 1
        except (OSError, ValueError, TypeError, KeyError) as exc:
            print("Account/publishing operation failed: " + str(exc), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result.get("status") in {"unavailable", "partial"} else 0
    if args.command == "lighthouse-review":
        from .review import lighthouse_review

        try:
            result = lighthouse_review(args.input, args.out)
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            print("Lighthouse review failed: " + str(exc), file=sys.stderr)
            return 2
        print(
            json.dumps(
                {
                    "status": result["status"],
                    "observed_metrics": sum(m["status"] == "observed" for m in result["metrics"]),
                    "out": str(args.out),
                },
                indent=2,
            )
        )
        return 1 if result["status"] == "failed" else 0
    if args.command == "search-performance":
        from .review import search_performance

        try:
            result = search_performance(
                args.input,
                args.out,
                args.dimension,
                args.previous,
                args.property,
                args.period,
                args.previous_period,
                args.comparison_context,
                args.min_impressions,
                args.max_ctr,
                args.crawl_out,
            )
        except (OSError, ValueError, TypeError) as exc:
            print("Search performance review failed: " + str(exc), file=sys.stderr)
            return 2
        print(
            json.dumps(
                {
                    "status": "complete",
                    "dimension": result["dimension"],
                    "input_rows": result["input_rows"],
                    "review_candidates": len(result["review_candidates"]),
                    "out": str(args.out),
                },
                indent=2,
            )
        )
        return 0
    if args.command in {"project", "onsite"}:
        from . import onsite, projects

        try:
            result = (projects if args.command == "project" else onsite).execute(args)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print("Project operation failed: " + str(exc), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if args.command == "project" and args.project_action == "update":
            # Recording a blocked/failed job is a successful ledger operation.
            return 0
        return 1 if result.get("status") in {"failed", "blocked", "needs_inspection"} else 0
    if args.command == "browser-setup":
        from .doctor import prepare_browser

        result = prepare_browser()
        print(json.dumps(result, indent=2))
        return 0 if result["status"] in ("ready", "already_ready") else 1
    if args.command == "doctor":
        from .doctor import check_environment

        return check_environment(
            args.target, args.query, args.out, check_browser=not args.no_browser
        )
    if args.command == "present":
        from .reports import export_report, from_audit, from_lighthouse, from_performance

        try:
            source = args.input or args.audit or args.performance or args.lighthouse
            if source.stat().st_size > 5_000_000:
                raise ValueError(
                    "Report input exceeds 5 MB; split the report or keep raw evidence in a separate appendix."
                )
            data = json.loads(source.read_text(encoding="utf-8-sig"))
            if args.audit:
                data = from_audit(data)
            elif args.performance:
                data = from_performance(data)
            elif args.lighthouse:
                data = from_lighthouse(data)
            result = export_report(data, args.out, args.format, args.overwrite)
        except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
            print("Report export failed: " + str(exc), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "complete" else 1
    if not importlib.util.find_spec("bs4"):
        print(
            "Install local dependencies from the repository: python -m pip install -e .",
            file=sys.stderr,
        )
        return 2
    from beyondseo.engine import Crawler
    from beyondseo.network import Config

    crawler = None
    try:
        if args.command in (
            "discover",
            "profile",
            "competitors",
            "audit",
            "research-plan",
            "compare-reputation",
            "swarm-plan",
            "agent-setup",
        ):
            from .research_cli import execute

            result = execute(args)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.command in (
            "readiness",
            "compare",
            "backlinks",
            "edit",
            "reputation",
            "search-plan",
            "search-import",
        ):
            if args.command == "readiness":
                from .review import export_readiness

                result = export_readiness(args.out)
            elif args.command == "compare":
                from .review import compare

                result = compare(args.before, args.after, args.out)
            elif args.command == "backlinks":
                from .backlinks import check_sources

                result = check_sources(
                    args.sources,
                    args.target,
                    args.out,
                    args.max_sources,
                    args.mode,
                    args.allow_private,
                    not args.no_follow_redirects,
                    args.brand,
                    args.alias,
                )
            elif args.command == "search-plan":
                from .reputation import search_plan

                result = search_plan(args.target, args.brand, args.out, args.pages)
            elif args.command == "search-import":
                from .reputation import import_search_html

                result = import_search_html(
                    args.html, args.target, args.query, args.captured_at, args.out, args.engine
                )
            elif args.command == "reputation":
                from .reputation import reputation

                result = reputation(
                    args.sources,
                    args.target,
                    args.brand,
                    args.out,
                    args.max_sources,
                    args.mode,
                    args.allow_private,
                    args.alias,
                    args.related_host,
                    args.search_pages,
                    args.evidence,
                )
            else:
                from .publishing import apply_change, open_store, stage

                store = open_store(args.site, args.connection)
                try:
                    result = (
                        stage(store, args.file, args.replacement, args.out)
                        if args.action == "plan"
                        else apply_change(
                            store, args.plan, args.expect_plan, args.action == "rollback"
                        )
                    )
                finally:
                    store.close()
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.command == "report":
            import sqlite3

            if not (args.out / "crawl.sqlite3").exists():
                raise ValueError("No crawl database in that directory.")
            with closing(sqlite3.connect(str(args.out / "crawl.sqlite3"))) as db:
                row = db.execute("SELECT value FROM meta WHERE key='config'").fetchone()
            if not row:
                raise ValueError("Missing crawl configuration")
            saved = json.loads(row[0])
            config = Config(**saved["config"])
            selectors = saved["selectors"]
        else:
            if args.next_pages is not None:
                if not args.resume or args.next_pages < 1 or args.max_pages is not None:
                    raise ValueError(
                        "Use --next-pages with --resume, a positive count and no --max-pages."
                    )
                import sqlite3

                database = args.out / "crawl.sqlite3"
                if not database.is_file():
                    raise ValueError("No saved crawl to continue.")
                with closing(sqlite3.connect(database)) as saved_db:
                    args.max_pages = (
                        saved_db.execute("SELECT COUNT(*) FROM pages").fetchone()[0]
                        + args.next_pages
                    )
            if args.max_pages is None:
                args.max_pages = (
                    len(set(args.only_url))
                    if args.only_url
                    else {"quick": 1, "standard": 15, "deep": 50}[args.audit_depth]
                )
            if args.audit_depth == "quick" and args.max_pages != 1:
                raise ValueError(
                    "Quick mode permits one page attempt; use standard/deep for a larger limit."
                )
            if args.command == "scrape":
                args.max_pages = 1
                args.no_sitemaps = True
            config = Config(
                url=args.url,
                selection=args.selection,
                selected_urls=args.only_url,
                max_pages=args.max_pages,
                max_depth=args.max_depth,
                workers=args.workers,
                delay=args.delay,
                timeout=args.timeout,
                retries=args.retries,
                max_bytes=args.max_bytes,
                max_discovered=args.max_discovered,
                max_sitemaps=args.max_sitemaps,
                max_query_variants=args.max_query_variants,
                allow_hosts=args.allow_host,
                include_www=args.include_www,
                exclude=args.exclude,
                allow_private=args.allow_private,
                sitemaps=not args.no_sitemaps,
                drop_tracking=not args.keep_tracking,
                save_html=not args.no_html,
                render=args.render or args.screenshot,
                render_wait_ms=args.render_wait_ms,
                render_max_requests=args.render_max_requests,
                render_allow_hosts=args.render_allow_host,
                render_mode=args.mode,
                robots_policy=args.robots,
                render_asset_policy=args.browser_assets,
                wait_for_selector=args.wait_for_selector,
                render_settle_ms=args.render_settle_ms,
                scroll_steps=args.scroll_steps,
                screenshot=args.screenshot,
                headless=not args.headed,
            )
            selectors = json.loads(args.selectors.read_text()) if args.selectors else {}
            from bs4 import BeautifulSoup

            if not isinstance(selectors, dict):
                raise ValueError("Selectors must be a JSON object.")
            for spec in selectors.values():
                if not isinstance(spec, (str, dict)):
                    raise ValueError("Each selector must be a string or object.")
                try:
                    BeautifulSoup("", "html.parser").select(
                        spec if isinstance(spec, str) else spec["selector"]
                    )
                except Exception as e:
                    raise ValueError("Invalid selector: " + str(e)) from e
            if config.wait_for_selector:
                try:
                    BeautifulSoup("", "html.parser").select(config.wait_for_selector)
                except Exception as e:
                    raise ValueError("Invalid wait selector: " + str(e)) from e
        with OutputLock(args.out):
            if args.command == "watch":
                from .monitor import watch

                if args.resume:
                    raise ValueError(
                        "Watch needs a fresh series; resume an individual crawl with crawl --resume."
                    )
                result = watch(
                    config, args.out, args.cycles, args.interval, args.quiet, selectors=selectors
                )
                print(json.dumps(result, ensure_ascii=False, indent=2))
                return 0 if result["status"] == "completed" else 1
            crawler = Crawler(
                config,
                args.out,
                resume=args.command == "report" or args.resume,
                selectors=selectors,
            )
            if args.command != "report":
                if args.quiet:
                    crawler.log = lambda _: None
                elif sys.stderr.isatty() and not args.no_color and os.getenv("NO_COLOR") is None:
                    try:
                        from colorama import Fore, Style, just_fix_windows_console

                        just_fix_windows_console()

                        def log(msg):
                            status = int(msg.split("] ", 1)[1].split(" ", 1)[0])
                            color = (
                                Fore.RED
                                if " — " in msg or status >= 400
                                else Fore.YELLOW
                                if status >= 300
                                else Fore.GREEN
                            )
                            print(color + msg + Style.RESET_ALL, file=sys.stderr, flush=True)

                        crawler.log = log
                    except ImportError:
                        pass
                summary = crawler.run()
            else:
                summary = crawler.export()
            print(json.dumps(summary, ensure_ascii=False, indent=2))
            # Distinguish wholly unsuccessful runs from useful partial results.
            return 0 if summary["html_documents"] else 1
    except (ValueError, OSError, KeyError, TypeError) as e:
        print("Error: " + str(e), file=sys.stderr)
        return 2
    finally:
        if crawler:
            crawler.close()


if __name__ == "__main__":
    sys.exit(main())
