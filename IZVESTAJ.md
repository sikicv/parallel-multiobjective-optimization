# Izvestaj o eksperimentalnoj evaluaciji paralelne Pareto optimizacije (P1-P6)

## 1. Pregled eksperimentalne postavke i zbirni rezultati

Svi eksperimenti su izvrseni na racunaru sa procesorom **AMD Ryzen 7 PRO 4750U** (8 fizickih jezgara / 16 logickih niti) u okruzenju **Python 3.12**. Svaka konfiguracija (`P1`–`P6`) pokrenuta je nad pocetnom sekvencom duzine 32 (`TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN`) za tri razlicita semena generatora slucajnih brojeva (`[1, 42, 100]`) sa sledecim zajednickim parametrima:

* Ukupan budzet evaluacija: $B = 4000$
* Maksimalna velicina populacije: $N = 50$
* Maksimalan broj izmena u pocetnoj populaciji: $k = 4$
* Broj novih kandidata po iteraciji: $M = 20$
* Prag uzastopnih neuspesnih pokusaja (duplikata): $G = 100$
* Maksimalan broj kandidata u jednoj razmeni: $K = 6$

U tabeli ispod prikazane su prosecne vrednosti svih pracenih metrika kroz tri semena, ukljucujuci ostvareno ubrzanje $S = T_{P1} / T_{Pi}$ u odnosu na sekvencijalnu verziju (`P1`):

| Oznaka pokretanja | Vreme (s) | Ubrzanje ($S$) | Prosecna iteracija | Broj eval. | Velicina arhive | Hipervolumen ($HV_{3D}$) | Tacke iz drugog proc. | Poslato / Primljeno |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** (`1x1`, sekvencijalno) | 20.65s | 1.00x | 104.29ms | 4000 | 5.3 | 0.2168 | 0.0 | 0 / 0 |
| **P2** (`1x4`, visenitno) | 7.05s | 2.93x | 35.63ms | 4000 | 2.0 | 0.2981 | 0.0 | 0 / 0 |
| **P3** (`4x1`, prsten, iste $\lambda$, $E=5$) | 5.07s | 4.07x | 105.61ms | 4000 | 2.3 | 0.2272 | 1.7 | 55 / 20 |
| **P4** (`4x1`, prsten, razl. $\lambda$, $E=5$) | 5.17s | 3.99x | 107.61ms | 4000 | 3.7 | 0.2590 | 3.3 | 106 / 38 |
| **P5** (`4x1`, zvezda, razl. $\lambda$, $E=5$) | 5.13s | 4.03x | 106.85ms | 4000 | 8.0 | 0.2377 | 5.7 | 173 / 45 |
| **P6** (`4x1`, prsten, razl. $\lambda$, $E=1$) | 5.19s | 3.98x | 108.04ms | 4000 | 5.3 | 0.2736 | 5.3 | 690 / 76 |

Napomena: U svim eksperimentima zaustavljanje je nastupilo tek nakon potpunog iskoriscenja budzeta od $B = 4000$ evaluacija (nijedno pokretanje nije prevremeno zaustavljeno pragom $G = 100$).

---

## 2. Poredjenje sekvencijalne i visenitne verzije: P1 (`1x1`) vs P2 (`1x4`)

### Analiza brzine izvrsavanja
Prelaskom sa jedne niti (`P1`) na cetiri radnicke niti (`P2`), prosecno vreme izvrsavanja smanjeno je sa `20.65s` na `7.05s`, sto predstavlja ubrzanje od **$2.93\times$** (paralelna efikasnost od $73.2\%$). Prosecno trajanje jedne iteracije smanjeno je gotovo identicnim faktorom, sa `104.29ms` na `35.63ms`.

Ubrzanje je manje od teorijskog maksimuma ($4.0\times$) iz sledecih razloga:
1. **Sekvencijalna inicijalizacija:** Generisanje pocetne populacije od $N = 50$ kandidata izvrsava se jednonitno pre pokretanja paralelnih iteracija.
2. **Sinhronizaciona barijera po iteraciji:** Na kraju svake iteracije od $M = 20$ kandidata sve niti moraju da zavrse rad (`join()`) kako bi glavna nit bezbedno azurirala populaciju i arhivu, sto unosi cekanje na najsporiju nit u svakoj od 198 iteracija.
3. **Sadrzaj kriticnih sekcija i Python okruzenje:** Iako se najskuplji deo posla (`oceni()`) izvrsava van brava, pristup generatoru slucajnih brojeva (`lock_rng`) i evidenciji duplikata (`lock_stanje`) zahteva medjusobno iskljucivanje, dok Python-ov GIL dodatno ogranicava cisto Python izracunavanje van `numpy` rutina.

