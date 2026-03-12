from Poem_generator import generate_poem

def main():
    print("\n==============================")
    print("      OFFLINE AI POETRY GENERATOR")
    print("==============================\n")

    while True:
      
        while True:
            theme = input("Choose theme (love, nature, life): ").strip().lower()
            if theme in ["love", "nature", "life"]:
                break
            print("Invalid theme! Try again.\n")

        while True:
            mood = input("Choose mood (romantic, sad, peaceful): ").strip().lower()
            if mood in ["romantic", "sad", "peaceful"]:
                break
            print("Invalid mood! Try again.\n")

        while True:
            style = input("Choose style (rhyming, haiku, free verse): ").strip().lower()
            if style in ["rhyming", "haiku", "free verse"]:
                break
            print("Invalid style! Try again.\n")

        print("\nGenerating poem...\n")
        poem = generate_poem(theme, mood, style)
        print("----------- POEM -----------\n")
        print(poem)
        print("\n----------------------------\n")

     
        save = input("Save poem to file? (y/n): ").strip().lower()
        if save == "y":
            with open("poem.txt", "w", encoding="utf-8") as f:
                f.write(poem)
            print("Poem saved to poem.txt\n")

   
        again = input("Generate another poem? (y/n): ").strip().lower()
        if again != "y":
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()