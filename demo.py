from __future__ import annotations

from ini_parser import INIParseError, parse, parse_file, render

def main() -> None:
    document = parse("[app]\nname = ini-parser\nport = 8080\n")
    print(render(document))


if __name__ == "__main__":
    main()
