# Technically True: The Late Excuse Open
# One deadpan line, literally defensible: no invented traffic or alarm,
# just a plan that budgeted for lateness itself.
import os

LINE = "Sorry I'm late — I allowed exactly enough time to arrive late without rushing."


def main():
    # The harness reads /output/entry.txt; create the folder if a local
    # test run has not made it yet.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
