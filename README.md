# 🎭 Offline AI Poetry Generator

A Python-based interactive poetry generator that creates unique poems based on themes, moods, and styles. No internet connection or AI APIs required!

## ✨ Features

- **Three Themes**: Love, Nature, and Life
- **Multiple Moods**: Romantic, Sad, and Peaceful
- **Various Styles**: Rhyming, Haiku, and Free Verse
- **Intelligent Word Selection**: Avoids repetition using unique word tracking
- **Save Functionality**: Export your favorite poems to a text file
- **Interactive CLI**: User-friendly command-line interface
- **Offline**: No internet connection or API keys needed

## 📋 Requirements

- Python 3.6 or higher
- No external dependencies required (uses only built-in libraries)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/poem-generator.git
cd poem-generator
```

2. Run the program:
```bash
python Main.py
```

## 💻 Usage

1. Launch the program:
```bash
python Main.py
```

2. Follow the interactive prompts:
   - **Choose a theme**: love, nature, or life
   - **Select a mood**: romantic, sad, or peaceful
   - **Pick a style**: rhyming, haiku, or free verse

3. The program will generate a unique poem based on your choices

4. Optionally save the poem to `poem.txt`

5. Generate another poem or exit

### Example Session

```
==============================
      OFFLINE AI POETRY GENERATOR
==============================

Choose theme (love, nature, life): nature
Choose mood (romantic, sad, peaceful): peaceful
Choose style (rhyming, haiku, free verse): haiku

Generating poem...

----------- POEM -----------

serene nature flows gently through the valley
whispers lush nature peacefully among the flowers
gentle nature shines beneath the trees

----------------------------

Save poem to file? (y/n): y
Poem saved to poem.txt

Generate another poem? (y/n): n

Goodbye!
```

## 📂 Project Structure

```
poem-generator/
│
├── Main.py              # Entry point and CLI interface
├── Poem_generator.py    # Core poem generation logic
├── poem.txt            # Output file (created when saving poems)
└── README.md           # This file
```

## 🎨 How It Works

The generator uses a rule-based approach with extensive word banks:

1. **Word Banks**: Contains carefully curated adjectives, verbs, adverbs, and endings for each theme
2. **Mood Adaptation**: Dynamically adjusts vocabulary based on the selected mood
3. **Style Implementation**:
   - **Rhyming**: Incorporates rhyme schemes using predefined rhyme groups
   - **Haiku**: Generates 3-line poems with a minimalist structure
   - **Free Verse**: Creates 8-line poems with varied sentence patterns
4. **Smart Word Selection**: Tracks used words to ensure variety and avoid repetition

## 🛠️ Customization

You can customize the poetry by editing `Poem_generator.py`:

- **Add new themes**: Expand the `data` dictionary
- **Modify word banks**: Update adjectives, verbs, adverbs, and endings
- **Create new rhyme groups**: Add to the `rhymes` dictionary
- **Adjust poem length**: Modify the range in `generate_poem()` function

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

- Add new themes, moods, or styles
- Expand word banks for more variety
- Improve the poem generation algorithm
- Add new features (e.g., different poem formats)
- Fix bugs or improve documentation

Please feel free to submit a Pull Request!

## 🙏 Acknowledgments

- Inspired by the beauty of poetry and the desire to make creative writing accessible
- Built with Python's simplicity and elegance in mind
