import random
import string
import json
import os 
import argparse
def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

DB_FILE = "links.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return{}
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(db):
    with open (DB_FILE, "w") as f:
        json.dump(db, f, indent=2)

db = load_db()

def shorten(url) :
    for code, saved_url in db.items():
        if saved_url == url:
            return code
    code = generate_code()
    db[code] = url
    save_db(db)
    return code

parser = argparse.ArgumentParser(description="Acortador de URLs")
subparsers = parser.add_subparsers(dest="command")

p_shorten = subparsers.add_parser("shorten")
p_shorten.add_argument("url")

p_resolve = subparsers.add_parser("resolve")
p_resolve.add_argument("code")

subparsers.add_parser("list")

args = parser.parse_args()

if args.command == "shorten":
    code = shorten(args.url)
    print(f"{code} -> {args.url}")
elif args.command == "resolve":
    print(db.get(args.code, "Código no encontrado"))
elif args.command == "list":
    for code, url in db.items():
        print(f"{code} -> {url}")
