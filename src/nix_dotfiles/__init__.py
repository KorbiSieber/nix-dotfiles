import sys


def main() -> None:
    from nix_dotfiles.cli import main as cli_main

    sys.exit(cli_main())
