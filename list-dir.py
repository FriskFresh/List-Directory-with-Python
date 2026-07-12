#If a folder has a capitalized letter it has to be written the same
#Pressing Enter without an input crashes the program
import click
import pathlib
import subprocess
from os import system
from pathlib import Path

VERSION = "0.3"

@click.command()
@click.version_option(VERSION, message="%(version)s")
@click.argument("path", type=click.Path(exists=True))
    
#main function
def listing(path):
    """
    To navigate through the folders/files you can type their name or use their corrisponding number\n
    Commands:\n
    (Q) or (Quit) to Quit\n
    Usage: list-dir.py [OPTIONS] PATH
    Try 'list-dir.py --help' for help.
    (B) or (Back) to go back to the previous folder\n
    (H) or (Hidden) to show or hide hidden folders/file\n
    (OH) to show only hidden files\n
    (clear) clear the terminal from previous prompt\n
    (help) for this page

    """
    #keeps the loop on going until the user quits
    running = True
    #variable used to check if its the first input or not
    count_loop = 0
    #variable to show or not hidden files, starts by hiding
    hidden = True
    #variable to show only hidden files
    o_hidden = False
    #variable that prints an help page
    help = False
    #variable used to check how many / are present in the path, needed for cutting
    slash_count = 0
    #sorts the list in ascending order
    ascending = False
    #sorts the list in descending order
    descending = False
    #resets color to white after changing color of the dir
    color_reset = "\033[0m"
    #loop running until user stops it
    while running == True:
        #count variable used to number all the directories
        count = 0
        #list of all filepaths used for number inputs
        filepaths = []

        all_path = []

        #checks if its the first input
        if count_loop == 0:
            dir = pathlib.Path(path)
        #adds the new path to dir and the old path
        else:
            path = choice
            dir = pathlib.Path(path)

        #removes last folder selected and goes back
        if path.count("/") > 1:
            path_back = path[:path.rfind("/")]
        #goes to / in case path doesn't have 2/ (/home for example)
        elif len(path) > 1:
            path_back = "/"

        #prints the path selected and a line under it for graphical purpose
        print(f"{path}:")
        for i in range(len(path) + 1):
            print("-", end="")

        print("")
        
        #list that either stays the same or gets sorted, read in the loop for each directory
        for patther in dir.iterdir():
            all_path.append(str(patther))

        #sorts list in ascending or descending order
        if ascending == True:
            all_path = sorted(all_path, key=lambda x: x[1])
        elif descending == True:
            all_path = sorted(all_path, key=lambda x: x[1], reverse = True)

        #prints all filepaths and their number, removing full name of the path
        #adding it to the user's input if needed. Made to shorten user inputted paths
        for filepath in all_path:
            if Path(filepath).is_dir():
                colore = "\033[0;35m"
                type_path = "🗀"
            elif filepath[-4] == ".mp3" or filepath[-5] == ".flac":
                colore = "\033[96m"
                type_path = "♫"
            else:
                colore = "\033[0;33m"
                type_path = "🗎"               
            #transforms filepath into a string to check and delete anything before the last /
            filepath = str(filepath)
            if filepath.count("/") > 1:
                #before deleting save the full path on another variable
                slash_count += 1
                filepath_backup = filepath
                filepath = filepath[filepath.rfind("/"):]
                #saving the deleted path on filepath_backup
                filepath_backup = filepath_backup.replace(filepath, "")

            #prints num. /.... if the folder isn't hidden
            #skip variable is for skipping path/file if it doesn't match the requirements
            skip = False
            if hidden == True and filepath[1] == ".":
                o_hidden = False
                skip = True
            
            #prints on screen only hidden files
            elif o_hidden == True:
                hidden = False
                if filepath[1] == ".":
                    filepaths.append(filepath)
                    count += 1
                else:
                    skip = True

            #if user requested the help page it skips all the directories and prints only help screen
            elif help == True:
                skip = True
            else:
                filepaths.append(filepath)
                count += 1

            if skip == False:
                filepath = Path(filepath)
                print(f"{colore}{count}.{type_path} {filepath}{color_reset}")

        #print message for empty folders
        if count == 0 and help == False:
            print("Nothing in here :(")

        #prints help
        if help == True:
            print("To navigate through the folders/files you can type their name or use their corrisponding number\n","Commands:\n","(Q) or (Quit) to Quit\n","(B) or (Back) to go back to the previous folder\n","(H) or (Hidden) to show or hide hidden folders/files\n","(OH) to show only hidden files\n","(clear) clear the terminal from previous prompt\n","(help) for this page")
            help = False

        choice = input("\nType Path/Number or help: ")
        
        #User input              
        #QUIT
        if choice.lower() == "q" or choice.lower() == "quit":
            running = False
        #BACK
        elif choice.lower() == "b" or choice.lower() == "back":
            if slash_count == 0:
                choice == path
            else:
                choice = path_back
        
        #SHOW HIDDEN FILES
        elif choice.lower() == "h" or choice.lower() == "hidden":
            if hidden == False:
                hidden = True
                o_hidden = False
            else:
                hidden = False
            choice = path
        
        #ONLY SHOWS HIDDEN FILES
        elif choice.lower() == "oh":
            if o_hidden == False:
                o_hidden = True
                hidden = False
            else:
                o_hidden = False
            choice = path

        #SHOWS HELP SCREEN
        elif choice.lower() == "help":
            choice = path
            help = True

        #CLEAR SCREENS
        elif choice.lower() == "clear":
            choice = path
            system("clear||cls")
        
        #SHOWS PATH IN ASCENDING ORDER
        elif choice.lower() == "as":
            choice = path
            if ascending == False:
                ascending = True
                descending = False
            else:
                asceding = False

        #SHOWS PATH IN DESCENDING ORDER
        elif choice.lower() == "de":
            choice = path
            if descending == False:
                descending = True
                ascending = False
            else:
                descending = False

        #Checks new path if it exists
        else:
            #if user's input is a number checks if its a possible path
            if choice.isdigit() == True:
                choice = int(choice)
                if choice > len(filepaths):
                    print("Invalid path number: number too high") 
                    choice = path
                else:
                    choice = filepaths[choice - 1]    
            
            check_path = pathlib.Path(choice)
            #to type shorter paths, this adds the missing part and checks if it exists
            if check_path.exists() == False:
                if slash_count > 0:
                    choice = filepath_backup + "" + choice
                    check_path = pathlib.Path(choice)
                #if it doesn't exists it gives an error message and goes back to the previous path
                if check_path.exists() == False:

                    print(f"\nInvalid Path, {choice} doesn't exists")
                    choice = path

            if check_path.exists() == True:
                count_loop += 1
                if Path(check_path).is_file():
                    subprocess.call(["xdg-open", str(check_path)])
                    choice = path

if __name__== "__main__":
    listing()