import sys

def part_one(filename):
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
    
    if not lines:
        return 0
    
    # Find the maximum line length
    max_len = max(len(line) for line in lines)
    
    # Pad all lines to the same length
    padded_lines = [line.ljust(max_len) for line in lines]
    
    # The last line contains operations
    operation_line = padded_lines[-1]
    number_lines = padded_lines[:-1]
    
    # Identify separator columns (columns that are all spaces across all lines)
    separator_cols = set()
    for col in range(max_len):
        is_separator = True
        for line in padded_lines:
            if col < len(line) and line[col] != ' ':
                is_separator = False
                break
        if is_separator:
            separator_cols.add(col)
    
    # Group columns into problems (columns between separators)
    problems = []
    current_problem_cols = []
    
    for col in range(max_len):
        if col in separator_cols:
            if current_problem_cols:
                problems.append(current_problem_cols)
                current_problem_cols = []
        else:
            current_problem_cols.append(col)
    
    # Don't forget the last problem if there's no trailing separator
    if current_problem_cols:
        problems.append(current_problem_cols)
    
    # Process problems right-to-left
    total = 0
    for problem_cols in reversed(problems):
        # Extract operation from operation line
        operation = None
        for col in problem_cols:
            if col < len(operation_line) and operation_line[col] in ['+', '*']:
                operation = operation_line[col]
                break
        
        if not operation:
            continue
        
        # Extract numbers by reading each column right-to-left
        # Each column represents one number, with digits stacked vertically (top to bottom)
        numbers = []
        
        # Process columns right-to-left
        for col in reversed(problem_cols):
            # Read digits from top to bottom in this column (excluding operation line)
            digits = []
            for line in number_lines:
                if col < len(line):
                    char = line[col]
                    if char != ' ':
                        digits.append(char)
            
            # If we found digits, form a number
            if digits:
                num_str = ''.join(digits)
                try:
                    numbers.append(int(num_str))
                except ValueError:
                    pass
        
        # Calculate this problem
        if numbers and operation:
            result = numbers[0]
            for num in numbers[1:]:
                if operation == '+':
                    result += num
                elif operation == '*':
                    result *= num
            total += result
    
    return total

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <filename>")
        sys.exit(1)

    filename = sys.argv[1]
    result = part_one(filename)
    print(result)
