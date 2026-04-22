import argparse
import os

def main():
    parser = argparse.ArgumentParser(description='CLI tool')
    parser.add_argument('-n', '--name', help='your name', required=True)
    parser.add_argument('-a', '--age', help='your age', type=int, required=True)
    parser.add_argument('-c', '--city', help='your city')
    args = parser.parse_args()

    print(f'Hello, {args.name}!')
    print(f'You are {args.age} years old.')
    if args.city:
        print(f'You are from {args.city}.')

    if args.age < 18:
        print('You are too young!')
    elif args.age < 65:
        print('You are an adult!')
    else:
        print('You are a senior!')

def create_file():
    parser = argparse.ArgumentParser(description='Create file')
    parser.add_argument('-f', '--filename', help='filename', required=True)
    parser.add_argument('-t', '--text', help='text to write')
    args = parser.parse_args()

    if os.path.exists(args.filename):
        print(f'File {args.filename} already exists!')
    else:
        with open(args.filename, 'w') as f:
            if args.text:
                f.write(args.text)
            print(f'File {args.filename} created!')

def read_file():
    parser = argparse.ArgumentParser(description='Read file')
    parser.add_argument('-f', '--filename', help='filename', required=True)
    args = parser.parse_args()

    if os.path.exists(args.filename):
        with open(args.filename, 'r') as f:
            print(f.read())
    else:
        print(f'File {args.filename} does not exist!')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CLI tool')
    subparsers = parser.add_subparsers(dest='command')

    main_parser = subparsers.add_parser('main')
    main_parser.add_argument('-n', '--name', help='your name', required=True)
    main_parser.add_argument('-a', '--age', help='your age', type=int, required=True)
    main_parser.add_argument('-c', '--city', help='your city')

    create_parser = subparsers.add_parser('create')
    create_parser.add_argument('-f', '--filename', help='filename', required=True)
    create_parser.add_argument('-t', '--text', help='text to write')

    read_parser = subparsers.add_parser('read')
    read_parser.add_argument('-f', '--filename', help='filename', required=True)

    args = parser.parse_args()

    if args.command == 'main':
        main()
    elif args.command == 'create':
        create_file()
    elif args.command == 'read':
        read_file()
    else:
        parser.print_help()