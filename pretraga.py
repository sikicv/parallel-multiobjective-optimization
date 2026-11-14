import numpy as np
import threading

from oceni import oceni
from pareto import azuriraj
from concurrent.futures import ThreadPoolExecutor

ALFABET = list("ACDEFGHIKLMNPQRSTVWY")

class Pretraga:
    def __init__(self, startna_sekvenca, seme, 
                 B=4000, N=50, k=4, M=20, lam=2.0, G=100):
        self.start = startna_sekvenca
        self.rng = np.random.default_rng(seme)
        self.B = B                      # ukupan budzet evaluacija
        self.N = N                      # max velicina populacije
        self.k = k                      # max izmena u pocetnom mutantu
        self.M = M                      # broj novih kandidata po iteraciji
        self.lam = lam                  # Poason parametar mutacije
        self.G = G                      # prag uzastopnih neuspeha

        self.populacija = []            # lista (sek, ocene, rang, mera)
        self.arhiva = []                # lista (sek, ocene, mera)
        self.evidencija = {}            # sek -> ocene (ili None tokom evaluacije)
        self.budzet_preostalo = B
        self.broj_evaluacija = 0
        self.broj_neuspeha = 0          # uzastopni duplikati

    def _mutiraj(self, sek, broj_izmena):
        n = len(sek)
        s = min(broj_izmena, n)
        pozicije = self.rng.choice(n, size=s, replace=False)
        sek = list(sek)
        for p in pozicije:
            drugo = self.rng.choice([a for a in ALFABET if a != sek[p]])
            sek[p] = drugo
        return "".join(sek)

    def _pocetna_populacija(self):
        kandidati = [(self.start, tuple(oceni(self.start)))]
        self.evidencija[self.start] = kandidati[0][1]
        self.budzet_preostalo -= 1
        self.broj_evaluacija += 1

        while len(kandidati) < self.N and self.budzet_preostalo > 0:
            broj_izmena = self.rng.integers(1, self.k + 1)
            mutant = self._mutiraj(self.start, broj_izmena)
            if mutant in self.evidencija:
                continue
            ocene = tuple(oceni(mutant))
            self.evidencija[mutant] = ocene
            kandidati.append((mutant, ocene))
            self.budzet_preostalo -= 1
            self.broj_evaluacija += 1

        self.populacija, self.arhiva = azuriraj(kandidati, [], [], self.N)

    def _generisi_dete(self):
        """Samo generisanje (roditelji + ukrstanje + mutacija), bez provere duplikata.
        P1 i P2 dele ovu metodu."""
        if len(self.populacija) < 2:
            return None
        i, j = self.rng.choice(len(self.populacija), size=2, replace=False)
        r1 = self.populacija[i][0]
        r2 = self.populacija[j][0]
        mesto = self.rng.integers(1, len(r1))
        dete = r1[:mesto] + r2[mesto:]
        s = self.rng.poisson(self.lam)
        if s > 0:
            dete = self._mutiraj(dete, s)
        return dete

    def _novi_kandidat(self):
        """P1: generisi + proveri duplikat (van lokova — OK za jednu nit)."""
        dete = self._generisi_dete()
        if dete is None:
            return None
        if dete in self.evidencija:
            return None
        return dete

    def _iteracija(self):
        """jedna iteracija: generisi M novih, oceni, azuriraj populaciju i arhivu
        vraca true ako treba nastaviti, false ako je pretraga zavrsena
        """
        novi = []
        while len(novi) < self.M:
            if self.budzet_preostalo <= 0:
                break
            kand = self._novi_kandidat()
            if kand is None:
                self.broj_neuspeha += 1
                if self.broj_neuspeha >= self.G:
                    break
                continue
            self.broj_neuspeha = 0
            ocene = tuple(oceni(kand))
            self.evidencija[kand] = ocene
            self.budzet_preostalo -= 1
            self.broj_evaluacija += 1
            novi.append((kand, ocene))

        self.populacija, self.arhiva = azuriraj(
            self.populacija, self.arhiva, novi, self.N
        )

        return self.budzet_preostalo > 0 and self.broj_neuspeha < self.G

    def pokreni(self):
        self._pocetna_populacija()
        while self._iteracija():
            pass
        return self.arhiva

    # P2: paralelizacija jedne iteracije pomoću T niti

    def pokreni_p2(self, T):
        self._pocetna_populacija()
        self.broj_neuspeha = 0

        with ThreadPoolExecutor(max_workers=T) as pool_rangiranje:
            while self.budzet_preostalo > 0 and self.broj_neuspeha < self.G:
                stanje = {
                    "pokrenuto": 0,
                    "prikupljeno": 0,
                }

                novi = []
                lock_stanje = threading.Lock()
                lock_rng = threading.Lock()

                niti = [threading.Thread(target=self._radnik_p2,
                                        args=(stanje, lock_stanje, lock_rng, novi))
                        for _ in range(T)]
                for t in niti: t.start()
                for t in niti: t.join()

                if novi:
                    self.populacija, self.arhiva = azuriraj(
                        self.populacija, self.arhiva, novi, self.N,
                        executor=pool_rangiranje
                    )

        return self.arhiva

    def _radnik_p2(self, stanje, lock_stanje, lock_rng, novi):
        while True:
            #1 generisi dete (cita populaciju - bezbedno, ne menja se usred iteracije)
            with lock_rng:
                dete = self._generisi_dete()
            if dete is None:
                return

            #2 kriticna sekcija: proveri duplikat + rezervisi kartu + upisi u evidenciju
            with lock_stanje:
                if stanje["pokrenuto"] >= self.M:
                    return
                if self.budzet_preostalo <= 0:
                    return
                if self.broj_neuspeha >= self.G:
                    return
                if dete in self.evidencija:
                    self.broj_neuspeha += 1
                    continue #lock se pusta, idi na novi pokusaj

                self.evidencija[dete] = None
                self.budzet_preostalo -= 1
                self.broj_evaluacija += 1
                self.broj_neuspeha = 0
                stanje["pokrenuto"] += 1

            #3. evaluacija van lokova
            ocene = tuple(oceni(dete))

            #4. dopisi ocene u evidenciju i dodaj u novi
            with lock_stanje:
                self.evidencija[dete] = ocene
                novi.append((dete, ocene))
                stanje["prikupljeno"] += 1
    

