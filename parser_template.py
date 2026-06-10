import argparse

parser = argparse.ArgumentParser()
parser.add_argument("action")
parser.add_argument("--name")
parser.add_argument("--age", type=int)
user_parser = parser.add_subparsers()

args = parser.parse_args()

if args.action == "add":
    print(f"Adding user {args.name}, age {args.age}")
if args.action == "list-users":
    print("Listing users")
elif args.action == "create user":
    pass




