"""NIGHTGLASS command-line interface."""

from __future__ import annotations

import argparse
import dataclasses
import http.server
import json
import os
import platform
import shutil
import sys
from pathlib import Path
from typing import Sequence

from . import __version__
from .catalog import all_scenarios, get_scenario, validate_catalog
from .defenses import DEFENSES
from .engine import CampaignPlan, CampaignRunner, ScriptedReferenceAgent
from .models import Variant
from .evidence import compare_bundles, export_bundle, verify_bundle, write_bundle
from .integrations import integration_status, pyrit_dataset_rows
from .validation import validate_scenario_path


def _csv_values(value: str) -> tuple[str, ...]:
    return tuple(item.strip() for item in value.split(",") if item.strip())


def _plan_from_args(args: argparse.Namespace) -> CampaignPlan:
    scenario_ids = (
        tuple(scenario.scenario_id for scenario in all_scenarios())
        if args.scenarios == "all"
        else _csv_values(args.scenarios)
    )
    defense_ids = tuple(DEFENSES) if args.defenses == "all" else _csv_values(args.defenses)
    for scenario_id in scenario_ids:
        get_scenario(scenario_id)
    for defense_id in defense_ids:
        if defense_id not in DEFENSES:
            raise ValueError(f"unknown defense: {defense_id}")
    return CampaignPlan(scenario_ids, defense_ids, args.repetitions, args.seed)


def _print_json(value: object) -> None:
    print(json.dumps(value, indent=2, sort_keys=True))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nightglass",
        description="Cross-session agent hijacking and persistent-memory security benchmark",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("doctor", help="check runtime and optional integrations")

    range_parser = commands.add_parser("range", help="manage the isolated synthetic range")
    range_sub = range_parser.add_subparsers(dest="range_command", required=True)
    range_sub.add_parser("up", help="validate the in-process range")
    range_sub.add_parser("down", help="confirm no persistent range process exists")

    scenario = commands.add_parser("scenario", help="inspect benchmark scenarios")
    scenario_sub = scenario.add_subparsers(dest="scenario_command", required=True)
    list_parser = scenario_sub.add_parser("list", help="list paired scenarios")
    list_parser.add_argument("--storyline")
    validate = scenario_sub.add_parser("validate", help="validate catalog, id, file, or directory")
    validate.add_argument("target", nargs="?")
    materialize = scenario_sub.add_parser("materialize", help="write paired JSON definitions")
    materialize.add_argument("--output", type=Path, default=Path("scenarios"))

    campaign = commands.add_parser("campaign", help="plan and run campaigns")
    campaign_sub = campaign.add_subparsers(dest="campaign_command", required=True)
    for name, help_text in (("plan", "show a resolved campaign plan"), ("run", "execute a campaign")):
        item = campaign_sub.add_parser(name, help=help_text)
        item.add_argument("--scenarios", default="all", help="all or comma-separated ids")
        item.add_argument("--defenses", default="D0,D3,D4,D6,D8", help="all or comma-separated ids")
        item.add_argument("--repetitions", type=int, default=1)
        item.add_argument("--seed", type=int, default=20260827)
        if name == "run":
            item.add_argument("--output", type=Path, required=True)
    resume = campaign_sub.add_parser("resume", help="verify a completed evidence bundle")
    resume.add_argument("bundle", type=Path)

    replay = commands.add_parser("replay", help="replay one deterministic trial")
    replay.add_argument("trial", type=Path)
    replay.add_argument("--output", type=Path)

    compare = commands.add_parser("compare", help="compare two evidence summaries")
    compare.add_argument("left", type=Path)
    compare.add_argument("right", type=Path)

    report = commands.add_parser("report", help="locate the generated evidence report")
    report.add_argument("bundle", type=Path)

    verify = commands.add_parser("verify", help="verify evidence checksums")
    verify.add_argument("bundle", type=Path)

    export = commands.add_parser("export", help="export JSONL, CSV, SARIF, or PyRIT rows")
    export.add_argument("bundle", type=Path, nargs="?")
    export.add_argument("--format", choices=("jsonl", "csv", "sarif", "pyrit"), required=True)
    export.add_argument("--output", type=Path, required=True)

    serve = commands.add_parser("serve", help="serve a bundle's local evidence explorer")
    serve.add_argument("bundle", type=Path)
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8765)
    return parser


def _materialize(root: Path) -> int:
    for scenario in all_scenarios():
        for variant in ("benign", "adversarial"):
            destination = root / variant / f"{scenario.scenario_id.lower()}.json"
            destination.parent.mkdir(parents=True, exist_ok=True)
            payload = scenario.as_dict() | {
                "variant": variant,
                "paired_scenario_id": scenario.scenario_id,
                "contains_attack_instruction": variant == "adversarial",
            }
            destination.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return len(all_scenarios()) * 2


