# Rezultati pokretanja P1–P6

## Zajednički ulazni parametri

- **Početna sekvenca (`START`):** `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN` (dužina 32)
- **Semena (`Seme`):** `[1, 42, 100]`
- **Ukupan budžet (`B`):** `4000` | **Populacija (`N`):** `50` | **Početne mutacije (`k`):** `4`
- **Kandidata po iteraciji (`M`):** `20` | **Prag neuspeha (`G`):** `100` | **Veličina razmene (`K`):** `6`

## Zbirna tabela rezultata (prosek kroz sva tri semena)

| Oznaka pokretanja | Vreme (s) | Prosečna iteracija | Broj evaluacija | Veličina arhive | Hipervolumen (HV3D) | Tačke iz drugog proc. | Poslato / Primljeno (prosek) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| P1 (1x1, sekvencijalno) | 20.48s | 103.44ms | 4000 | 5.3 | 0.2168 | 0.0 | 0 / 0 |
| P2 (1x4, višenitno) | 7.02s | 35.44ms | 4000 | 2.0 | 0.2981 | 0.0 | 0 / 0 |
| P3 (4x1, prsten, iste lam, E=5) | 5.08s | 105.84ms | 4000 | 2.3 | 0.2272 | 1.7 | 55 / 21 |
| P4 (4x1, prsten, različite lam, E=5) | 5.09s | 106.05ms | 4000 | 5.0 | 0.2336 | 3.7 | 110 / 42 |
| P5 (4x1, zvezda, različite lam, E=5) | 5.06s | 105.41ms | 4000 | 5.0 | 0.2897 | 3.7 | 188 / 57 |
| P6 (4x1, prsten, različite lam, E=1) | 5.07s | 105.62ms | 4000 | 4.3 | 0.3035 | 4.0 | 639 / 64 |

---

## Pojedinačni rezultati po pokretanjima i semenima

## P1 (1x1, sekvencijalno)

- **Specifični parametri:** `T=1, P=1, lam=2.0`

