"""Chạy benchmark BFS vs A* trên bộ level và lưu kết quả ra results.csv."""

from sokoban.benchmark import run_benchmark


def main():
    results = run_benchmark()
    results.to_csv("results.csv", index=False, encoding="utf-8-sig")
    print()
    print(results.to_string(index=False))
    print("\nĐã lưu kết quả vào results.csv")


if __name__ == "__main__":
    main()
