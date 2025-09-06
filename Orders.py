import os
import shutil

try:
    from rich import print
    import pyfiglet
except ModuleNotFoundError:
    print("\n[red]Required modules not found. Installing now...[/red]\n")
    os.system("pip install rich pyfiglet") 
    print("\n[green]Installation complete. Please restart the script.[/green]")
    exit()

os.system('cls' if os.name=='nt' else 'clear')

# Display header
head = pyfiglet.figlet_format("List Orders", font="big")
width = shutil.get_terminal_size().columns  
centered_head = "\n".join(line.center(width) for line in head.split("\n"))
print("\n[cyan1]" + centered_head)

# Menu
print("\n[bold green3]# Choose One Order: \n")
print("[sky_blue3]1) Show All List\n2) Make Folder/s\n3) Delete Folder/s\n4) Make File/s\n"
      "5) Delete File/s\n6) Change Name (File/s OR Folder/s)\n7) Exit\n")

# Get user input
try:
    User_input = int(input("Enter The Number: "))
except ValueError:
    print("\n[red3]" + pyfiglet.figlet_format("ERROR", font="slant"))
    print("[red]Invalid input! Please enter a valid number.[/red]")
    exit()

# Main logic
if 1 <= User_input <= 7:
    match User_input:
        case 1:
           os.system("ls -lah" if os.name == "posix" else "dir /a")
        case 2:
            Name = input("Folder Name: ")
            LN = int(input("How Many Folders: "))
            for x in range(1, LN + 1):
                if LN == 1:
                 os.system(f"mkdir {Name}")
                else: os.system(f"mkdir {Name}{x}")
        case 3:
            Name = input("Folder Name: ")
            LN = int(input("How Many Folders: "))
            cin= input("The Folder/s Have Content/s?\n Yes OR No: ").lower()
            for x in range(LN, 0, -1):
             if cin == 'yes' or cin == 'y':
                if LN == 1:
                 os.system(f"rm -r {Name}" if os.name == "posix" else f"rmdir /s /q {Name}")
                else: os.system(f"rm -r {Name}{x}" if os.name == "posix" else f"rmdir /s /q {Name}{x}")
             elif cin == 'no' or cin == 'n':
                if LN == 1:
                 os.system(f"rmdir {Name}")
                else: os.system(f"rmdir {Name}{x}")
             else:
                print("\n[red3]" + pyfiglet.figlet_format("ERROR", font="slant"))
                print("[red]Invalid input! Please enter[bold] yes[/] or[bold] no[/] , [bold]y[/] or [bold]n[/].[/red]")
                exit()

        case 4:
            Name = input("File Name: ")
            ex = input("File Extension: ")
            LN = int(input("How Many Files: "))
            for x in range(1, LN + 1):
              if LN == 1:
                os.system(f"touch {Name}.{ex}" if os.name=='posix' else f"type nul > {Name}.{ex}")
              else: os.system(f"touch {Name}{x}.{ex}" if os.name=='posix' else f"type nul > {Name}{x}.{ex}")
        case 5:
            Name = input("File Name: ")
            ex = input("File Extension: ")
            LN = int(input("How Many Files: "))
            for x in range(LN, 0, -1):
              if LN == 1:
                os.system(f"rm {Name}.{ex}" if os.name == "posix" else f"del {Name}.{ex}")
              else: os.system(f"rm {Name}{x}.{ex}" if os.name == "posix" else f"del {Name}{x}.{ex}")
        case 6:
            print("[orange3]Choose File OR Folder:[/orange3] \n[medium_purple2]1) Folder\n2) File\n")
            try:
                CH_Input = int(input("Enter The Number: "))
            except ValueError:
                print("\n[red3]" + pyfiglet.figlet_format("ERROR", font="slant"))
                print("[red]Invalid input! Please enter a valid number.[/red]")
                exit()
            
            if CH_Input == 1:
                Name = input("Current Folder Name: ")
                N_Name = input("New Folder Name: ")
                LN = int(input("How Many Folders: "))
                for x in range(1, LN + 1):
                 if LN == 1:
                    os.system(f"mv {Name} {N_Name}" if os.name == "posix" else f"ren {Name} {N_Name}")
                 else: os.system(f"mv {Name}{x} {N_Name}{x}" if os.name == "posix" else f"ren {Name}{x} {N_Name}{x}")
            elif CH_Input == 2:
                Name = input("Current File Name: ")
                ex = input("File Extension: ")
                N_Name = input("New File Name: ")
                LN = int(input("How Many Files: "))
                for x in range(1, LN + 1):
                 if LN == 1:
                    os.system(f"mv {Name}.{ex} {N_Name}{x}.{ex}" if os.name == "posix" else f"ren {Name}.{ex} {N_Name}.{ex}")
                 else: os.system(f"mv {Name}{x}.{ex} {N_Name}{x}.{ex}" if os.name == "posix" else f"ren {Name}{x}.{ex} {N_Name}{x}.{ex}")
            else:
                print("\n[red3]" + pyfiglet.figlet_format("ERROR", font="slant"))
                print("[red]Invalid choice! Please enter 1 or 2.[/red]")
                exit()
        case 7:
            print("[orange_red1]" + pyfiglet.figlet_format("GoodBye!", font="bubble"))
            exit()
else:
    print("\n[red3]" + pyfiglet.figlet_format("ERROR", font="slant"))
    print("[red]Invalid choice! Please enter a number between 1 and 7.[/red]")