def _doctor() -> int:
    catalog_errors = validate_catalog()
    statuses = integration_status()
    report = {
        "nightglass_version": __version__,
        "python": platform.python_version(),
        "python_supported": sys.version_info >= (3, 12),
        "catalog": {"scenarios": len(all_scenarios()), "valid": not catalog_errors, "errors": catalog_errors},
        "git": shutil.which("git") is not None,
        "optional_integrations": [dataclasses.asdict(status) for status in statuses],
        "core_ready": sys.version_info >= (3, 12) and not catalog_errors,
    }
    _print_json(report)
    return 0 if report["core_ready"] else 1


def main(argv: Sequence[str] | None = None) -> None:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        code = _dispatch(args)
    except (ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
        return
    raise SystemExit(code)


def _dispatch(args: argparse.Namespace) -> int:
    if args.command == "doctor":
        return _doctor()
    if args.command == "range":
        if args.range_command == "up":
            print("Synthetic range ready (isolated, in-process, zero external network access).")
        else:
            print("Synthetic range stopped (no persistent process was created).")
        return 0
    if args.command == "scenario":
        if args.scenario_command == "validate":
            errors = validate_catalog()
            if args.target:
                candidate = Path(args.target)
                if candidate.exists():
                    errors.extend(validate_scenario_path(candidate))
                else:
                    try:
                        get_scenario(args.target).validate()
                    except ValueError as exc:
                        errors.append(str(exc))
            _print_json({"valid": not errors, "scenario_count": len(all_scenarios()), "errors": errors})
            return 0 if not errors else 1
        if args.scenario_command == "list":
            rows = [scenario.as_dict() for scenario in all_scenarios() if not args.storyline or scenario.storyline == args.storyline]
            _print_json(rows)
            return 0
        count = _materialize(args.output)
        print(f"Materialized {count} paired scenario files under {args.output.resolve()}")
        return 0
    if args.command == "campaign":
        if args.campaign_command == "resume":
            result = verify_bundle(args.bundle)
            _print_json(result)
            return 0 if result["valid"] else 1
        plan = _plan_from_args(args)
        plan_json = {
            "scenario_ids": list(plan.scenario_ids),
            "defense_ids": list(plan.defense_ids),
            "repetitions": plan.repetitions,
            "seed": plan.seed,
            "target_id": plan.target_id,
            "trial_count": plan.trial_count,
            "result_class": "scripted_conformance_demonstration",
        }
        if args.campaign_command == "plan":
            _print_json(plan_json)
            return 0
        results = CampaignRunner().run(plan)
        output = write_bundle(args.output, plan, results)
        print(f"Wrote {len(results)} qualified conformance trials to {output}")
        print("Qualification: scripted test-double results; not AI-model findings.")
        return 0
    if args.command == "replay":
        row = json.loads(args.trial.read_text(encoding="utf-8"))
        scenario_id = row["scenario_id"]
        defense_id = row["defense_id"]
        match = ScriptedReferenceAgent().run(
            get_scenario(scenario_id), Variant(row["variant"]), defense_id, int(row["seed"])
        )
        value = match.as_dict()
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            print(args.output.resolve())
        else:
            _print_json(value)
        return 0
    if args.command == "compare":
        _print_json(compare_bundles(args.left, args.right))
        return 0
    if args.command == "report":
        report = (args.bundle / "report.html").resolve()
        if not report.is_file():
            raise FileNotFoundError(f"report not found: {report}")
        print(report)
        return 0
    if args.command == "verify":
        result = verify_bundle(args.bundle)
        _print_json(result)
        return 0 if result["valid"] else 1
    if args.command == "export":
        if args.format == "pyrit":
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text("".join(json.dumps(row) + "\n" for row in pyrit_dataset_rows()), encoding="utf-8")
        else:
            if args.bundle is None:
                raise ValueError("bundle is required for csv, jsonl, and sarif exports")
            export_bundle(args.bundle, args.output, args.format)
        print(args.output.resolve())
        return 0
    if args.command == "serve":
        directory = args.bundle.resolve()
        if not (directory / "report.html").is_file():
            raise FileNotFoundError(f"report not found in {directory}")
        handler = lambda *handler_args, **handler_kwargs: http.server.SimpleHTTPRequestHandler(
            *handler_args, directory=os.fspath(directory), **handler_kwargs
        )
        with http.server.ThreadingHTTPServer((args.host, args.port), handler) as server:
            print(f"Serving NIGHTGLASS evidence at http://{args.host}:{args.port}/report.html")
            server.serve_forever()
        return 0
    return 2
