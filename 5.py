kitob = {
    "Anvar": "901234567",
    "Olim": "935551122",
    "Sardorbek": "977778899",
    "Dilnoza": "883334455",
}

natija = sorted(kitob.items(), key=lambda p: len(p[0]))
print(natija)

saralangan = dict(natija)
print(saralangan)