user_name = input("enter your name to store iin file or enter to proceed: ")
if user_name:
    with open('user-info.txt', 'a') as file:
        file.write(user_name + "\n")

show_info = input("Do you want to see all user names? y/n: ")
if show_info == 'y':
    try:
        with open('user-info.txt', 'r') as file:
            content = file.readlines()
    except Exception as e:
        print(e, type(e))
    else:
        for line in content:
            print(f'{line.rstrip()}')