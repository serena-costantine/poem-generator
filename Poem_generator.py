import random


data = {
    "love": {
        "adjectives": ["gentle", "warm", "tender", "passionate", "sweet", "pure", "golden", "endless", "bright", "soft"],
        "verbs": ["embraces", "whispers", "touches", "holds", "caresses", "enchants", "follows", "shines", "glows", "beats"],
        "adverbs": ["softly", "warmly", "tenderly", "sweetly", "gently", "brightly", "endlessly", "passionately", "gracefully", "quietly"],
        "endings": ["in the heart", "through the night", "under the stars", "with delight", "in your eyes", "for eternity", "all around", "without end", "through the dawn", "beneath the sky"]
    },
    "nature": {
        "adjectives": ["serene", "breezy", "lush", "gentle", "calm", "sparkling", "majestic", "vivid", "peaceful", "flowing"],
        "verbs": ["flows", "shines", "whispers", "glides", "rises", "twinkles", "rustles", "breezes", "shimmers", "dances"],
        "adverbs": ["gently", "softly", "brightly", "peacefully", "calmly", "gracefully", "vividly", "slowly", "smoothly", "quietly"],
        "endings": ["through the valley", "over the hills", "under the sky", "along the river", "across the meadow", "through the forest", "beneath the trees", "toward the horizon", "into the clouds", "among the flowers"]
    },
    "life": {
        "adjectives": ["fragile", "bright", "ephemeral", "endless", "fading", "golden", "precious", "swift", "gentle", "mysterious"],
        "verbs": ["flows", "shines", "changes", "moves", "fades", "dances", "shifts", "grows", "whispers", "glows"],
        "adverbs": ["quietly", "swiftly", "brightly", "gracefully", "gently", "endlessly", "softly", "boldly", "calmly", "freely"],
        "endings": ["through the years", "with the wind", "across the time", "beneath the sun", "into the night", "along the path", "through the storm", "under the stars", "toward the dawn", "within the soul"]
    }
}


rhymes = {
    "ay": ["day", "say", "play", "stay", "way", "bay", "tray", "ray", "fay", "may"],
    "ight": ["night", "light", "bright", "flight", "sight", "height", "might", "kite", "delight", "tight"],
    "oon": ["moon", "spoon", "tune", "balloon", "harpoon", "raccoon", "maroon", "cartoon", "cocoon", "typhoon"],
    "eam": ["dream", "stream", "beam", "cream", "gleam", "scheme", "supreme", "team", "esteem", "seam"]
}


used_words = set()
used_rhymes = set()

def pick_unique(word_list, used_set):
    choices = [w for w in word_list if w not in used_set]
    if not choices:
        used_set.clear()
        choices = word_list.copy()
    word = random.choice(choices)
    used_set.add(word)
    return word

def pick_rhyme(rhyme_group):
    return pick_unique(rhyme_group, used_rhymes)


def generate_line(theme, mood, style):
    category = data[theme].copy()

    if mood == "sad":
        category["adjectives"] += ["fragile", "fading", "lost", "lonely"]
        category["verbs"] += ["suffers", "weeps", "fades", "cries"]
    elif mood == "romantic":
        category["adjectives"] += ["tender", "passionate", "sweet", "warm"]
        category["verbs"] += ["embraces", "enchants", "caresses", "loves"]
    elif mood == "peaceful":
        category["adjectives"] += ["calm", "serene", "gentle", "soft"]
        category["verbs"] += ["flows", "glides", "whispers", "rests"]

    adjective = pick_unique(category["adjectives"], used_words)
    verb = pick_unique(category["verbs"], used_words)
    adverb = pick_unique(category["adverbs"], used_words)
    ending = pick_unique(category["endings"], used_words)


    if style == "rhyming":
        rhyme_group = random.choice(list(rhymes.values()))
        rhyme_word = pick_rhyme(rhyme_group)
        ending_words = ending.split()
        ending_words[-1] = rhyme_word
        ending = " ".join(ending_words)

    elif style == "haiku":

        line_templates = [
            f"{adjective} {theme} {verb} {adverb} {ending}",
            f"{verb} {adjective} {theme} {adverb} {ending}",
            f"{adjective} {theme} {verb} {ending}"
        ]
        return random.choice(line_templates)


    line_templates = [
        f"The {adjective} {theme} {verb} {adverb} {ending}.",
        f"{ending.capitalize()}, the {adjective} {theme} {verb} {adverb}.",
        f"Softly the {adjective} {theme} {verb} {ending}.",
        f"In {ending}, the {adjective} {theme} {verb} {adverb}.",
        f"{adjective.capitalize()} {theme} {verb} {adverb}, {ending}.",
        f"{adjective.capitalize()} {theme} moves {adverb} {ending}.",
        f"The {adjective} {theme} {verb} {ending}, {adverb}.",
        f"{ending.capitalize()} whispers the {adjective} {theme}, it {verb} {adverb}."
    ]

    return random.choice(line_templates)


def generate_poem(theme, mood, style):
    poem = []
    if style == "haiku":
        for _ in range(3):
            poem.append(generate_line(theme, mood, style))
    else:
        for _ in range(8):
            poem.append(generate_line(theme, mood, style))
    return "\n".join(poem)