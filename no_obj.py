from gtts import gTTS

text='no object detected'

file=gTTS(text=text,lang='en')

file.save(r"C:\Users\arvin\OneDrive\Documents\MLBlind\output.mp3")# specify the saving location here

