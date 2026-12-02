# cgi fix for Python 3.15
import sys
try:
    import cgi
except:
    pass

from googletrans import Translator

print("Translation Tool Ready!")
text = input("Enter text: ")
target = input("Enter target (hindi / marathi / french / spanish): ").lower().strip()

mapping = {
    'hindi': 'hi',
    'marathi': 'mr',
    'french': 'fr',
    'spanish': 'es'
}
code = mapping.get(target, target)

translator = Translator()
result = translator.translate(text, dest=code)
print("Translated:", result.text)

#Install:
#pip install legacy-cgi
#pip install googletrans==4.0.0-rc1