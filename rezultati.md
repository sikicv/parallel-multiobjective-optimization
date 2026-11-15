# Rezultati pokretanja P1–P6

## Zajednički ulazni parametri

- **Početna sekvenca (`START`):** `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN` (dužina 32)
- **Semena (`Seme`):** `[1, 42, 100]`
- **Ukupan budžet (`B`):** `4000` | **Populacija (`N`):** `50` | **Početne mutacije (`k`):** `4`
- **Kandidata po iteraciji (`M`):** `20` | **Prag neuspeha (`G`):** `100` | **Veličina razmene (`K`):** `6`

## Zbirna tabela rezultata (prosek kroz sva tri semena)

| Oznaka pokretanja | Vreme (s) | Prosečna iteracija | Broj evaluacija | Veličina arhive | Hipervolumen (HV3D) | Tačke iz drugog proc. | Poslato / Primljeno (prosek) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| P1 (1x1, sekvencijalno) | 20.61s | 104.11ms | 4000 | 5.3 | 0.2168 | 0.0 | 0 / 0 |
| P2 (1x4, višenitno) | 6.99s | 35.30ms | 4000 | 2.0 | 0.2981 | 0.0 | 0 / 0 |
| P3 (4x1, prsten, iste lam, E=5) | 5.02s | 104.52ms | 4000 | 1.7 | 0.2215 | 1.7 | 48 / 18 |
| P4 (4x1, prsten, različite lam, E=5) | 5.10s | 106.35ms | 4000 | 4.7 | 0.2464 | 3.7 | 108 / 36 |
| P5 (4x1, zvezda, različite lam, E=5) | 5.09s | 106.12ms | 4000 | 6.0 | 0.2443 | 5.0 | 184 / 58 |
| P6 (4x1, prsten, različite lam, E=1) | 5.15s | 107.25ms | 4000 | 4.3 | 0.2462 | 4.0 | 606 / 47 |

---

## Pojedinačni rezultati po pokretanjima i semenima

## P1 (1x1, sekvencijalno)

- **Specifični parametri:** `T=1, P=1, lam=2.0`

