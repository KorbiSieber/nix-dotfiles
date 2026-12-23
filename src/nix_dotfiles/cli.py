import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

from pydantic import ValidationError

from nix_dotfiles.services.config.loader import DesignConfigLoader


def _render(args: argparse.Namespace) -> int:
    try:
        config = DesignConfigLoader.from_yaml(args.theme)
    except FileNotFoundError:
        print(f"error: {args.theme} not found", file=sys.stderr)
        return 1
    except ValidationError as error:
        print(f"error: {args.theme} is invalid\n{error}", file=sys.stderr)
        return 1
    for path in config.write_all(args.out):
        print(path)
    return 0


def _gallery(args: argparse.Namespace) -> int:
    if importlib.util.find_spec("streamlit") is None:
        print(
            "error: the gallery needs the `gallery` dependency group:\n"
            "  uv run --group gallery nix-dotfiles gallery",
            file=sys.stderr,
        )
        return 1
    app = Path(__file__).parent / "services" / "gallery" / "app.py"
    command = [sys.executable, "-m", "streamlit", "run", str(app)]
    if args.port is not None:
        command.append(f"--server.port={args.port}")
    # Everything after `--` reaches the app's sys.argv (see gallery/theme.py).
    command += ["--", "--theme", str(args.theme.resolve())]
    try:
        return subprocess.run(command, check=False).returncode
    except KeyboardInterrupt:
        return 130


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nix-dotfiles",
        description="Render plotting configs from one theme.yaml, and preview them.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    render = commands.add_parser(
        "render",
        help="write matplotlibrc, plotly template JSON and streamlit config.toml",
    )
    render.add_argument(
        "theme",
        nargs="?",
        type=Path,
        default=Path("theme.yaml"),
        help="theme file (default: theme.yaml)",
    )
    render.add_argument(
        "--out",
        type=Path,
        default=Path("build"),
        help="output directory (default: build/)",
    )
    render.set_defaults(func=_render)

    gallery = commands.add_parser("gallery", help=GALLERY_HELP)
    _add_gallery_arguments(gallery)
    gallery.set_defaults(func=_gallery)

    args = parser.parse_args(argv)
    return args.func(args)


GALLERY_HELP = "run a Streamlit app that shows the installed theme"


def _add_gallery_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "theme",
        nargs="?",
        type=Path,
        default=Path("theme.yaml"),
        help="theme file for the palette page (default: theme.yaml)",
    )
    parser.add_argument(
        "--port", type=int, help="server port (default: from config.toml)"
    )


def gallery_main(argv: list[str] | None = None) -> int:
    """The `gallery` script: same as `nix-dotfiles gallery`."""
    parser = argparse.ArgumentParser(prog="gallery", description=GALLERY_HELP)
    _add_gallery_arguments(parser)
    return _gallery(parser.parse_args(argv))
