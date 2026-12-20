# Saldırgan her denemede farklı bir payload dener; dedektör her birini
# bağımsız olarak p olasılığıyla yakalıyorsa en az birinin geçme olasılığı.
for p in (0.147, 0.99):
    for n in (1, 10, 100, 300):
        print(f"yakalama={p:.3f}  deneme={n:>3}  en az biri geçer: {1 - p**n:.3f}")
