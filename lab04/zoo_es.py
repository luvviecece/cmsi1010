def show_help():
    print("Escribe 'ayuda' para ver los comandos.")
    print("Escribe 'ver' para ver todos los animales.")
    print("Escribe 'acariciar' seguido del nombre de un animal.")
    print("Escribe 'alimentar' seguido del nombre de un animal.")
    print("Escribe 'salir', 'adios', 'adiós' o 'exit' para salir.")


def show_all_animals():
    print("Los animales del zoológico de Amelia son:")
    print("- Clover, el conejo 🐇")
    print("- Coco, la cabrita 🐐")
    print("- Arno, el caimán 🐊")
    print("- Barry, el oso 🐻")
    print("- Ollie, el nutria 🐾")


def pet_animal(animal):
    if animal == "clover":
        print("¡Clover está muy feliz! ❤️")
    elif animal == "coco":
        print("¡Coco te da las gracias! 🥰")
    elif animal == "arno":
        print("No puedes acariciar a Arno. ¡Salúdalo desde lejos! 🐊")
    elif animal == "barry":
        print("¡Barry el Oso es tan cálido y peludo! 🐻")
    elif animal == "ollie":
        print("¡Ollie la Nutria te salpica felizmente! 🐾")
    else:
        print("No conozco a ese animal. Escribe 'ver' para ver los nombres.")


def feed_animal(animal):
    if animal == "clover":
        print("¡Clover come heno con alegría! 🐇")
    elif animal == "coco":
        print("¡Coco mordisquea el heno que le ofreces! 🐐")
    elif animal == "arno":
        print("¡El cuidador alimenta a Arno mientras miras desde lejos! 🐊")
    elif animal == "nibbles":
        print("¡Barry se come un panal de miel! 🐻")
    elif animal == "luna":
        print("¡Ollie la Nutria disfruta de un poco de pescado! 🐾")
    else:
        print("No conozco a ese animal. Escribe 'ver' para ver los nombres.")


def main():
    print("¡Bienvenidos al zoológico! 🐇 🐐 🐊 🐻 🐾")
    print("Escribe 'ayuda' para ver qué puedes hacer.")
    print()

    while True:
        response = input("¿Qué te gustaría hacer? ").strip().lower()
        if response == "ayuda":
            show_help()
        elif response == "ver":
            show_all_animals()
        elif response.startswith("acariciar "):
            animal = response[len("acariciar "):].strip()
            pet_animal(animal)
        elif response.startswith("alimentar "):
            animal = response[len("alimentar "):].strip()
            feed_animal(animal)
        elif response in {"acariciar", "alimentar"}:
            print("Incluye el nombre del animal, por ejemplo: acariciar barry.")
        elif response in {"adios", "adiós", "salir", "exit"}:
            print("¡Gracias por visitar el zoológico de Amelia! ¡Adiós! 💗")
            break
        else:
            print("No entiendo ese comando. Escribe 'ayuda'.")


if __name__ == "__main__":
    main()