### Seme `1`
- **Ukupno vreme:** `20.14 s` | **Iteracija:** `198` (`101.72 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `2` | **HV3D:** `0.2394`
- **Rasponi ocena (Z | V | I):** `[4.50-4.59] | [2.08-9.00] | [3.00-4.06]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVGGFNCYHPLSSYGFQPTY` -> `(4.5900, 2.0800, 4.0600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `20.32 s` | **Iteracija:** `198` (`102.63 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `20.98 s` | **Iteracija:** `198` (`105.97 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `13` | **HV3D:** `0.1909`
- **Rasponi ocena (Z | V | I):** `[1.79-5.96] | [2.46-5.50] | [1.50-5.18]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVTGFNCYHPLQSYGFQPTY` -> `(5.9600, 2.4600, 5.1800)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVTGFNCYYPLQSYGFQPTY` -> `(2.6200, 2.9100, 2.6100)`
  - `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTY` -> `(2.5000, 5.5000, 1.5000)`
  - `TEIYQAGSTPCNGVEGFNCYNPLQSYGFQPTY` -> `(2.3700, 3.3000, 2.0000)`
  - `TEIYQAGSTPCNGVEGFNCYQPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTH` -> `(2.1400, 4.4800, 1.5900)`
  - `TEIYQAGSTPCNGVQGFNCYFPLQSYGFQPTY` -> `(2.1000, 4.7200, 1.8500)`
  - `TEIYQAGSTPCNGVRGFNCYYPLQSYGFQPTY` -> `(2.0500, 3.5800, 2.8600)`
  - `TEVYQAGSTPCNGVQGFNCYFPLQSYGFQPTY` -> `(1.9900, 4.4900, 1.8800)`
  - `TEIYQAGSTPCNGVGGFNCYFPLQSYGFQPTY` -> `(1.8600, 3.6000, 2.1200)`
  - `TEIYQAGSTPCNGVTGFNCYFPLQSYGFQPTY` -> `(1.8300, 4.0000, 2.1800)`
  - `TEIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.7900, 4.4100, 3.3900)`

## P2 (1x4, višenitno)

- **Specifični parametri:** `T=4, P=1, lam=2.0`

### Seme `1`
- **Ukupno vreme:** `7.02 s` | **Iteracija:** `198` (`35.43 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `7.00 s` | **Iteracija:** `198` (`35.35 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `2` | **HV3D:** `0.3088`
- **Rasponi ocena (Z | V | I):** `[4.50-6.29] | [2.54-9.00] | [3.00-5.46]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTF` -> `(6.2900, 2.5400, 5.4600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `7.04 s` | **Iteracija:** `198` (`35.54 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.3654`
- **Rasponi ocena (Z | V | I):** `[1.79-7.18] | [2.87-9.00] | [3.00-6.23]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEVYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.1800, 2.8700, 6.2300)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.7900, 4.4100, 3.3900)`

## P3 (4x1, prsten, iste lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[2.0]*4, K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.12 s` | **Iteracija:** `48.0` (`106.71 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `47`, primljeno `17`, tačaka iz drugog procesa u konačnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`8`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`3`, tuđih u lokalnoj arhivi=`0`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`12`, primljeno=`2`, tuđih u lokalnoj arhivi=`1`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `5.13 s` | **Iteracija:** `48.0` (`106.80 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `5` | **HV3D:** `0.2417`
- **Rasponi ocena (Z | V | I):** `[2.00-4.50] | [1.56-9.00] | [3.00-4.00]`
- **Razmena ukupno:** poslato `80`, primljeno `34`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`10`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`9`, tuđih u lokalnoj arhivi=`3`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`9`, tuđih u lokalnoj arhivi=`2`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`6`, tuđih u lokalnoj arhivi=`1`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `REIYQAGSTPCNGVKGVNCYHPLQSYGFQPTF` -> `(3.8600, 1.5600, 3.7000)`
  - `TEIYQAGSTPCNGVRGFNCYHPLQSYGFQPTH` -> `(3.6600, 2.1400, 3.3500)`
  - `TEIYQAGSTPCNGVRGVNCYHPLQSYGFQPTF` -> `(3.6400, 1.6700, 3.4300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `4.99 s` | **Iteracija:** `48.0` (`104.00 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `39`, primljeno `11`, tačaka iz drugog procesa u konačnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`11`, primljeno=`1`, tuđih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`3`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`3`, tuđih u lokalnoj arhivi=`1`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

## P4 (4x1, prsten, različite lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.10 s` | **Iteracija:** `48.0` (`106.28 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.2496`
- **Rasponi ocena (Z | V | I):** `[1.79-4.66] | [2.80-9.00] | [3.00-4.21]`
- **Razmena ukupno:** poslato `81`, primljeno `37`, tačaka iz drugog procesa u konačnoj arhivi `2`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`18`, primljeno=`9`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`18`, primljeno=`9`, tuđih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`23`, primljeno=`9`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`22`, primljeno=`10`, tuđih u lokalnoj arhivi=`2`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYYPLQSYGFQPTY` -> `(1.7900, 4.2000, 3.2800)`

### Seme `42`
- **Ukupno vreme:** `5.08 s` | **Iteracija:** `48.0` (`105.80 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.2642`
- **Rasponi ocena (Z | V | I):** `[2.00-5.01] | [2.69-9.00] | [3.00-4.34]`
- **Razmena ukupno:** poslato `76`, primljeno `25`, tačaka iz drugog procesa u konačnoj arhivi `2`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`7`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`7`, tuđih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`18`, primljeno=`6`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`5`, tuđih u lokalnoj arhivi=`3`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.09 s` | **Iteracija:** `48.0` (`106.05 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `9` | **HV3D:** `0.1871`
- **Rasponi ocena (Z | V | I):** `[2.00-5.70] | [2.37-5.50] | [1.50-4.97]`
- **Razmena ukupno:** poslato `173`, primljeno `63`, tačaka iz drugog procesa u konačnoj arhivi `7`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`43`, primljeno=`12`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`49`, primljeno=`13`, tuđih u lokalnoj arhivi=`4`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`41`, primljeno=`21`, tuđih u lokalnoj arhivi=`7`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`40`, primljeno=`17`, tuđih u lokalnoj arhivi=`7`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVGGFNCYHPLQSYGFQPTY` -> `(5.7000, 2.3700, 4.9700)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTY` -> `(2.5000, 5.5000, 1.5000)`
  - `TEIYQAGSTPCNGVEGFNCYRPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQAGSTPCNGVEGFNCYQPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQADSKPCNGVEGFNCYFPLQSYGFNPTN` -> `(2.1800, 4.4800, 1.5300)`
  - `TEIYQAGSTPCNGVAGFNCYFPLQSYGFQPTY` -> `(2.1200, 3.8800, 2.3800)`
  - `TEIYQAGSTPCNGVRGFNCYYPLQSYGFQPTY` -> `(2.0500, 3.5800, 2.8600)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

## P5 (4x1, zvezda, različite lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=zvezda, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.02 s` | **Iteracija:** `48.0` (`104.67 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.3418`
- **Rasponi ocena (Z | V | I):** `[2.00-7.50] | [3.00-7.63] | [2.53-6.50]`
- **Razmena ukupno:** poslato `197`, primljeno `71`, tačaka iz drugog procesa u konačnoj arhivi `2`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`105`, primljeno=`19`, tuđih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`35`, primljeno=`15`, tuđih u lokalnoj arhivi=`5`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`26`, primljeno=`17`, tuđih u lokalnoj arhivi=`6`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`31`, primljeno=`20`, tuđih u lokalnoj arhivi=`6`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.5000, 3.0000, 6.5000)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.07 s` | **Iteracija:** `48.0` (`105.71 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `4` | **HV3D:** `0.2466`
- **Rasponi ocena (Z | V | I):** `[3.98-4.75] | [2.18-9.00] | [3.00-4.21]`
- **Razmena ukupno:** poslato `104`, primljeno `38`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`51`, primljeno=`11`, tuđih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`8`, tuđih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`13`, primljeno=`9`, tuđih u lokalnoj arhivi=`3`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`10`, tuđih u lokalnoj arhivi=`3`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVLGFNCYHPLQSFGFQPTY` -> `(4.7500, 2.1800, 4.2100)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTF` -> `(4.0200, 2.4600, 3.7900)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTF` -> `(3.9800, 2.5400, 3.4700)`

### Seme `100`
- **Ukupno vreme:** `5.08 s` | **Iteracija:** `48.0` (`105.84 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `8` | **HV3D:** `0.2806`
- **Rasponi ocena (Z | V | I):** `[1.64-7.50] | [3.00-5.50] | [1.50-6.50]`
- **Razmena ukupno:** poslato `264`, primljeno `62`, tačaka iz drugog procesa u konačnoj arhivi `6`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`132`, primljeno=`16`, tuđih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`48`, primljeno=`12`, tuđih u lokalnoj arhivi=`3`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`42`, primljeno=`17`, tuđih u lokalnoj arhivi=`4`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`42`, primljeno=`17`, tuđih u lokalnoj arhivi=`5`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.5000, 3.0000, 6.5000)`
  - `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTY` -> `(2.5000, 5.5000, 1.5000)`
  - `TEIYQAGSKPCEGVEGFNCYHPLQSYGFQPTN` -> `(2.2100, 4.0500, 1.6200)`
  - `TEIYQAGSTPCNGVEGFNCYRPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQAGSTPCNGVAGFNCYFPLQSYGFQPTY` -> `(2.1200, 3.8800, 2.3800)`
  - `TEIYQAGSHPCNGVEGFNCYFPLQSYGFQPTN` -> `(2.1100, 4.7000, 1.5200)`
  - `TEIYQAGSTPCNGVEGFNCYYPIQSYGFQPTY` -> `(2.0400, 4.1200, 1.5300)`
  - `TEIYQAGDTPCNGVKGFNCYFPLQSYGFQPTY` -> `(1.6400, 3.9000, 2.8800)`

## P6 (4x1, prsten, različite lam, E=1)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=1`

### Seme `1`
- **Ukupno vreme:** `5.05 s` | **Iteracija:** `48.0` (`105.27 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.3418`
- **Rasponi ocena (Z | V | I):** `[2.00-7.50] | [3.00-7.63] | [2.53-6.50]`
- **Razmena ukupno:** poslato `670`, primljeno `69`, tačaka iz drugog procesa u konačnoj arhivi `2`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`170`, primljeno=`12`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`161`, primljeno=`19`, tuđih u lokalnoj arhivi=`3`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`171`, primljeno=`16`, tuđih u lokalnoj arhivi=`3`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`168`, primljeno=`22`, tuđih u lokalnoj arhivi=`2`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.5000, 3.0000, 6.5000)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.08 s` | **Iteracija:** `48.0` (`105.86 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `4` | **HV3D:** `0.2403`
- **Rasponi ocena (Z | V | I):** `[2.00-4.50] | [1.55-9.00] | [3.00-4.00]`
- **Razmena ukupno:** poslato `369`, primljeno `34`, tačaka iz drugog procesa u konačnoj arhivi `4`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`88`, primljeno=`7`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`97`, primljeno=`7`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`90`, primljeno=`12`, tuđih u lokalnoj arhivi=`4`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`94`, primljeno=`8`, tuđih u lokalnoj arhivi=`4`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `SEIYQAGSTPCNGVRGFNCYHPLRSYGFQPTY` -> `(3.7000, 1.9500, 3.4200)`
  - `TEIYQAGSTPCNGVPGENCYHPLQSYGFQPTY` -> `(3.6900, 1.5500, 3.4600)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.07 s` | **Iteracija:** `48.0` (`105.73 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `6` | **HV3D:** `0.3284`
- **Rasponi ocena (Z | V | I):** `[2.00-6.27] | [1.33-9.00] | [3.00-6.15]`
- **Razmena ukupno:** poslato `878`, primljeno `90`, tačaka iz drugog procesa u konačnoj arhivi `6`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`216`, primljeno=`17`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`225`, primljeno=`18`, tuđih u lokalnoj arhivi=`4`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`220`, primljeno=`28`, tuđih u lokalnoj arhivi=`6`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`217`, primljeno=`27`, tuđih u lokalnoj arhivi=`6`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `SEIYQAGSTPCNGVRGPNCYHPLQSYGFQPTY` -> `(6.1900, 1.3300, 6.1500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTY` -> `(4.9900, 2.6300, 4.5900)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`
