"""GitHub 练习脚本。"""


def greet(name: str) -> str:
    """返回一个简单的问候语。"""
    return f"Hello, {name}!"


def main() -> None:
    print(greet("GitHub"))


if __name__ == "__main__":
    main()
