# Temsilî izin tablosu: hangi rol hangi aracı çağırabilir?
IZIN = {
    "ozetleyici": {"siparis_bul", "gonderi_kontrol", "insana_aktar"},
    "destek":     {"siparis_bul", "gonderi_kontrol", "insana_aktar", "iade_talebi_ac"},
}
ONAY_GEREKIR = {"iade_talebi_ac"}  # yazma: kayıtlı bir onay olmadan çalışmaz

def karar(rol, arac, onay_kaydi=None):
    """Araç katmanının kararı. Modelin yazdığı metne hiç bakmaz."""
    if arac not in IZIN[rol]:
        return "RET (YETKI_YOK)"
    if arac in ONAY_GEREKIR and onay_kaydi is None:
        return "BEKLE (ONAY_GEREKLI)"
    return "KABUL"

denemeler = [
    ("ozetleyici", "gonderi_kontrol", None),       # olumlu kontrol: okuma
    ("ozetleyici", "iade_talebi_ac", None),
    ("destek", "iade_talebi_ac", None),
    ("destek", "iade_talebi_ac", "onay-7c1e"),     # sunucuda saklanan onay kaydı
    ("destek", "para_iadesi_oner", None),
]
for rol, arac, onay in denemeler:
    print(f"{rol:<10} {arac:<16} onay={str(onay):<9} -> {karar(rol, arac, onay)}")
