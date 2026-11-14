# Paralelna visekriterijumska optimizacija sekvenci (P1-P6)

Projekat implementira visekriterijumsku Pareto optimizaciju sekvenci duzine 32 nad alfabetom od 20 standardnih oznaka (`ACDEFGHIKLMNPQRSTVWY`), uz istovremenu optimizaciju tri suprotstavljene metrike iz deterministickog evaluatora (`oceni.py`).

## 1. Struktura projekta i uputstvo za pokretanje

* `oceni.py` — deterministicki evaluator tri metrike (veca vrednost svake metrike je bolja).
* `pareto.py` — provera dominacije, podela kandidata na Pareto slojeve (rangove), izracunavanje mere razredjenosti i paralelna izgradnja dominacione tabele.
* `pretraga.py` — sekvencijalna (`P1`) i visenitna (`P2`) implementacija pretrage.
* `pretraga_procesi.py` — viseprocesna pretraga sa razmenom kandidata po zadatim topologijama (`P3`–`P6`).
* `pokreni_sve.py` — skripta za pokretanje svih eksperimenata (`P1`–`P6`) kroz zadata semena (`[1, 42, 100]`), izracunavanje hipervolumena (`HV3D`) i generisanje fajla `rezultati.md`.
* `test_p1.py`, `test_p2.py`, `test_procesi.py` — jedinicni i konkurentni testovi ispravnosti za sve tri faze razvoja.
* `rezultati.md` — sirovi rezultati merenja, metrike po pokretanjima i konacne Pareto arhive.
* `IZVESTAJ.md` — analiza performansi, medjusobna poredjenja eksperimenata i zakljucci.

### Pokretanje testova i merenja

Pre pokretanja aktivirati virtuelno okruzenje (`.venv`), a zatim izvrsiti testove i kompletnu skriptu za merenje:

```bash
# Pokretanje provera ispravnosti za sve tri faze
python3 test_p1.py
python3 test_p2.py
python3 test_procesi.py

# Pokretanje kompletnih merenja P1-P6 i generisanje rezultati.md
python3 pokreni_sve.py
```

## 2. Pravila pretrage i organizacija niti i procesa

### Strukture podataka

* **Populacija** (najvise $N$ kandidata): cuva se kao lista uredjena po Pareto rangu i meri razredjenosti.
* **Pareto arhiva**: cuva iskljucivo prvi nedominirani sloj (rang 1).
* **Evidencija**: recnik (`dict`) koji mapira svaku poznatu sekvencu u njene ocene (ili `None` dok je evaluacija u toku), cime je omogucena $O(1)$ provera duplikata.

### Visenitna verzija (`P2` — `1x4`)

* $T$ radnickih niti konkurentno generise i evaluira kandidate dok se ne prikupi $M$ novih resenja u iteraciji, ne potrosi budzet $B$ ili ne dostigne prag uzastopnih neuspesnih pokusaja $G = 100$.
* Pristup generatoru slucajnih brojeva (`np.random.default_rng`) zasticen je bravom `lock_rng`, dok su provera duplikata, rezervacija sekvence upisom `None` u evidenciju, umanjenje budzeta i azuriranje deljenog brojaca neuspeha zasticeni bravom `lock_stanje`.
* Sam poziv funkcije `oceni()` izvrsava se van kriticne sekcije radi maksimalnog paralelizma.
* Izracunavanje dominacione tabele pri azuriranju populacije i arhive paralelizovano je zasebnim `ThreadPoolExecutor`-om sa istim brojem niti $T$ (svaka nit pise rezultate iskljucivo na svoj indeks $p$, bez medjusobnog preklapanja).

### Viseprocesna verzija (`P3`–`P6` — `4x1`)

