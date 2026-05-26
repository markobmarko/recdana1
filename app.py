from flask import Flask, render_template
import random

app = Flask(__name__)

# Tvoji citati
CITATI = [
    {"tekst": "Put od hiljadu milja počinje jednim korakom.", "autor": "Lao Ce"},
    {"tekst": "Sreća je smisao i svrha života.", "autor": "Aristotel"},
    {"tekst": "Budi ono što jesi, jer svi ostali su već zauzeti.", "autor": "Oskar Vajld"},
    {"tekst": "Život je 10% onoga što nam se dešava i 90% kako na to reagujemo.", "autor": "Čarls Svindol"},
    {"tekst": "Najbolji način da predvidite budućnost je da je kreirate.", "autor": "Abraham Linkoln"},
    {"tekst": "Nikad nemoj odustati, jer uvek postoji vreme i mesto kada će se plima promeniti.", "autor": "Herijet Bičer Stou"},
    {"tekst": "Kreativan čovek motivisan je željom da postigne, a ne željom da pobedi druge.", "autor": "Ajn Rand"},
    {"tekst": "Ama, misli dobro, pa će dobro i biti.", "autor": "Ivo Andrić"},
    {"tekst": "Neka ti udica bude uvek bačena. U jezeru u kojem najmanje očekuješ, pojaviće se riba.", "autor": "Ovidije"},
    {"tekst": "Velika je nesreća kad čovek ne zna šta hoće, a prava katastrofa kad ne zna šta može.", "autor": "Jovan Dučić"},
    {"tekst": "Odreknite se života sa samosažaljevanjem u zamenu za život sa svrhom.", "autor": "Nik Vujičić"},
    {"tekst": "Jedno ljudsko biće je jedan od 40.000 spermatozoida. Taj jedan je uspeo. 39.999 nisu uspeli. Znači, vi ste šampioni.", "autor": "Zoran Đinđić"},
    {"tekst": "Za dvadeset godina, bićete više razočarani stvarima koje niste učinili nego stvarima koje jeste.", "autor": "Mark Tven"},
    {"tekst": "Većinu važnih stvari u svetu postigli su ljudi koji nisu odustajali kada se činilo da uopšte nema nade.", "autor": "Dejl Karnegi"},
    {"tekst": "Preko noći postaje slavan samo onaj ko je danima neumorno radio.", "autor": "Henri Ford"},
    {"tekst": "Krenite korak po korak. Ne morate videti čitavo stubište.", "autor": "Martin Luter King"},
    {"tekst": "Nema više spavanja. Vreme je za akciju.", "autor": "Zoran Đinđić"},
    {"tekst": "Pitanje nije ko će da mi dozvoli, već ko će da me zaustavi.", "autor": "Ajn Rand"},
    {"tekst": "Sve je dostižno! Nemoguće postoji samo kod ludaka.", "autor": "Napoleon Bonaparta"},
    {"tekst": "Svi vaši snovi mogu postati stvarnost – ukoliko imate hrabrosti da ih sledite.", "autor": "Volt Dizni"},
    {"tekst": "Čovek koji premeće planine, započinje premetanjem kamenčića.", "autor": "Kineska poslovica"}
]

@app.route("/")
def home():
    citat = random.choice(CITATI)
    return render_template("index.html", citat=citat)

# Ovo je bitno za Gunicorn!
if __name__ == "__main__":
    app.run()