import argparse
from queue import init_db, add_account

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cmd")

    args = parser.parse_args()

    if args.cmd == "init":
        init_db()
        print("DB initialized")

    elif args.cmd == "add":
        print("Add logic here")
