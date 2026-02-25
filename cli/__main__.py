from pymenu_cli.pymenu import load_menu

def main():
    # Define the 'menu' and the 'action' files 
    menu_file_path = 'cli\\menu.json'
    actions_file_path = 'cli\\actions.py'

    # Init the menu with this files
    main_menu = load_menu(menu_file_path, actions_file_path)

    # Display the menu
    main_menu.display()

if __name__ == "__main__":
    main()