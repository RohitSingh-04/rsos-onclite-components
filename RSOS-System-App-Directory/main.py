from directory import remove, add
from directory.json_handler import find_by
from directory.schema import App, APP_CATEGORIES, AppSchema
from typing import get_args
from datetime import date
from time import sleep
import os
from pydantic import ValidationError

APP_CATEGORIES = get_args(APP_CATEGORIES)

def add_app():
    print("+-------------------------------------+")
    print("| Enter Details:                       ")
    name = input("| Name: ").strip()
    package = input("| Package: ").strip()
    version = input("| Version: ").strip()

    while True:
        try:
            version_code = int(input("| Version Code: "))
            if version_code < 1:
                raise ValueError()
            break
        except ValueError:
            print("| Invalid Version Code! Please enter an integer.")
    
    print("\033[F\033[K", end="", flush=True)

    while True:
        print("| Select an app category")
        for i, category in enumerate(APP_CATEGORIES):
            print(f"|   {i+1} - {category}")
        category = input("| Enter your choice("+ "/".join([f"{i}" for i in range(1, len(APP_CATEGORIES)+1)]) + "):")

        if category.isdigit() and int(category) in range(1, len(APP_CATEGORIES)+1):
            category = APP_CATEGORIES[int(category)-1]
            break
        else:
            print("| Invalid Category! Recollection in 3s")
            print("+-------------------------------------+")
            sleep(3)
            print("\033[F\033[K"*(i+5), end="", flush=True)

    is_system = input("is this system app? (Y/N):").strip().upper() == "Y"
    release_date = date.today()
    url = input("Enter the URL for the app: ").strip()
    icon_url = input("Enter the Icon URL: ").strip()

    try:
        app = AppSchema(app_name=name.strip(), package_name=package.strip(), latest_version=version.strip(),
                        latest_version_code=version_code, category=category, is_system=is_system,
                        release_date=release_date, url=url.strip(), icon_url=icon_url.strip())
    except ValidationError as error:
        print("| Invalid app details:")
        for issue in error.errors():
            print(f"| - {issue['loc'][0]}: {issue['msg']}")
        print("| Restarting in 3s")
        sleep(3)
        return

    add.add_app(app)
    print("| App is added or updated in directory - restarting 3s")
    sleep(3)
   
def remove_dialog() -> str:
    print("+-------------------------------------+")
    print("| Remove By: (1) Name (2) Package     |")
    print("+-------------------------------------+")
    print("| Select an option (1/2):             |")
    print("+-------------------------------------+")
    remove_choice = input("\033[2A\033[27C")
    print("\033[1B\033[2A")
    if remove_choice not in ("1", "2"):
        print("+-------------------------------------+")
        print("|          Invalid Choice!            |")
        print("+-------------------------------------+")
        print("|    Restarting in 3 sec .            |")
        print("+-------------------------------------+")
        print("\033[3A")
        sleep(1)
        print("|    Restarting in 2 sec ..           |")
        print("+-------------------------------------+")
        sleep(1)
        print("\033[3A")
        print("|    Restarting in 1 sec ...          |")
        print("+-------------------------------------+")
        sleep(1)
        return remove_dialog()
    return remove_choice

def remove_one_app():
    remove_choice = remove_dialog()

    if remove_choice == "1":
        app_name = input("| Enter Name of App: ").strip()
        app = find_by(app_name, by = App.NAME)
        if app:
            print("+-------------------------------------+")
            print(f"| Removing {app.app_name}...")
            print("+-------------------------------------+")
            if remove.remove_one(app):
                print("| Successfully Removed!               |")
                print("+-------------------------------------+")
                print("| Restarting in 3s")
                sleep(3)
            else:
                print("| App not found!               |")
                print("+-------------------------------------+")
                print("| Restarting in 3s")
                sleep(3)
        else:
            print("| 404! App not found                  |")
            print("| Restarting in 3s")
            sleep(3)
    else:
        package_name = input("| Enter Package Name:").strip()
        app = find_by(package_name, App.PACKAGE)
        if app:
            print("+-------------------------------------+")
            print(f"| Removing {app.app_name}...")
            print("+-------------------------------------+")
            if remove.remove_one(app):
                print("| Successfully Removed!               |")
                print("+-------------------------------------+")
                print("| Restarting in 3s")
                sleep(3)
            else:
                print("| App not found!                      |")
                print("+-------------------------------------+")
                print("| Restarting in 3s                    |")
                sleep(3)
        else:
            print("| 404! App not found                  |")
            print("| Restarting in 3s")
            sleep(3)

def remove_all_app():
    remove_choice = remove_dialog()

    if remove_choice == "1":
        app_name = input("| Enter Name of App: ").strip()
        app = find_by(app_name, by = App.NAME)
        if app:
            print("+-------------------------------------+")
            print(f"| Removing {app_name}...")
            print("+-------------------------------------+")
            if remove.remove_all(app):
                print("| Successfully Removed!               |")
                print("+-------------------------------------+")
                print("| Restarting in 3s")
                sleep(3)
            else:
                print("| App not found!                      |")
                print("+-------------------------------------+")
                print("| Restarting in 3s                    |")
                sleep(3)
        else:
            print("| 404! App not found                  |")
            print("| Restarting in 3s")
            sleep(3)
    else:
        package_name = input("| Enter Package Name:").strip()
        app = find_by(package_name, App.PACKAGE)
        if app:
            print("+-------------------------------------+")
            print(f"| Removing {app.app_name}...")
            print("+-------------------------------------+")
            if remove.remove_all(app):
                print("| Successfully Removed!               |")
                print("+-------------------------------------+")
                print("| Restarting in 3s")
                sleep(3)
            else:
                print("| App not found!                      |")
                print("+-------------------------------------+")
                print("| Restarting in 3s                    |")
                sleep(3)
        else:
            print("| 404! App not found                  |")
            print("| Restarting in 3s")
            sleep(3)

if __name__ == "__main__":
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("+-------------------------------------+")
        print("|         Directory Updater           |")
        print("|-------------------------------------|")
        print("|    Options -                        |")
        print("|      1. Add an App                  |")
        print("|      2. Remove one App              |")
        print("|      3. Remove all App              |")
        print("|      4. Exit                        |")
        print("+-------------------------------------+")
        print("|  Select an option (1/2/3/4):        |")
        print("+-------------------------------------+")
        choice = input("\033[2A\033[33C")
        print("\033[1B\033[3A")

        if choice == "1":
            add_app()
        elif choice =="2":
            remove_one_app()
        elif choice == "3":
            remove_all_app()
        elif choice == "4":
            print("|                bye!!                |")
            print("|        Thanks for contribution. :)  |")
            print("+-------------------------------------+")
            exit()
        else:
            print("|          Invalid Choice!            |")
            print("+-------------------------------------+")
            print("|    Restarting in 3 sec .            |")
            print("+-------------------------------------+")
            print("\033[3A")
            sleep(1)
            print("|    Restarting in 2 sec ..           |")
            print("+-------------------------------------+")
            sleep(1)
            print("\033[3A")
            print("|    Restarting in 1 sec ...          |")
            print("+-------------------------------------+")
            sleep(1)

