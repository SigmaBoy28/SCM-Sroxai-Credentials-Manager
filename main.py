from core import Welcome, login, save_credentials, load_credentials, SCM, Fore, time, os

is_logged_in = login()

while not is_logged_in:
    i = input("TRY AGAIN (y/n): ")
    if i.lower() != "y":
        print("Exiting... ")
        exit()
    else:
        is_logged_in = login()

time.sleep(1)
Welcome()

while True:
    print(SCM, "Please choose to", Fore.CYAN + "SAVE", "or", Fore.CYAN +  "RETRIEVE", "Sir")
    i = input("YOU: ")
    i = i.lower().strip().split()

    if not i:
        continue

    if "save" in i or "s" in i:
        time.sleep(1)
        save_credentials()
    elif "retrieve" in i or "r" in i:
        time.sleep(1)
        load_credentials()
    elif "clear" in i:
        os.system('cls')
    elif "exit" in i:
        print(SCM, "Exiting....")
        time.sleep(1)
        exit()
    else:
        continue