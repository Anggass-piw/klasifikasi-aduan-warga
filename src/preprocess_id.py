"""Preprocessing teks aduan warga Bahasa Indonesia."""
import re

SLANG = {"gw": "saya", "gue": "saya", "gak": "tidak", "ga": "tidak", "gk": "tidak", "tdk": "tidak", "yg": "yang",
         "dgn": "dengan", "utk": "untuk", "krn": "karena", "aja": "saja", "udh": "sudah", "udah": "sudah",
         "blm": "belum", "bgt": "banget", "jl": "jalan", "jln": "jalan", "rt": "rt", "rw": "rw",
         "smpah": "sampah", "nyampah": "sampah", "lampu": "lampu", "lampunya": "lampu", "mati": "mati",
         "air": "air", "banyu": "air", "banjir": "banjir", "longsor": "longsor", "maling": "maling",
         "warga": "warga", "pak": "bapak", "bu": "ibu", "tolong": "tolong", "mohon": "mohon"}
STOPWORDS = set("yang dan di ke dari untuk pada dengan atau ini itu adalah akan sudah telah juga oleh sebagai dalam tidak ada bisa dapat karena agar supaya bahwa para kami kita saya anda mereka dia nya pun lah kah tolong mohon min".split())


def clean_text(text, remove_stopwords=True):
    t = str(text).lower()
    t = re.sub(r"https?://\S+|www\.\S+", " ", t)
    t = re.sub(r"[^a-z\s]", " ", t)
    t = re.sub(r"\b(.)\1{2,}\b", r"\1\1", t)
    tokens = [SLANG.get(w, w) for w in t.split()]
    if remove_stopwords:
        tokens = [w for w in tokens if w not in STOPWORDS and len(w) > 1]
    return " ".join(tokens)


if __name__ == "__main__":
    s = "Tolong pak, lampu jalan di RT 05 udh mati seminggu, gk ada yg benerin!"
    print(clean_text(s))
