# Import module to fetch web content over HTTP
import urllib.request

# Import BeautifulSoup for parsing HTML content
from bs4 import BeautifulSoup

# Import random module for selecting riddles randomly
import random

# Import openpyxl for working with Excel files
import openpyxl


# Comment about exception handling used in program
# Explains KeyboardInterrupt and UnicodeEncodeError cases handled
# used to create a file if it doesn't exist--> workbook = openpyxl.Workbook()

# -------------------------------------------------------------------------
# CONFIGURATION
# -------------------------------------------------------------------------

# URL of the webpage to fetch riddles from
riddleUrl = "https://www.homemade-gifts-made-easy.com/riddles.html"

# Filename to save raw riddles text
riddleFileName = "riddles.txt"


# -------------------------------------------------------------------------
# FETCH & PARSE RIDDLES FROM WEBSITE
# -------------------------------------------------------------------------

# Define a function to fetch paragraph text from URL
def fetchRiddleText(url):
    # Open the URL and get the response object
    response = urllib.request.urlopen(url)
    
    # Read raw HTML content from the response
    htmlContent = response.read()
    
    # Parse the HTML content using BeautifulSoup with 'html.parser'
    soup = BeautifulSoup(htmlContent, 'html.parser')

    # Initialize an empty list to store paragraph texts
    paragraphTextList = []
    
    # Loop over all paragraph <p> elements found by BeautifulSoup
    for p in soup.find_all('p'):
        # Extract text content from each <p> and append to the list
        paragraphTextList.append(p.get_text())

    # Return the list of paragraph texts
    return paragraphTextList


# -------------------------------------------------------------------------
# WRITE ALL CONTENT TO FILE 
# -------------------------------------------------------------------------

# Define a function to write a list of text lines to a file
def writeTextToFile(textList, filename):
    # Try opening file in write mode (default encoding)
    try:
        file = open(filename, "w")
        # Loop over each line of text to write to file
        for line in textList:
            file.write(f"{line}\n")
    # If UnicodeEncodeError happens, open file with utf-8 encoding
    except UnicodeEncodeError:
        file = open(filename, "w", encoding="utf-8")
        # Write each line with utf-8 encoding
        for line in textList:
            file.write(f"{line}\n")
    # Always close the file after writing
    finally:
        file.close()


# -------------------------------------------------------------------------
# EXTRACT QUESTIONS AND ANSWERS ONLY
# -------------------------------------------------------------------------

# Define a function to extract lines starting with 'Q:' or 'A:'
def extractQuestionsAndAnswers(filename):
    # Try to open file in read mode (default encoding)
    try:
        file = open(filename, "r")  
        # Read all lines from the file
        rawLines = file.readlines()
    # If UnicodeDecodeError occurs, open with utf-8 encoding
    except UnicodeDecodeError:
        file = open(filename, "r", encoding="utf-8")  
        rawLines = file.readlines()
    # Close the file after reading
    finally:
        file.close()

    # Initialize list to hold only question and answer lines
    questionAnswerLines = []
    
    # Loop through each line in the raw lines
    for line in rawLines:
        # Check if line starts with 'Q:' or 'A:'
        if line[0:2] == "Q:" or line[0:2] == "A:":
            # Append matching lines to the list
            questionAnswerLines.append(line)

    # Return list of filtered question and answer lines
    return questionAnswerLines 


# -------------------------------------------------------------------------
# FORMAT [Q1,A1,Q2,A2...] INTO PAIRS [[Q1, A1], [Q2, A2], ...]
# -------------------------------------------------------------------------

# Define function to group questions and answers into pairs
def pairQuestionsWithAnswers(qaList):
    # Initialize empty list for paired Q&A
    formattedList = []
    # Loop through list in steps of 2 (Q and A)
    for i in range(0, len(qaList), 2):
        # Append slices of two items (Q and A) as sublists
        formattedList.append(qaList[i:i+2])
    # Return the list of question-answer pairs
    return formattedList