### Analiza kvaliteta resenja
Visenitna verzija `P2` ostvarila je znacajno veci prosecni hipervolumen od `P1` (**`0.2981`** naspram **`0.2168`**, poboljsanje od $+37.5\%$). Iako obe verzije koriste isto pocetno seme i budzet $B = 4000$, konkurentno izvrsavanje 4 niti menja redosled poziva generatora slucajnih brojeva i redosled ubacivanja kandidata u populaciju. Na semenima `42` i `100` to je omogucilo verziji `P2` da pronadje izuzetno kvalitetne sekvence (npr. `TEVYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` sa ocenama `(7.1800, 2.8700, 6.2300)`), koje dominiraju veci broj osrednjih resenja i zato daju kompaktan front (prosecna velicina `2.0`) sa znatno vecim hipervolumenom.

---

## 3. Poredjenje visenitne i viseprocesne verzije: P2 (`1x4`) vs P3 (`4x1`)

### Analiza brzine izvrsavanja
Viseprocesna konfiguracija `P3` (`4x1`) zavrsava rad za **`5.07s`**, sto je za `1.98s` brze od visenitne verzije `P2` (`7.05s`) i daje ubrzanje od **$4.07\times$** u odnosu na `P1`. Razlozi za bolju skalabilnost procesa u odnosu na niti su:
1. **Potpuno zaobilazenje GIL-a i brava:** Svaki proces ima sopstveni Python interpreter, sopstveni generator slucajnih brojeva i sopstvenu evidenciju, pa nema nikakve kontencije oko brava.
2. **Paralelna inicijalizacija i manji broj globalnih barijera:** Svaki proces inicijalizuje svoju pocetnu populaciju paralelno i izvrsava samo `48` lokalnih iteracija (za svoj deo budzeta $B/4 = 1000$), umesto `198` sinhronizacionih barijera u `P2`.
3. **Manji trosak kvadratnog Pareto rangiranja:** Posto algoritam podele na Pareto slojeve ima slozenost $O(n^2)$, rangiranje manjih lokalnih skupova kroz `48` iteracija u svakom procesu zahteva manje ukupnog procesorskog vremena od `198` rangiranja u `P1`, sto objasnjava blago nadlinearno ubrzanje ($4.07\times$).

### Analiza kvaliteta resenja
U pogledu hipervolumena, `P2` nadmasuje `P3` (`0.2981` naspram `0.2272`). Glavni uzrok lezi u dubini evolucije pri fiksnom ukupnom budzetu $B = 4000$: dok `P2` sve evaluacije ulaze u jednu jedinstvenu populaciju kroz **198 generacija**, `P3` deli budzet na cetiri izolovana ostrva od po $1000$ evaluacija, sto daje samo **48 generacija** po procesu. Kada svi procesi imaju istu umerenu stopu mutacije ($\lambda = 2.0$), `48` generacija nije dovoljno da sva ostrva duboko istraze prostor pretrage, iako razmena po prstenu uspeva da prenese prosecno `1.7` tudjih tacaka u konacnu globalnu arhivu.

---

## 4. Uticaj razlicitih stopa mutacije: P3 (iste $\lambda$) vs P4 (razlicite $\lambda$)

Uvodjenjem razlicitih stopa mutacije u `P4` ($\lambda = [0.707, 1.414, 2.828, 5.657]$ umesto $[2.0, 2.0, 2.0, 2.0]$ u `P3`), kvalitet resenja primetno raste po svim kriterijumima:
* **Hipervolumen ($HV_{3D}$)** raste sa **`0.2272`** na **`0.2590`** ($+14.0\%$).
* **Prosecna velicina arhive** raste sa **`2.3`** na **`3.7`** nedominiranih resenja.
* **Broj tacaka iz drugog procesa u konacnoj arhivi** udvostrucuje se sa **`1.7`** na **`3.3`** (skoro $90\%$ svih tacaka u konacnom frontu `P4` prosle su kroz medjuprocesnu migraciju).
* **Broj poslatih i primljenih kandidata** raste sa `55 / 20` na `106 / 38`.

Ovi rezultati potvrdjuju efekat specijalizacije procesa:
* Procesi sa malim vrednostima $\lambda$ ($\lambda_0 = 0.707$, $\lambda_1 = 1.414$) vrse **finu lokalnu eksploataciju** (1–2 izmene po mutaciji) i precizno usavrsavaju dobre sekvence koje prime od suseda.
* Procesi sa velikim vrednostima $\lambda$ ($\lambda_2 = 2.828$, $\lambda_3 = 5.657$) vrse **siroko istrazivanje** prostora, lakse izlaze iz lokalnih optimuma i kontinuirano snabdevaju prsten novim nedominiranim kandidatima (sto se vidi i po vecem broju uspesno primljenih migranta kod procesa `2` i `3` u `rezultati.md`).

---

## 5. Uticaj komunikacione topologije: P4 (`prsten`) vs P5 (`zvezda`)

Poredjenjem topologija `prsten` (`P4`) i `zvezda` (`P5`) pri istim stopama mutacije i periodu razmene ($E = 5$), uocava se jasna razlika u dinamici sirenja kandidata:

