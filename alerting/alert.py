#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path
import yaml
from rich.console import Console

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--rules", required=True)
    p.add_argument("--logdir", required=True)
    args = p.parse_args()

    rules = yaml.safe_load(Path(args.rules).read_text(encoding="utf-8"))
    logdir = Path(args.logdir)

    Console().print(f"[bold]Starter[/bold]: scan {logdir} using rules {rules}.")
    Console().print("Implement: keyword/rate rules + notifier plugins (webhook/email/SNS).")

if __name__ == "__main__":
    main()
