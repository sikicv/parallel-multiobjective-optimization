"""
P3-P6: vise procesa sa razmenom kandidata kroz topologije.
"""
import time
import queue as queue_mod
import multiprocessing as mp

from pretraga import Pretraga
from pareto import azuriraj, dominira
from oceni import oceni


def susedi(i, P, topologija):
    """Lista procesa kojima proces i salje poruke u jednoj razmeni."""
    if topologija == "prsten":
        return [(i + 1) % P]
    if topologija == "zvezda":
        return list(range(1, P)) if i == 0 else [0]
    if topologija == "svi_svima":
        return [j for j in range(P) if j != i]
    raise ValueError(f"Nepoznata topologija: {topologija}")


def lambde(lam, P):
    return [round(lam * 2.0 ** (i - (P - 1) / 2), 3) for i in range(P)]


def _razredjenost_arhive(arhiva):
    d = {s: 0.0 for s, *rest in arhiva}
    for m in range(3):
        red = sorted(arhiva, key=lambda kv: kv[1][m])
        d[red[0][0]] = float("inf")
        d[red[-1][0]] = float("inf")
        raspon = red[-1][1][m] - red[0][1][m]
        if raspon == 0:
            continue
        for j in range(1, len(red) - 1):
            d[red[j][0]] += (red[j + 1][1][m] - red[j - 1][1][m]) / raspon
    return d


class LokalnaPretraga(Pretraga):

    def __init__(self, moj_id, ulazni_red, izlazni_redovi, K, E,
                 startna_sekvenca, seme, B, N, k, M, lam, G):
        super().__init__(startna_sekvenca, seme, B=B, N=N, k=k, M=M, lam=lam, G=G)
        self.moj_id = moj_id
        self.ulazni_red = ulazni_red
        self.izlazni_redovi = izlazni_redovi
        self.K = K
        self.E = E
        self.broj_iteracija = 0
        self.broj_poslatih = 0
        self.broj_primljenih = 0
        self.broj_duplikata = 0
        self.poreklo = {}

    def broj_tudjih_u_arhivi(self):
        return sum(1 for s, *rest in self.arhiva
                   if self.poreklo.get(s, self.moj_id) != self.moj_id)

    def _prijem(self, novi):
        while True:
            try:
                od, poruka = self.ulazni_red.get_nowait()
            except queue_mod.Empty:
                return
            for stavka in poruka:
                sek, ocene = stavka[0], stavka[1]
                if sek in self.evidencija:
                    self.broj_duplikata += 1
                    continue
                self.evidencija[sek] = tuple(ocene)
                self.poreklo[sek] = od
                novi.append((sek, self.evidencija[sek]))
                self.broj_primljenih += 1

    def _slanje(self):
        if self.broj_iteracija % self.E != 0 or not self.arhiva:
            return
        if len(self.arhiva) <= self.K:
            izabrani = list(self.arhiva)
        else:
            d = _razredjenost_arhive(self.arhiva)
            izabrani = sorted(self.arhiva, key=lambda kv: -d[kv[0]])[: self.K]
        
        # Šaljemo čiste parove (sekvenca, ocene)
        poruka = [(sek, tuple(ocene)) for sek, ocene, *rest in izabrani]
        """for red in self.izlazni_redovi:
            red.put((self.moj_id, poruka))
        self.broj_poslatih += len(poruka) * len(self.izlazni_redovi)
        """
        for red in self.izlazni_redovi:
            try:
                red.put_nowait((self.moj_id, poruka))
                self.broj_poslatih += len(poruka)
            except queue_mod.Full:
                pass
            
    def _iteracija(self):
        novi = []
        self._prijem(novi)

        broj_lokalnih = 0
        while (broj_lokalnih < self.M
               and self.budzet_preostalo > 0
               and self.broj_neuspeha < self.G):
            dete = self._generisi_dete()
            if dete is None:
                break
            if dete in self.evidencija:
                self.broj_neuspeha += 1
                continue
            self.budzet_preostalo -= 1
            self.broj_evaluacija += 1
            ocene = oceni(dete)
            self.evidencija[dete] = ocene
            novi.append((dete, ocene))
            broj_lokalnih += 1
            self.broj_neuspeha = 0

        rez = azuriraj(self.populacija, self.arhiva, novi, self.N)
        if rez is not None:
            self.populacija, self.arhiva = rez
        self.broj_iteracija += 1

        self._slanje()
        return self.budzet_preostalo > 0 and self.broj_neuspeha < self.G

    def pokreni(self):
        self._pocetna_populacija()
        while self._iteracija():
            pass


