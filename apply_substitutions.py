import sys

def apply_substitutions(input_filepath, substitutions_filepath='substitutions.txt'):
    """
    Applies substitutions from a file to another file's content.
    """
    substitutions = {}
    with open(substitutions_filepath, 'r') as f:
        for line in f:
            parts = line.strip().split(' -> ', 1) # Split only once
            if len(parts) == 2:
                source, target = parts
                substitutions[source] = target

    with open(input_filepath, 'r') as f:
        for line in f:
            for source, target in substitutions.items():
                line = line.replace(source, target)
            print(line, end='')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python apply_substitutions.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    apply_substitutions(input_file)
