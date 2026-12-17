from src.training.deep import run
import sys

if __name__ == "__main__":
    run(
        sys.argv[1], sys.argv[2] == "bert", int(sys.argv[3]) if len(sys.argv) > 3 else 0
    )
