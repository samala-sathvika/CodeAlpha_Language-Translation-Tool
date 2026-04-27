from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

root = Tk()
root.title("Language Translation Tool")
root.geometry("600x400")

def translate_text():
    text = input_text.get("1.0", END).strip()
    target = target_lang.get()

    if text:
        translated = GoogleTranslator(source='auto', target=target).translate(text)
        output_text.delete("1.0", END)
        output_text.insert(END, translated)

languages = ["en", "te", "hi", "fr", "de", "es"]

Label(root, text="Enter Text").pack()
input_text = Text(root, height=5, width=60)
input_text.pack()

target_lang = ttk.Combobox(root, values=languages)
target_lang.set("te")
target_lang.pack(pady=10)

Button(root, text="Translate", command=translate_text).pack()

Label(root, text="Translated Text").pack()
output_text = Text(root, height=5, width=60)
output_text.pack()

root.mainloop()