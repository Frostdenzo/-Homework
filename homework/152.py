from colorama import Fore, Back, Style, init

init(autoreset=True)


def show_quote():
    print(Back.BLACK + Fore.LIGHTBLACK_EX +
          '"Don\'t compare yourself with anyone in this world..."')

    print(
        Back.BLACK +
        '    ' +
        Fore.RED + 'if ' +
        Fore.WHITE + 'you ' +
        Fore.GREEN + 'do so, ' +
        Fore.WHITE + 'you are insulting yourself."'
    )

    print(Back.BLACK + '            ' + Fore.WHITE + 'Bill Gates')


show_quote()


