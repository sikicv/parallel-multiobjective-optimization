import math

def dominira(ocene_a, ocene_b):
    #Da li resenje A dominira resenjem B? (vece = bolje)
    bolje = False
    for a, b in zip(ocene_a, ocene_b):
        if a < b:
            return False
        if a > b:
            bolje = True

    return bolje

def _dominaciona_tabela(kandidati):
    """O(n^2) deo: za svakog kandidata p, racuna:
      S[p] - indeksi koje p dominira,
      broj[p] - koliko kandidata dominira p.
    """
    n = len(kandidati)
    S = [[] for _ in range(n)]
    broj = [0] * n

    for p in range(n):
        op = kandidati[p][1]
        for q in range(n):
            if q == p:
                continue

            oq = kandidati[q][1]
            if dominira(op, oq):
                S[p].append(q)
            elif dominira(oq, op):
                broj[p] += 1

    return S, broj

def _dominaciona_tabela_paralelno(kandidati, executor):
    n = len(kandidati)
    S = [[] for _ in range(n)]
    broj = [0] * n

    def obradi_p(p):
        op = kandidati[p][1]    
        for q in range(n):
            if q == p:
                continue
            oq = kandidati[q][1]
            if dominira(op, oq):
                S[p].append(q)
            elif dominira(oq, op):
                broj[p] += 1

    list(executor.map(obradi_p, range(n)))

    return S, broj
        

def _slojevi_iz_tabele(kandidati, S, broj):
    #Iz tabele izvlaci slojeve rang 1, 2, 3...#
    slojevi = []
    tekuci = [p for p in range(len(kandidati)) if broj[p] == 0]

    while tekuci:
        slojevi.append([kandidati[p] for p in tekuci])
        sledeci = []
        for p in tekuci:
            for q in S[p]:
                broj[q] -= 1
                if broj[q] == 0:
                    sledeci.append(q)
        tekuci = sledeci

    return slojevi

def pareto_slojevi(kandidati, executor=None):
    if executor is None:
        S, broj = _dominaciona_tabela(kandidati)
    else:
        S, broj = _dominaciona_tabela_paralelno(kandidati, executor)

    return _slojevi_iz_tabele(kandidati, S, broj)

def razredjenost(sloj):
    #Mera razredjenosti unutar jednog sloja#
    m = len(sloj)
    if m == 0:
        return {}

    mere = {sek: 0.0 for sek, _ in sloj}
    broj_kriterijuma = len(sloj[0][1])
    for k in range(broj_kriterijuma):
        sortirano = sorted(sloj, key=lambda par: par[1][k])
        raspon = sortirano[-1][1][k] - sortirano[0][1][k]
        if raspon == 0:
            continue
        mere[sortirano[0][0]] = math.inf
        mere[sortirano[-1][0]] = math.inf
        for i in range(1, m - 1):
            sek = sortirano[i][0]
            if mere[sek] == math.inf:
                continue
            mere[sek] += (sortirano[i+1][1][k] - sortirano[i-1][1][k]) / raspon

    return mere

def azuriraj(populacija, arhiva, novi, N, executor=None):
    #Kraj iteracije
    vidjeno = set()
    spojeno = []
    for zapis in list(arhiva) + list(populacija) + list(novi):
        sek, ocene = zapis[0], tuple(zapis[1])
        if sek not in vidjeno:
            vidjeno.add(sek)
            spojeno.append((sek, ocene))

    slojevi = pareto_slojevi(spojeno, executor)
    if not slojevi:
        return [], []

    #Arhiva: ceo prvi sloj, sa svojim merama razredjenosti
    mere_fronta = razredjenost(slojevi[0])
    nova_arhiva = [(sek, ocene, mere_fronta[sek]) for sek,ocene in slojevi[0]]

    #Populacija: redom po rangovima: ako sloj ne staje, uzimamo najredje
    nova_populacija = []
    for rang, sloj in enumerate(slojevi, start=1):
        mere = razredjenost(sloj)
        preostalo = N - len(nova_populacija)
        if len(sloj) <= preostalo:
            nova_populacija.extend(
                (sek, ocene, rang, mere[sek]) for sek, ocene in sloj
            )
        else:
            po_meri = sorted(sloj, key=lambda par: mere[par[0]], reverse=True)
            nova_populacija.extend(
                (sek, ocene, rang, mere[sek]) for sek, ocene in po_meri[:preostalo]
            )
            break

    return nova_populacija, nova_arhiva