# -------------------------------------------------------------------------
# VALIDATE USER GUESS FORMAT
# -------------------------------------------------------------------------

# Define a function to check if user guess format is valid
def isValidGuess(guess):
    # Check if first character is an alphabet letter
    if not(guess[0].isalpha()) or not(guess[-1].isalpha()):
        # Return False if first or last character is not a letter
        return False

    # Initialize index to second character
    i = 1  
    # Loop through guess string until the end
    while i < len(guess):
        # Current character in guess
        currentPosition = guess[i]
        # Previous character in guess
        previousPosition = guess[i - 1]

        # If current char is alphabet, continue loop
        if currentPosition.isalpha():
            pass
        # If current char is not alphabet
        elif not(currentPosition.isalpha()):
            # If previous char also not alphabet, invalid format
            if not(previousPosition.isalpha()):
                return False  # Two non-alphas in a row is not allowed
        # Increment index to next character
        i += 1

    # Return True if guess passed all checks
    return True


# -------------------------------------------------------------------------
# USER INTERACTION FOR EACH RIDDLE
# -------------------------------------------------------------------------

# Define function to run the guessing challenge for one riddle
def runRiddleChallenge(question, answer):
    # Print decorative line
    print("\n" + "=" * 60)
    # Print game header message
    print("\t\t^_^ Riddle Challenge Time! ^_^")
    # Print decorative line
    print("=" * 60 + "\n")
    # Print the riddle question
    print("Riddle --->\t", question)

    # Set initial attempts count
    attemptsLeft = 3
    # Inform user about attempts count
    print(f"You have {attemptsLeft} attempts :)")
    # Loop while user has attempts left
    while attemptsLeft > 0:
        # Try to get user input, handle Ctrl+C gracefully
        try:
            guess = input("\nYour guess (or type '?' to see the answer): ")
        except KeyboardInterrupt:
            print("FORCE QUIT SUCCESS")
            return None

        # Check if user entered an empty string
        if guess == "":
            print(">_< Nope, enter doesn't count as an answer! >_<")
            print(f":/ Attempts left: {attemptsLeft} ")
            continue

        # Check if user wants to see the answer and give up
        if guess == "?" or guess == "0":
            print("\n********************")
            print("-_- Okay, giving up? -_-")
            print(f"The answer is: {answer}")
            print("********************\n")
            return False

        # Validate guess format
        if not(isValidGuess(guess)):
            print(f">_< Only alphabetic answers (and spaces) count! '{guess}' is not counted.")
            print(f" :( Attempts left: {attemptsLeft}")
            continue

        # Check if guess matches answer (case-insensitive)
        if guess.lower() == answer.lower():
            print("\n(＾▽＾) Correct! Well done!")
            return True
        else:
            # Decrement attempts on wrong guess
            attemptsLeft -= 1
            # If attempts remain, prompt to try again
            if attemptsLeft > 0:
                print(">_< Nope, try again! >_<")
                print(f":/ Attempts left: {attemptsLeft}")
            else:
                # Inform user when out of attempts
                print("\n(ಥ﹏ಥ) Out of attempts! (ಥ﹏ಥ)")
                print(f"The correct answer was: {answer}")
                return False


# -------------------------------------------------------------------------
# OPTIONAL: SAVE SCORE TO EXCEL
# -------------------------------------------------------------------------