def _radnik(moj_id, ulazni_red, izlazni_redovi, rez_red, lam,
            startna_sekvenca, seme, B, N, k, M, G, K, E):
    rezultat = {"id": moj_id, "greska": None, "arhiva": []}
    try:
        lp = LokalnaPretraga(moj_id, ulazni_red, izlazni_redovi, K, E,
                             startna_sekvenca, seme, B, N, k, M, lam, G)
        lp.pokreni()
        neprocitano = 0
        while True:
            try:
                _, poruka = lp.ulazni_red.get_nowait()
            except queue_mod.Empty:
                break
            neprocitano += len(poruka)
        rezultat.update({
            "lam": round(lam, 3),
            "eval": lp.broj_evaluacija,
            "iteracije": lp.broj_iteracija,
            "poslato": lp.broj_poslatih,
            "primljeno": lp.broj_primljenih,
            "duplikati": lp.broj_duplikata,
            "iz_tudjeg": lp.broj_tudjih_u_arhivi(),
            "poreklo": dict(lp.poreklo),
            "neprocitano": neprocitano,
            "arhiva": lp.arhiva,
        })
    except Exception as e:
        rezultat["greska"] = repr(e)
    finally:
        rez_red.put(rezultat)


def spoji_arhive(rezultati):
    spoj = {}
    for r in rezultati:
        for stavka in r.get("arhiva", []):
            sek, oc = stavka[0], stavka[1]
            spoj[sek] = tuple(oc)
    kandidati = list(spoj.items())
    globalna = [kv for kv in kandidati
                if not any(dominira(o2, kv[1])
                           for s2, o2 in kandidati if s2 != kv[0])]
    return globalna, len(kandidati) - len(globalna)


def pokreni(B=4000, P=4, N=50, k=4, M=20, lam=2.0, G=100, K=6, E=5,
            topologija="prsten", razlicite_lam=False, seme=42,
            startna_sekvenca=""):
    assert B % P == 0, "Postavka: ukupan budzet je deljiv sa brojem procesa"
    assert len(startna_sekvenca) > 0, "Zadaj START"
    B_po_procesu = B // P
    lams = lambde(lam, P) if razlicite_lam else [lam] * P

    ulazni_redovi = [mp.Queue() for _ in range(P)]
    rez_red = mp.Queue()
    procesi = []
    for i in range(P):
        izlazni = [ulazni_redovi[j] for j in susedi(i, P, topologija)]
        procesi.append(mp.Process(
            target=_radnik,
            args=(i, ulazni_redovi[i], izlazni, rez_red, lams[i],
                  startna_sekvenca, [seme, i], B_po_procesu, N, k, M, G, K, E)))

    """t0 = time.perf_counter()
    for p in procesi:
        p.start()
    for p in procesi:
        p.join()
    rezultati = []
    for _ in range(P):
        try:
            rezultati.append(rez_red.get(timeout=10))
        except queue_mod.Empty:
            rezultati.append({"id": None, "greska": "proces nije javio rezultat",
                              "arhiva": []})
    vreme = time.perf_counter() - t0"""

    t0 = time.perf_counter()
    for p in procesi:
        p.start()

    rezultati = []
    while len(rezultati) < P:
        try:
            rezultati.append(rez_red.get(timeout=0.5))
        except queue_mod.Empty:
            if not any(p.is_alive() for p in procesi):
                try:
                    rezultati.append(rez_red.get_nowait())
                except queue_mod.Empty:
                    break

    for p in procesi:
        p.join()

    while len(rezultati) < P:
        rezultati.append({"id": None, "greska": "proces nije javio rezultat",
                          "arhiva": []})
    vreme = time.perf_counter() - t0

    rezultati.sort(key=lambda r: r["id"] if r["id"] is not None else 999)
    globalna, dominiranih = spoji_arhive(rezultati)

    print(f"topologija: {topologija}, lam po procesima: {lams}")
    print(f"vreme: {vreme:.2f}s, globalna arhiva: {len(globalna)}")
    for r in rezultati:
        if r["greska"]:
            print(f"  GRESKA u procesu {r['id']}: {r['greska']}")
        else:
            print("  " + str({k: r[k] for k in
                              ("id", "lam", "eval", "iteracije", "poslato",
                               "primljeno", "duplikati", "iz_tudjeg", "neprocitano")}))
    print("dominiranih u globalnoj arhivi:", dominiranih)
    print("globalna arhiva (sekvenca, ocene):")
    for sek, oc in globalna:
        print(f"    {sek}  {tuple(round(float(x), 4) for x in oc)}")
    return globalna


if __name__ == "__main__":
    B = 4000
    P = 4
    N = 50
    k = 4
    M = 20
    lam = 2.0
    G = 100
    K = 6
    E = 5
    seme = 42

    START = "TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN"
    assert len(START) == 32, "START mora imati 32 slova!"

    pokreni(B=B, P=P, N=N, k=k, M=M, lam=lam, G=G, K=K, E=E,
            topologija="prsten", razlicite_lam=True, seme=seme,
            startna_sekvenca=START)