### Seme `1`
- **Ukupno vreme:** `20.51 s` | **Iteracija:** `198` (`103.59 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `2` | **HV3D:** `0.2394`
- **Rasponi ocena (Z | V | I):** `[4.50-4.59] | [2.08-9.00] | [3.00-4.06]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVGGFNCYHPLSSYGFQPTY` -> `(4.5900, 2.0800, 4.0600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `20.41 s` | **Iteracija:** `198` (`103.10 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `20.92 s` | **Iteracija:** `198` (`105.63 ms/iter`)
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
- **Ukupno vreme:** `6.97 s` | **Iteracija:** `198` (`35.18 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `6.95 s` | **Iteracija:** `198` (`35.08 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `2` | **HV3D:** `0.3088`
- **Rasponi ocena (Z | V | I):** `[4.50-6.29] | [2.54-9.00] | [3.00-5.46]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTF` -> `(6.2900, 2.5400, 5.4600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `7.06 s` | **Iteracija:** `198` (`35.65 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.3654`
- **Rasponi ocena (Z | V | I):** `[1.79-7.18] | [2.87-9.00] | [3.00-6.23]`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEVYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.1800, 2.8700, 6.2300)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.7900, 4.4100, 3.3900)`

## P3 (4x1, prsten, iste lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[2.0]*4, K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `4.99 s` | **Iteracija:** `48.0` (`104.02 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `45`, primljeno `18`, tačaka iz drugog procesa u konačnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`10`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`2`, tuđih u lokalnoj arhivi=`0`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`2`, tuđih u lokalnoj arhivi=`1`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `5.00 s` | **Iteracija:** `48.0` (`104.23 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.2244`
- **Rasponi ocena (Z | V | I):** `[1.72-4.50] | [2.25-9.00] | [3.00-3.23]`
- **Razmena ukupno:** poslato `60`, primljeno `27`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`12`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`15`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`14`, primljeno=`5`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`6`, tuđih u lokalnoj arhivi=`1`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYHPMQSYGFQPTF` -> `(3.3500, 2.2500, 3.2100)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTF` -> `(1.7200, 4.2200, 3.2300)`

### Seme `100`
- **Ukupno vreme:** `5.05 s` | **Iteracija:** `48.0` (`105.30 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `38`, primljeno `8`, tačaka iz drugog procesa u konačnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`11`, primljeno=`1`, tuđih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`2`, tuđih u lokalnoj arhivi=`0`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`1`, tuđih u lokalnoj arhivi=`0`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

## P4 (4x1, prsten, različite lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.13 s` | **Iteracija:** `48.0` (`106.79 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `5` | **HV3D:** `0.2118`
- **Rasponi ocena (Z | V | I):** `[1.79-4.99] | [2.63-7.63] | [2.53-4.59]`
- **Razmena ukupno:** poslato `74`, primljeno `30`, tačaka iz drugog procesa u konačnoj arhivi `4`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`8`, tuđih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`15`, primljeno=`10`, tuđih u lokalnoj arhivi=`4`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`4`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`8`, tuđih u lokalnoj arhivi=`2`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTY` -> `(4.9900, 2.6300, 4.5900)`
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVLGFNCYYPLQSYGFQPTY` -> `(2.4800, 2.9400, 2.6200)`
  - `TEIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.7900, 4.4100, 3.3900)`

### Seme `42`
- **Ukupno vreme:** `5.14 s` | **Iteracija:** `48.0` (`107.02 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `4` | **HV3D:** `0.2712`
- **Rasponi ocena (Z | V | I):** `[2.00-5.19] | [2.18-9.00] | [3.00-4.54]`
- **Razmena ukupno:** poslato `77`, primljeno `27`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`8`, tuđih u lokalnoj arhivi=`4`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`7`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`6`, tuđih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`22`, primljeno=`6`, tuđih u lokalnoj arhivi=`3`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHTLQSYGFQPTY` -> `(5.1900, 2.1800, 4.5400)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.05 s` | **Iteracija:** `48.0` (`105.23 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `5` | **HV3D:** `0.2563`
- **Rasponi ocena (Z | V | I):** `[3.77-6.30] | [2.53-7.63] | [2.53-5.46]`
- **Razmena ukupno:** poslato `172`, primljeno `51`, tačaka iz drugog procesa u konačnoj arhivi `4`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`40`, primljeno=`8`, tuđih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`50`, primljeno=`12`, tuđih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`42`, primljeno=`18`, tuđih u lokalnoj arhivi=`10`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`40`, primljeno=`13`, tuđih u lokalnoj arhivi=`9`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQVYGFQPTY` -> `(6.3000, 2.5300, 5.4600)`
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`

## P5 (4x1, zvezda, različite lam, E=5)

- **Specifični parametri:** `T=1, P=4, topologija=zvezda, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `4.96 s` | **Iteracija:** `48.0` (`103.42 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `8` | **HV3D:** `0.2558`
- **Rasponi ocena (Z | V | I):** `[2.00-6.02] | [2.20-7.63] | [2.53-5.40]`
- **Razmena ukupno:** poslato `215`, primljeno `71`, tačaka iz drugog procesa u konačnoj arhivi `7`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`111`, primljeno=`15`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`37`, primljeno=`16`, tuđih u lokalnoj arhivi=`5`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`34`, primljeno=`19`, tuđih u lokalnoj arhivi=`7`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`33`, primljeno=`21`, tuđih u lokalnoj arhivi=`7`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGINCYHPLQSYGFQPTY` -> `(6.0200, 2.2000, 5.4000)`
  - `TEIYQAGSTPCNGVIGFNCYHPLQSYGFQPTY` -> `(5.9700, 2.4500, 5.1900)`
  - `TEIYQAGSTPCNGVLGFNCYHPLQSYGFQPTY` -> `(5.9600, 2.4600, 5.1900)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVVGFNCYYPLQSYGFQPTY` -> `(2.6400, 2.9000, 2.6300)`
  - `TEIYQAGSTPCNGVKGFNCYNPLQSYGFQPTY` -> `(2.2400, 3.1300, 2.8300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.11 s` | **Iteracija:** `48.0` (`106.48 ms/iter`)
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
- **Ukupno vreme:** `5.21 s` | **Iteracija:** `48.0` (`108.46 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `6` | **HV3D:** `0.2305`
- **Rasponi ocena (Z | V | I):** `[1.67-6.27] | [2.54-6.85] | [2.24-5.45]`
- **Razmena ukupno:** poslato `233`, primljeno `66`, tačaka iz drugog procesa u konačnoj arhivi `5`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`114`, primljeno=`15`, tuđih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`44`, primljeno=`16`, tuđih u lokalnoj arhivi=`4`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`39`, primljeno=`17`, tuđih u lokalnoj arhivi=`5`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`36`, primljeno=`18`, tuđih u lokalnoj arhivi=`5`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSEPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.2900, 6.8500, 2.2400)`
  - `TEIYQAGSTPCNGVVGFNCYYPLQSYGFQPTY` -> `(2.6400, 2.9000, 2.6300)`
  - `TEIYQAGSTPCNGVMGFNCYFPLQSYGFQPTY` -> `(1.7800, 3.9500, 2.4600)`
  - `TQIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.6700, 3.9000, 2.7900)`

## P6 (4x1, prsten, različite lam, E=1)

- **Specifični parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=1`

### Seme `1`
- **Ukupno vreme:** `5.16 s` | **Iteracija:** `48.0` (`107.42 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `6` | **HV3D:** `0.2561`
- **Rasponi ocena (Z | V | I):** `[2.00-6.57] | [2.65-6.85] | [2.22-5.70]`
- **Razmena ukupno:** poslato `790`, primljeno `49`, tačaka iz drugog procesa u konačnoj arhivi `6`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`200`, primljeno=`10`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`199`, primljeno=`11`, tuđih u lokalnoj arhivi=`5`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`201`, primljeno=`13`, tuđih u lokalnoj arhivi=`6`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`190`, primljeno=`15`, tuđih u lokalnoj arhivi=`5`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVSGFNCYHPLQSYGFQPTY` -> `(6.5700, 2.6500, 5.7000)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSHGFQPTN` -> `(3.3000, 6.6800, 2.2200)`
  - `TEIYQAGSEPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.2900, 6.8500, 2.2400)`
  - `TEIYQAGSTPCNGVRGFNCYDPLQSYGFQPTY` -> `(2.2500, 2.6800, 2.5200)`
  - `TEIYQAGSTPCNGVKGFNCYNPLQSYGFQPTY` -> `(2.2400, 3.1300, 2.8300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.15 s` | **Iteracija:** `48.0` (`107.37 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `3` | **HV3D:** `0.2284`
- **Rasponi ocena (Z | V | I):** `[3.46-4.50] | [2.22-9.00] | [3.00-3.53]`
- **Razmena ukupno:** poslato `280`, primljeno `26`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`68`, primljeno=`6`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`74`, primljeno=`6`, tuđih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`66`, primljeno=`9`, tuđih u lokalnoj arhivi=`3`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`72`, primljeno=`5`, tuđih u lokalnoj arhivi=`3`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVQGFNCYHPLQNYGFQPTY` -> `(3.9400, 2.2200, 3.5300)`
  - `TEIYQAGSTPCNGVQGFNCYHPLQSYGFQPTH` -> `(3.4600, 2.2400, 3.1000)`

### Seme `100`
- **Ukupno vreme:** `5.13 s` | **Iteracija:** `48.0` (`106.97 ms/iter`)
- **Evaluacije:** `4000` | **Veličina arhive:** `4` | **HV3D:** `0.2541`
- **Rasponi ocena (Z | V | I):** `[2.46-6.27] | [2.54-7.63] | [2.53-5.45]`
- **Razmena ukupno:** poslato `749`, primljeno `67`, tačaka iz drugog procesa u konačnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`198`, primljeno=`13`, tuđih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`188`, primljeno=`11`, tuđih u lokalnoj arhivi=`0`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`183`, primljeno=`22`, tuđih u lokalnoj arhivi=`3`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`180`, primljeno=`21`, tuđih u lokalnoj arhivi=`3`
- **Konačna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVMGFNCYYPLQSYGFQPTY` -> `(2.4600, 2.9600, 2.6100)`
