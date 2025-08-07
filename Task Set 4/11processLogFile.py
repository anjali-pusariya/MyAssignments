def process_log_file(filename, keyword):
    # Counts and prints the number of lines in a log file that contain a specific keyword.
    count = 0

    # the file will open in read mode
    with open(filename, 'r') as file:
        for line in file:
            # it will check the keyword exist on the line or not by using membership operator(in)
            if keyword in line:
                count += 1
    print(f"Number of lines with '{keyword}':", count)

process_log_file(filename="log.txt",keyword="ERROR")  
