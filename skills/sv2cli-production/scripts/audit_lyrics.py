"""Compatibility entry point; all lyric-plan validation lives in sv2cli."""
import sys

try:
    import sv2cli.lyrics
    from sv2cli.cli import main
except ImportError:
    print("Install sv2cli 1.0.0 or newer in the Python environment running this script.", file=sys.stderr)
    raise SystemExit(2)

if __name__ == '__main__':
    raise SystemExit(main(['lyrics-check', *sys.argv[1:]]))
