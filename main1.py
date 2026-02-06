# introduction
print("Hello! I am your AI chat bot! what is your name ? : ")
name = input()

# activities
print (f"Hello! {name} I am here to know you that what do you like the most!? (dancing/singing)")
activities= input().lower()

# responding
if activities == "dancing":
    print("Dancing is a magnificent art if joy and peace!")
elif activities == "singing":
    print("It is so good to sing and don't foret to keep your vocal chords clear!")
else:
    print("Sorry! I don't understand what you mean?, but, I can surely say this is also an awesome activity")

# ENDING
print(f"goodbye! {name} have a goood day! and yeah keep on doing that activity!")