1. **Obim komunikacije i velicina arhive:** U topologiji `zvezda` centralni proces `0` salje svojih $K$ najboljih kandidata svim trima perifernim procesima istovremeno (npr. na semenu `100` proces `0` je poslao `135` kandidata, dok su ostali slali po `42`–`49`). Zbog toga `P5` ima znatno veci ukupni promet poruka (`173 / 45` naspram `106 / 38` u `P4`), najvecu prosecnu konacnu arhivu od svih eksperimenata (**`8.0`**) i najveci broj migriranih tacaka u konacnom frontu (**`5.7`**).
2. **Uticaj na hipervolumen ($HV_{3D}$):** Uprkos vecoj arhivi, `P5` ostvaruje nizi prosecni hipervolumen od `P4` (**`0.2377`** naspram **`0.2590`**). Razlog je strukturna asimetrija zvezde: centralni cvor (proces `0`) ima najkonzervativniju stopu mutacije ($\lambda_0 = 0.707$) i istovremeno je jedini cvor koji direktno emituje resenja ka svim listovima. Time centralni proces brzo namece svoj lokalni front celom sistemu, smanjujuci raznovrsnost medju procesima (na semenu `100`, `P5` generise `13` medjusobno veoma slicnih varijanti u uskom opsegu ocena sa $HV_{3D} = 0.2023$). Nasuprot tome, usmereni `prsten` (`P4`) postepeno prenosi resenja kroz razlicite rezime $\lambda$, cime duze cuva nezavisnost lokalnih populacija i postize bolju pokrivenost Pareto fronta.

---

## 6. Uticaj ucestalosti razmene: P4 ($E = 5$) vs P6 ($E = 1$)

Smanjenjem perioda razmene sa svakih 5 iteracija (`P4`) na svaku iteraciju (`P6`) u topologiji prstena sa razlicitim $\lambda$:

* **Komunikacioni trosak i vreme:** Broj poslatih kandidata povecava se $6.5$ puta (sa `106` na `690`), a broj prihvacenih jedinstvenih kandidata se udvostrucuje (sa `38` na `76`). Medjutim, ukupno vreme izvrsavanja povecava se za svega **`0.02s`** (`5.17s` u `P4` naspram `5.19s` u `P6`, tj. samo `0.43ms` po iteraciji). Razlog minimalnog rezijskog troska je upotreba neblokirajucih redova (`multiprocessing.Queue` sa `get_nowait()`) i mala velicina poruka ($K \le 6$ sekvenci).
* **Kvalitet konacnog fronta:** Cesca razmena donosi najbolji hipervolumen medju svim viseprocesnim konfiguracijama (**`0.2736`** naspram `0.2590` u `P4`), vecu konacnu arhivu (**`5.3`**) i **`5.3`** migriranih tacaka u konacnom frontu (svaka tacka u konacnoj arhivi kroz sva tri semena potekla je iz medjuprocesne razmene). Posto svaki proces ima ograniceno vreme trajanja od samo `48` iteracija, razmena u svakoj iteraciji (`E = 1`) omogucava da nova resenja otkrivena od strane istrazivackih procesa ($\lambda = 2.828, 5.657$) bez odlaganja stignu do procesa zaduzenih za lokalnu optimizaciju ($\lambda = 0.707, 1.414$).

---

## 7. Zakljucak

1. **Skalabilnost i brzina:** Viseprocesna arhitektura (`P3`–`P6`) u potpunosti zaobilazi ogranicenja Python GIL-a i ostvaruje gotovo idealno linearno ubrzanje od **$\approx 4.0\times$** na 4 procesa (`5.07s`–`5.19s` u odnosu na `20.65s` za `P1`), nadmasujuci visenitnu verziju `P2` (`7.05s`, ubrzanje $2.93\times$) za oko $28\%$.
2. **Kompromis izmedju brzine i kvaliteta resenja:**
   * Najbolji ukupni kompromis izmedju brzine i kvaliteta medju viseprocesnim konfiguracijama daje **P6** (`4x1`, `prsten`, razlicite $\lambda$, $E = 1$), sa vremenom izvrsavanja od **`5.19s`** i hipervolumenom **`0.2736`**.
   * Najvisi pojedinacni hipervolumen ostvarila je visenitna verzija **P2** (**`0.2981`**, vreme **`7.05s`**), jer pri malom budzetu od $B = 4000$ objedinjena populacija prolazi kroz $4\times$ vise generacija (`198` naspram `48` po procesu). Pri vecem ukupnom budzetu evaluacija, viseprocesna konfiguracija `P6` bi imala dovoljno generacija po ostrvu da zadrzi $4\times$ prednost u brzini uz dalji rast hipervolumena.
3. **Kljucni faktori dizajna ostrvskog modela:** Kombinacija **razlicitih stopa mutacije** (balans eksploatacije i eksploracije), **usmerenog prstena** (sprecavanje prerane konvergencije ka jednom centralnom cvoru) i **ceste razmene elita ($E = 1$)** pokazala se kao najefikasnija strategija za distribuiranu višekriterijumsku optimizaciju.