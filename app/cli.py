# Command line parsing and dispatch; commands not built yet exit non-zero.
import argparse
import sys

from app import __version__

# command -> parent ticket
STUBS = {"setup": "#2", "serve": "#2"}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m app", description="Accessible UI regression workbench.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", metavar="command")
    sub.add_parser("setup", help="verify the local setup (not implemented yet)")
    serve = sub.add_parser("serve", help="open the local app (not implemented yet)")
    serve.add_argument("--port", type=int, default=8770)
    serve.add_argument("--data-dir", default="./data")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command is None:
        build_parser().print_help()
        return 0
    print(f"not implemented yet: see {STUBS[args.command]}", file=sys.stderr)
    return 1
