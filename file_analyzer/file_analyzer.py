import argparse
import sys
import os

def count_lines(content):
    return len(content.splitlines())

def count_words(content):
    return len(content.split())

def count_char(content, char):
    return content.count(char)

def to_upper(content):
    return content.upper()

def main():
    parser = argparse.ArgumentParser(description="Utilitaire d'Analyse de Fichiers")
    parser.add_argument("command", choices=["lines", "words", "char", "upper"], help="Type d'analyse")
    parser.add_argument("filename", help="Fichier cible")
    parser.add_argument("argument", nargs='?', help="Arg supp (ex: caractère)")

    args = parser.parse_args()

    if not os.path.exists(args.filename):
        print(f"Erreur : le fichier '{args.filename}' est introuvable.")
        sys.exit(1)

    try:
        with open(args.filename, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Erreur lecture: {e}")
        sys.exit(1)

    if args.command == "lines":
        print(count_lines(content))
    elif args.command == "words":
        print(count_words(content))
    elif args.command == "upper":
        print(to_upper(content))
    elif args.command == "char":
        if not args.argument:
            print("Erreur : veuillez indiquer un caractère à rechercher")
            sys.exit(1)
        print(count_char(content, args.argument))

if __name__ == "__main__":
    main()

