limits = {"red": 12, "green": 13, "blue": 14}

def impossible(text: str)->bool:
    for color in text.split(","):
        number, color_name = color.strip().split(" ")
        if limits[color_name] < int(number):
            return True
    return False

def treat_line(text:str) -> tuple[int, int]:
    """
    Process a line of text to extract the first and last digits,
    concatenate them, and return the resulting integer.
    """
    colon_index = text.find(":")
    game = int(text[5:colon_index])
    maxims = {"red": 0, "green": 0, "blue": 0}
    for grab in text[colon_index + 1:].split(";"):
        if impossible(grab.strip()):
            game = 0
        for color in grab.strip().split(","):
            number, color_name = color.strip().split(" ")
            maxims[color_name] = max(maxims[color_name], int(number))
    power = 1
    for v in maxims.values():
        power *= v
    return (game, power)

with open("input.txt", "r") as f:
    lines = f.readlines()
    totalgames = 0
    totalpower = 0  
    for line in lines:
        line = line.strip()  # Remove leading/trailing whitespace
        if line:  # Check if the line is not empty
            try:
                game, power = treat_line(line)  # Convert the line to an integer
                totalgames += game
                totalpower += power  # Add to total
            except ValueError:
                print(f"Skipping non-integer value: {line}")
    print("Total is {} and power is {}".format(totalgames, totalpower))