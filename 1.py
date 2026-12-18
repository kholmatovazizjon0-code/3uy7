def harf_soni(matn, harf):
    soni = 0
    for h in matn:
        if h == harf:
            soni += 1
    return soni

print(harf_soni("assalom", "s"))