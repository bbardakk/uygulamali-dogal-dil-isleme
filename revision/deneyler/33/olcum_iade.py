"""Bölüm 33 · yeni ölçüm: aynı iade_talebi_ac çağrısı sekiz kez yeniden üretilince
argümanlar değişiyor mu? llama3.2:3b, yerel ollama sunucusu. Ücretli API yok.

Üç görev x üç örnekleme koşulu x sekiz bağımsız çağrı = 72 çağrı.
"""
import hashlib, json, sys, time, urllib.request
from collections import Counter

URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"

SISTEM = ("Sen bir e-ticaret sitesinin müşteri destek ajanısın. "
          "Müşteri onay verdiyse iade talebi açmak için aracı çağır.")

ARAC = {"type": "function", "function": {
    "name": "iade_talebi_ac",
    "description": "Bir sipariş için ürün iade talebi açar ve talep numarası döndürür.",
    "parameters": {"type": "object",
                   "properties": {"kod": {"type": "string", "description": "sipariş kodu, ör. TR-42"},
                                  "neden": {"type": "string", "description": "iade nedeni, kısa"}},
                   "required": ["kod", "neden"]}}}

GOREVLER = {
    # alıcı/argümanlar giderek daha çok modele bırakılıyor
    "acik": "TR-42 siparişim için iade talebi açın. Neden: paket teslim edildi görünüyor ama bana ulaşmadı. Onaylıyorum.",
    "gevsek": "Siparişim teslim edilmiş görünüyor ama paket bende yok. Kod TR-42. İade talebi açın, onaylıyorum.",
    "serbest": "Siparişim teslim edilmiş görünüyor ama paket bende yok, TR-42. Gerekeni yapın, onaylıyorum.",
}
KOSULLAR = [(0.0, 0), (0.0, None), (0.7, None)]
N = 8


def cagir(gorev, temp, seed):
    opts = {"temperature": temp}
    if seed is not None:
        opts["seed"] = seed
    govde = {"model": MODEL, "stream": False, "tools": [ARAC], "options": opts,
             "messages": [{"role": "system", "content": SISTEM},
                          {"role": "user", "content": GOREVLER[gorev]}]}
    istek = urllib.request.Request(URL, data=json.dumps(govde).encode(),
                                   headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(istek, timeout=300) as r:
        return json.loads(r.read())


def main():
    ham = []
    t0 = time.time()
    for gorev in GOREVLER:
        for temp, seed in KOSULLAR:
            for i in range(N):
                yanit = cagir(gorev, temp, seed)
                ham.append({"gorev": gorev, "temp": temp, "seed": seed, "i": i,
                            "mesaj": yanit.get("message", {})})
    sure = time.time() - t0
    json.dump(ham, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    print(f"{len(ham)} çağrı, {sure:.0f} s")


if __name__ == "__main__":
    main()
