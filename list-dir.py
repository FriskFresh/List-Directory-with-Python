#THIS SCRIPT CAN'T OPEN FILES YET
#If a folder has a capitalized letter it has to be written the same
import click
import pathlib

VERSION = "0.2.0"

@click.command()
@click.version_option(VERSION, message="%(version)s")
@click.argument("path", type=click.Path(exists=True))

#main function
def listing(path):
    #keeps the loop on going until the user quits
    running = True
    #used to check if its the first input or not
    count_loop = 0
    #loop running until user stops it
    while running == True:
        #count variable used to number all the directories
        count = 1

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
            print(path_back)
        #goes to / in case path doesn't have 2/ (/home for example)
        elif len(path) > 1:
            path_back = "/"

        #prints the path selected and a line under it for graphical purpose
        print(f"{path}:")
        for i in range(len(path) + 1):
            print("-", end="")

        print("")

        #prints all filepaths and their number, removing full name of the path
        #adding it to the user's input if needed. Made to shorten user inputted paths
        for filepath in dir.iterdir():
            #transforms filepath into a string to check and delete anything before the last /
            filepath = str(filepath)
            if filepath.count("/") > 1:
                #before deleting save the full path on another variable
                filepath_backup = filepath
                filepath = filepath[filepath.rfind("/"):]
                #saving the deleted path on filepath_backup
                filepath_backup = filepath_backup.replace(filepath, "")
            #prints num. /....
            print(f"{count}. {filepath}")
            count += 1

        choice = input("\nType Path or Press (Q)uit (B)ack: ")
        
        #User input
        #QUIT
        if choice.lower() == "q":
            running = False
        #BACK
        elif choice.lower() == "b":
            choice = path_back
        #Checks new path if it exists
        else:
            count_loop += 1
            
            check_path = pathlib.Path(choice)
            #to type shorter paths, this adds the missing part and checks if it exists
            if check_path.exists() == False:

                choice = filepath_backup + "" + choice
                check_path = pathlib.Path(choice)
                #if it doesn't exists it gives an error message and goes back to the 
                if check_path.exists() == False:

                    print(f"\nInvalid Path, {choice} doesn't exists")
                    choice = path

if __name__== "__main__":
    listing()