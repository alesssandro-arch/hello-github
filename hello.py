import sys


def greet(name: str = "GitHub") -> str:
    return f"Hello, {name}!"


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "GitHub"
    print(greet(name))


if __name__ == "__main__":
    main()
