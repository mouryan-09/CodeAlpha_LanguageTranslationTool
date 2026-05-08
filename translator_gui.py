from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# Supported languages
languages = GoogleTranslator().get_supported_languages(as_dict=True)

def translate_text():
    try:
        text = input_text.get("1.0", END).strip()

        source_name = source_lang.get()
        target_name = target_lang.get()

        # Auto detect language
        if source_name == "auto":
            source_code = "auto"
        else:
            source_code = languages[source_name]

        target_code = languages[target_name]

        translated = GoogleTranslator(
            source=source_code,
            target=target_code
        ).translate(text)

        # Show translated text
        output_text.delete("1.0", END)
        output_text.insert(END, translated)

        # Default pronunciation message
        pronunciation = "Pronunciation not available for this language"

        # Telugu transliteration
        if target_code == "te":
            pronunciation = transliterate(
                translated,
                sanscript.TELUGU,
                sanscript.ITRANS
            )

        # Hindi transliteration
        elif target_code == "hi":
            pronunciation = transliterate(
                translated,
                sanscript.DEVANAGARI,
                sanscript.ITRANS
            )

        # Tamil transliteration
        elif target_code == "ta":
            pronunciation = transliterate(
                translated,
                sanscript.TAMIL,
                sanscript.ITRANS
            )

        pronunciation_text.delete("1.0", END)
        pronunciation_text.insert(END, pronunciation)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Copy translated text
def copy_text():
    translated = output_text.get("1.0", END).strip()

    if translated:
        root.clipboard_clear()
        root.clipboard_append(translated)

        messagebox.showinfo(
            "Copied",
            "Translated text copied to clipboard!"
        )

# Clear all text boxes
def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)
    pronunciation_text.delete("1.0", END)

# Swap languages
def swap_languages():
    source = source_lang.get()
    target = target_lang.get()

    source_lang.set(target)
    target_lang.set(source)

# Main Window
root = Tk()
root.title("AI Language Translation Tool")
root.geometry("750x650")
root.configure(bg="#f0f0f0")

# Title
Label(
    root,
    text="AI Language Translation Tool",
    font=("Arial", 22, "bold"),
    bg="#f0f0f0"
).pack(pady=10)

# Input Label
Label(
    root,
    text="Enter Text",
    font=("Arial", 14),
    bg="#f0f0f0"
).pack()

# Input Text Box
input_text = Text(
    root,
    height=7,
    width=70,
    font=("Arial", 11)
)
input_text.pack(pady=5)

# Dropdown Frame
frame = Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

language_names = ["auto"] + sorted(languages.keys())

# Source Language Dropdown
source_lang = ttk.Combobox(
    frame,
    values=language_names,
    width=30
)
source_lang.set("auto")
source_lang.pack(side=LEFT, padx=10)

# Target Language Dropdown
target_lang = ttk.Combobox(
    frame,
    values=language_names,
    width=30
)
target_lang.set("telugu")
target_lang.pack(side=LEFT, padx=10)

# Swap Button
Button(
    frame,
    text="⇄ Swap",
    command=swap_languages,
    font=("Arial", 10),
    bg="#FF9800",
    fg="white"
).pack(side=LEFT, padx=10)

# Translate Button
Button(
    root,
    text="Translate",
    command=translate_text,
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white"
).pack(pady=10)

# Copy Button
Button(
    root,
    text="Copy Translation",
    command=copy_text,
    font=("Arial", 12),
    bg="#2196F3",
    fg="white"
).pack(pady=5)

# Clear Button
Button(
    root,
    text="Clear",
    command=clear_text,
    font=("Arial", 12),
    bg="#f44336",
    fg="white"
).pack(pady=5)

# Translated Text Label
Label(
    root,
    text="Translated Text",
    font=("Arial", 14),
    bg="#f0f0f0"
).pack()

# Output Text Box
output_text = Text(
    root,
    height=6,
    width=70,
    font=("Arial", 11)
)
output_text.pack(pady=5)

# Pronunciation Label
Label(
    root,
    text="Pronunciation in English Letters",
    font=("Arial", 14),
    bg="#f0f0f0"
).pack(pady=5)

# Pronunciation Text Box
pronunciation_text = Text(
    root,
    height=3,
    width=70,
    font=("Arial", 11)
)
pronunciation_text.pack(pady=5)

root.mainloop()