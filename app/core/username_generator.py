import random

ADJECTIVES = [
    "Sneaky", "Mighty", "Bouncing", "Dancing", "Flying", "Giggling", "Sleepy",
    "Grumpy", "Cheerful", "Mysterious", "Clever", "Brave", "Curious", "Dizzy",
    "Eager", "Fancy", "Gentle", "Happy", "Jolly", "Lazy", "Lucky", "Quirky",
    "Silly", "Witty", "Zany", "Bubbly", "Cosmic", "Electric", "Funky", "Groovy",
    "Hyper", "Jumpy", "Mellow", "Peppy", "Smooth", "Spicy", "Swift", "Wild",
    "Zippy", "Chill", "Epic", "Fresh", "Nifty", "Rad", "Zen", "Blissful",
    "Cozy", "Dreamy", "Feisty", "Giddy"
]

NOUNS = [
    "Potato", "Waffle", "Penguin", "Unicorn", "Dragon", "Llama", "Narwhal",
    "Octopus", "Panda", "Koala", "Platypus", "Raccoon", "Sloth", "Turtle",
    "Walrus", "Yeti", "Zebra", "Burrito", "Cupcake", "Donut", "Muffin",
    "Noodle", "Pizza", "Taco", "Cookie", "Avocado", "Banana", "Mango",
    "Sparkle", "Thunder", "Comet", "Galaxy", "Meteor", "Nebula", "Pixel",
    "Widget", "Gadget", "Ninja", "Pirate", "Robot", "Wizard", "Champion",
    "Legend", "Phoenix", "Titan", "Viking", "Warrior", "Jester", "Knight"
]

def generate_anonymous_username() -> str:
    """Generate a random funny anonymous username like 'SneakyPotato42'"""
    adjective = random.choice(ADJECTIVES)
    noun = random.choice(NOUNS)
    number = random.randint(1, 999)
    return f"{adjective}{noun}{number}"
