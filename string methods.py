# USERNAME INPUT PROJECT
username = input()
if len(username) > 12:
    print("username is too long")
elif not username.find(" ") == -1:
    print("username should not contain spaces")
elif not username.isalpha() :
    print("username should only contain letters")
else:
    print(f"welcome {username} ")
