def show_help():
    print("Type 'help' to get a list of all the things you can do")
    print("Type 'see' to get a list of all the animals")
    print("Type 'pet' followed by the animal's name to pet a particular animal")
    print("Type 'bye' to leave the zoo and exit the program")


def show_all_animals():
    print("The animals in the zoo are:")
    print("• Clover the Bunny 🐇")
    print("• Coco the Baby Goat 🐐")
    print("• Arno the Alligator 🐊")
    print("• Barry the Bear 🐻")
    print("• Ollie the Otter 🐾")


def pet_animal(animal):
    if animal == "clover":
        print("Clover is so happy! ❤️")
    elif animal == "coco":
        print("Coco the Baby Goat thanks you! 🥰")
    elif animal == "arno":
        print("Actually, we cannot allow you to pet Arno. ⛔️")
    elif animal == "barry":
        print("Barry the Bear is so warm and fuzzy! 🐻")
    elif animal == "ollie":
        print("Ollie the Otter splashes you happily! 🐾")
    else:
        print("Sorry, I don't know that animal")

def feed_animal(animal):
    if animal == "clover":
        print("Clover happily munches on some hay! 🐇")
    elif animal == "coco":
        print("Coco nibbles the hay you offer! 🐐")
    elif animal == "arno":
        print("A zookeeper feeds Arno while you watch safely! 🐊")
    elif animal == "barry":
        print("Barry munches on a honeycomb! 🐻")
    elif animal == "ollie":
        print("Ollie the Otter enjoys some fish! 🐾")
    else:
        print("Sorry, I don't know that animal. Type 'see' for their names.")


print("Welcome to the Petting Zoo!")
print("Type 'help' to get a list of all the things you can do")
print()
keep_going = True
while keep_going:
    response = input("What would you like to do? ").strip().lower()
    if response == "help":
        show_help()
    elif response == "see":
        show_all_animals()
    elif response.startswith("pet "):
        animal = response[4:]
        pet_animal(animal)
       elif response.startswith("feed "):
            animal = response[len("feed "):].strip()
            feed_animal(animal)
        elif response in {"pet", "feed"}:
            print("Please include the animal's name, such as 'pet barry' or 'feed ollie'.")
    elif response == "bye":
        print("Goodbye!")
        keep_going = False
    else:
        print("Sorry, I don't understand that command.")

if __name__ == "__main__":
    main()