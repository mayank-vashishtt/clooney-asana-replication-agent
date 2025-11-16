from __future__ import annotations

import os
import logging
import argparse

from .runner import run_agent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Clooney – Web App Cloning Agent")
    parser.add_argument("--target", type=str, required=True, help="Target app identifier, e.g. 'asana'")
    parser.add_argument("--pages", type=str, required=True, help="Comma-separated list of pages to replicate")
    parser.add_argument("--mode", type=str, default="both", choices=["frontend", "backend", "both"])
    return parser.parse_args()


def main() -> None:
    level = logging.DEBUG if os.getenv("AGENT_DEBUG") else logging.INFO
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    logger = logging.getLogger("agent.main")

    args = parse_args()
    pages = [p.strip() for p in args.pages.split(",") if p.strip()]
    logger.info("Starting agent: target=%s pages=%s mode=%s", args.target, pages, args.mode)

    try:
        results = run_agent(target=args.target, pages=pages, mode=args.mode)
        logger.info("Agent finished. Results: %s", results)
    except Exception as e:
        logger.exception("Agent failed: %s", e)
        raise


if __name__ == "__main__":  # pragma: no cover
    main()