* Svaki od $P$ procesa dobija ravnomeran deo budzeta $B / P$ i odrzava sopstvenu populaciju, Pareto arhivu, evidenciju, generator slucajnih brojeva i lokalni brojac neuspeha $G$.
* U konfiguracijama sa razlicitim stopama mutacije (`P4`–`P6`), procesima se dodeljuje geometrijski rasporedjen niz vrednosti $\lambda_i = \lambda \cdot 2^{i - (P-1)/2}$ (za $\lambda = 2.0$ i $P = 4$: `[0.707, 1.414, 2.828, 5.657]`), cime se kombinuje lokalno fino podesavanje i siroko istrazivanje prostora.
* Procesi ne dele memoriju; sva komunikacija odvija se iskljucivo slanjem poruka preko `multiprocessing.Queue` redova.

## 3. Protokol razmene i spajanje rezultata

* **Izbor i slanje kandidata:** Nakon svakih $E$ zavrsenih lokalnih iteracija, proces iz svoje Pareto arhive bira najvise $K$ kandidata sa najvecom merom razredjenosti (ukoliko arhiva ima $\le K$ elemenata, salje sve raspolozive). Poruka formata `(id_posiljaoca, [(sekvenca, ocene), ...])` salje se svim susedima odredjenim topologijom (`prsten`, `zvezda` ili `svi_svima`).
* **Neblokirajuci prijem:** Na pocetku svake lokalne iteracije proces u petlji poziva `get_nowait()` uz hvatanje izuzetka `queue.Empty` kako bi bez cekanja preuzeo sve pristigle poruke. Sekvence koje vec postoje u lokalnoj evidenciji se odbacuju, dok se nove upisuju u evidenciju sa primljenim ocenama — bez poziva evaluatora, bez trosenja budzeta $B / P$ i bez resetovanja lokalnog brojaca neuspeha $G$.
* **Zavrsno spajanje rezultata:** Za prikupljanje konacnih rezultata odabran je namenski `multiprocessing.Queue` red (`rez_red`). U `finally` bloku funkcije `_radnik` svaki proces obavezno salje svoju lokalnu arhivu i statistike (ukljucujuci opis izuzetka u slucaju greske), cime se sprecava trajno blokiranje glavnog procesa ako neki radnik ranije zavrsi zbog praga $G$ ili greske. Glavni proces zatim objedinjuje sve pristigle arhive bez duplikata i primenom funkcije `dominira()` izdvaja konacni nedominirani Pareto front.

## 4. Uradjene provere ispravnosti

* **Jedna nit (`test_p1.py`):** Provera relacije dominacije, podele na Pareto slojeve, racunanja mere razredjenosti (ukljucujuci slucaj nultog raspona), generisanja mutanata i ukrstanja, filtriranja duplikata, secenja populacije na $N$ najredjih kandidata i oba uslova zaustavljanja (mali budzet $B = 15$ i prag uzastopnih duplikata $G = 100$).
* **Vise niti (`test_p2.py`):** Provera identicnosti paralelnog i sekvencijalnog Pareto rangiranja, izvrsavanje sa parametrima koji nisu deljivi brojem niti ($T = 5, B = 47, M = 13$) uz kontrolu da nijedna iteracija ne prikupi vise od $M$ kandidata, kao i stres-test sa $T = 16$ niti nad malim prostorom sekvenci koji potvrdjuje da u evidenciji nema duplih niti nedovrsenih evaluacija.
* **Vise procesa (`test_procesi.py`):** Provera suseda za topologije `prsten`, `zvezda` i `svi_svima`, obrada poznatog, dominiranog i nedominiranog migranta, rano zaustavljanje procesa sa malim budzetom bez blokiranja ostalih procesa u prstenu, kao i provera da zavrsno spajanje arhiva daje identican skup kao direktno rangiranje svih jedinstvenih kandidata.

## 5. Okruzenje i koriscene biblioteke

* **Procesor i jezgra:** AMD Ryzen 7 PRO 4750U with Radeon Graphics (8 fizickih jezgara / 16 logickih niti)
* **Verzija Pythona:** Python 3.12
* **Koriscene biblioteke:** `numpy` (generator slucajnih brojeva `np.random.default_rng`), uz standardne biblioteke `threading`, `concurrent.futures`, `multiprocessing`, `queue`, `time`, `math`, `json`.