# Define function to save user's score in Excel spreadsheet
def saveScoreToExcel(score, total):
    # Ask user if they want to save their score
    try:
        saveChoice = input("\nWould you like to save your score to an Excel file? (yes/no): ").lower()
        # If user declines, skip saving
        if saveChoice != "yes":
            print("Okay, not saving the score.")
            return

        # Get user's name for the score entry
        userName = input("Enter your name for the scorecard: ")
        # Use "Anonymous" if no name entered
        if userName == "":
            userName = "Anonymous"

        # Filename for Excel score sheet
        fileName = "score.xlsx"

        # Try loading existing workbook if it exists
        try:
            workbook = openpyxl.load_workbook(fileName)
            sheet = workbook.active
        # If not found, create a new workbook and add headers
        except FileNotFoundError:
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            sheet.title = "Scoreboard"
            sheet["A1"] = "Name"
            sheet["B1"] = "Correct Answers"
            sheet["C1"] = "Total Riddles"
            

        # Initialize row counter starting after header row
        row = 2
        # Find next empty row in column A
        while (sheet[f"A{row}"].value != None):
            row += 1

        # Write user's name in column A
        sheet[f"A{row}"] = userName
        # Write correct answers in column B
        sheet[f"B{row}"] = score
        # Write total riddles in column C
        sheet[f"C{row}"] = total

        # Save the workbook to disk
        workbook.save(fileName)
        # Inform user of successful save
        print("Your score has been saved to 'score.xlsx'.")
    # Catch and report any errors during save
    except Exception as e:
        print(f"Failed to save score: {e}")


# -------------------------------------------------------------------------
# MAIN GAME LOOP
# -------------------------------------------------------------------------

# Define main game function controlling full game flow
def game():
    # Fetch riddles from the web URL and save to file
    rawText = fetchRiddleText(riddleUrl)
    writeTextToFile(rawText, riddleFileName)

    # Extract only question and answer lines from file
    qaLines = extractQuestionsAndAnswers(riddleFileName)
    # Format extracted lines into question-answer pairs
    riddlePairs = pairQuestionsWithAnswers(qaLines)

    # Print welcome message and instructions
    print("\n\n")
    print("\t\t (¬‿¬) WELCOME TO OUR RIDDLE GAME (¬‿¬)")
    print("\t\t\tType ^C to force quit")
    print("\n\n")

    # Initialize user input variable
    userInput = "No"
    # Loop until user provides a valid number or types 'exit'
    while userInput != "exit":
        try:
            # Prompt user for number of riddles to attempt
            userInput = input("Enter number of riddles you want to challenge (or type 'exit' to quit): ")
            
            # Exit game if user types 'exit'
            if userInput.lower() == "exit":
                print("^-^ See you next time! ^-^")
                return None

            # Convert input to integer
            numRiddles = int(userInput)
            # Check for positive number
            if numRiddles <= 0:
                print(":/ Please enter a number greater than 0.\n")
            else:
                break

        # Handle Ctrl+C interruption gracefully
        except KeyboardInterrupt:
            print("FORCE QUIT SUCCESS")
            return None

        # Handle invalid integer input
        except ValueError:
            print(":/ Please enter a valid number.\n")

    # Initialize count of correct answers
    correctCount = 0

    # Loop to run each riddle challenge
    for i in range(numRiddles):
        # Randomly select a riddle pair (Q and A)
        randomIndex = random.randint(0, len(riddlePairs) - 1)
        # Select the riddle pair using the random index
        randomRiddle = riddlePairs[randomIndex]
        # Extract question text (removing "Q:" prefix and newline chars)
        questionText = randomRiddle[0][3:-2]
        # Extract answer text (removing "A:" prefix and newline chars)
        answerText = randomRiddle[1][3:-2]

        # Strip trailing non-alphabetic characters from answer
        while len(answerText) > 0 and not(answerText[-1].isalpha()):
            answerText = answerText[:-1]

        # Run the interactive challenge, add to score if correct
        if runRiddleChallenge(questionText, answerText):
            correctCount += 1

        # If not the last riddle, prompt user to continue
        if i < numRiddles - 1:
            print("\n----------------------------------------\n")
            try:
                next = input("Enter anything to go to the next riddle...")
            except KeyboardInterrupt:
                print("FORCE QUIT SUCCESS")
                return None
            print("\n----------------------------------------\n")

    # Print final score message
    print("\n^-^ Game Over! ^-^")
    print(f"Your Score: {correctCount}/{numRiddles}")
    # Ask user if they want to save score to Excel
    saveScoreToExcel(correctCount, numRiddles)


# -------------------------------------------------------------------------
# RUN PROGRAM
# -------------------------------------------------------------------------

# Call the main game function to start the program
game()