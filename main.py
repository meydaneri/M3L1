from flask import Flask
import random

app = Flask(__name__)

facts_list =[
    "Teknolojik bağımlılıktan mustarip olan çoğu kişi, kendilerini şebeke kapsama alanı dışında bulduklarında veya cihazlarını kullanamadıkları zaman yoğun stres yaşarlar.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.",
    "Teknolojik bağımlılık çalışması, modern bilimsel araştırmanın en ilgili alanlarından biridir.",
    "2019'Teknolojik bağımlılıkla mücadele etmenin bir yolu, zevk veren ve ruh halini iyileştiren faaliyetler aramaktır",
    "Teknolojik bağımlılıkla mücadele etmenin bir yolu, zevk veren ve ruh halini iyileştiren faaliyetler aramaktır."
]

@app.route("/")
def hello_world():
    return f'<p>{random.choice(facts_list)}</p>'

@app.route("/bilmece")
def bilmece():
    return"<h1>Pazardan Aldım bir tane eve geldim bin tanebilin bakalım cevap nedir??                                                                         =========================      Cevap NAR </h1>"

@app.route("/esreftek")
def esreftek():
    return"<h1> Siz Hepiniz Eşref TEK </h1>"

app.run(debug=True)