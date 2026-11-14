# Rezultati pokretanja P1-P6

## Zajednicki ulazni parametri

- **Pocetna sekvenca (`START`):** `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN` (duzina 32)
- **Semena (`Seme`):** `[1, 42, 100]`
- **Ukupan budzet (`B`):** `4000` | **Populacija (`N`):** `50` | **Pocetne mutacije (`k`):** `4`
- **Kandidata po iteraciji (`M`):** `20` | **Prag neuspeha (`G`):** `100` | **Velicina razmene (`K`):** `6`

## Zbirna tabela rezultata (prosek kroz sva tri semena)

| Oznaka pokretanja | Vreme (s) | Prosecna iteracija | Broj evaluacija | Velicina arhive | Hipervolumen (HV3D) | Tacke iz drugog proc. | Poslato / Primljeno (prosek) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| P1 (1x1, sekvencijalno) | 20.65s | 104.29ms | 4000 | 5.3 | 0.2168 | 0.0 | 0 / 0 |
| P2 (1x4, visenitno) | 7.05s | 35.63ms | 4000 | 2.0 | 0.2981 | 0.0 | 0 / 0 |
| P3 (4x1, prsten, iste lam, E=5) | 5.07s | 105.61ms | 4000 | 2.3 | 0.2272 | 1.7 | 55 / 20 |
| P4 (4x1, prsten, razlicite lam, E=5) | 5.17s | 107.61ms | 4000 | 3.7 | 0.2590 | 3.3 | 106 / 38 |
| P5 (4x1, zvezda, razlicite lam, E=5) | 5.13s | 106.85ms | 4000 | 8.0 | 0.2377 | 5.7 | 173 / 45 |
| P6 (4x1, prsten, razlicite lam, E=1) | 5.19s | 108.04ms | 4000 | 5.3 | 0.2736 | 5.3 | 690 / 76 |

---

## Pojedinacni rezultati po pokretanjima i semenima

## P1 (1x1, sekvencijalno)

- **Specificni parametri:** `T=1, P=1, lam=2.0`

### Seme `1`
- **Ukupno vreme:** `20.54 s` | **Iteracija:** `198` (`103.75 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `2` | **HV3D:** `0.2394`
- **Rasponi ocena (Z | V | I):** `[4.50-4.59] | [2.08-9.00] | [3.00-4.06]`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVGGFNCYHPLSSYGFQPTY` -> `(4.5900, 2.0800, 4.0600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `20.54 s` | **Iteracija:** `198` (`103.75 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `20.86 s` | **Iteracija:** `198` (`105.38 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `13` | **HV3D:** `0.1909`
- **Rasponi ocena (Z | V | I):** `[1.79-5.96] | [2.46-5.50] | [1.50-5.18]`
- **Konacna arhiva (sekvenca -> ocene):**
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

## P2 (1x4, visenitno)

- **Specificni parametri:** `T=4, P=1, lam=2.0`

### Seme `1`
- **Ukupno vreme:** `6.97 s` | **Iteracija:** `198` (`35.22 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `7.10 s` | **Iteracija:** `198` (`35.88 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `2` | **HV3D:** `0.3088`
- **Rasponi ocena (Z | V | I):** `[4.50-6.29] | [2.54-9.00] | [3.00-5.46]`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTF` -> `(6.2900, 2.5400, 5.4600)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `100`
- **Ukupno vreme:** `7.08 s` | **Iteracija:** `198` (`35.78 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `3` | **HV3D:** `0.3654`
- **Rasponi ocena (Z | V | I):** `[1.79-7.18] | [2.87-9.00] | [3.00-6.23]`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEVYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.1800, 2.8700, 6.2300)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVRGFNCYFPLQSYGFQPTY` -> `(1.7900, 4.4100, 3.3900)`

## P3 (4x1, prsten, iste lam, E=5)

- **Specificni parametri:** `T=1, P=4, topologija=prsten, lam=[2.0]*4, K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `4.95 s` | **Iteracija:** `48.0` (`103.06 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `47`, primljeno `17`, tacaka iz drugog procesa u konacnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`4`, tudjih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`8`, tudjih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`10`, primljeno=`3`, tudjih u lokalnoj arhivi=`0`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`12`, primljeno=`2`, tudjih u lokalnoj arhivi=`1`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `5.13 s` | **Iteracija:** `48.0` (`106.90 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `5` | **HV3D:** `0.2417`
- **Rasponi ocena (Z | V | I):** `[2.00-4.50] | [1.56-9.00] | [3.00-4.00]`
- **Razmena ukupno:** poslato `81`, primljeno `35`, tacaka iz drugog procesa u konacnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`10`, tudjih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`9`, tudjih u lokalnoj arhivi=`3`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`9`, tudjih u lokalnoj arhivi=`2`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`7`, tudjih u lokalnoj arhivi=`1`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `REIYQAGSTPCNGVKGVNCYHPLQSYGFQPTF` -> `(3.8600, 1.5600, 3.7000)`
  - `TEIYQAGSTPCNGVRGFNCYHPLQSYGFQPTH` -> `(3.6600, 2.1400, 3.3500)`
  - `TEIYQAGSTPCNGVRGVNCYHPLQSYGFQPTF` -> `(3.6400, 1.6700, 3.4300)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.13 s` | **Iteracija:** `48.0` (`106.86 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `1` | **HV3D:** `0.2200`
- **Rasponi ocena (Z | V | I):** `[4.50-4.50] | [9.00-9.00] | [3.00-3.00]`
- **Razmena ukupno:** poslato `38`, primljeno `8`, tacaka iz drugog procesa u konacnoj arhivi `1`
- **Statistika po procesu:**
  - Proces `0` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`11`, primljeno=`1`, tudjih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`4`, tudjih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`2`, tudjih u lokalnoj arhivi=`0`
  - Proces `3` (`lam=2.0`): eval=`1000`, iter=`48`, poslato=`9`, primljeno=`1`, tudjih u lokalnoj arhivi=`0`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

## P4 (4x1, prsten, razlicite lam, E=5)

- **Specificni parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.14 s` | **Iteracija:** `48.0` (`106.98 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `2` | **HV3D:** `0.2485`
- **Rasponi ocena (Z | V | I):** `[4.50-4.66] | [2.80-9.00] | [3.00-4.21]`
- **Razmena ukupno:** poslato `68`, primljeno `26`, tacaka iz drugog procesa u konacnoj arhivi `2`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`18`, primljeno=`8`, tudjih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`13`, primljeno=`8`, tudjih u lokalnoj arhivi=`1`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`3`, tudjih u lokalnoj arhivi=`1`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`18`, primljeno=`7`, tudjih u lokalnoj arhivi=`2`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`

### Seme `42`
- **Ukupno vreme:** `5.15 s` | **Iteracija:** `48.0` (`107.27 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `4` | **HV3D:** `0.2723`
- **Rasponi ocena (Z | V | I):** `[2.00-5.19] | [2.18-9.00] | [3.00-4.59]`
- **Razmena ukupno:** poslato `83`, primljeno `37`, tacaka iz drugog procesa u konacnoj arhivi `4`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`16`, primljeno=`11`, tudjih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`23`, primljeno=`7`, tudjih u lokalnoj arhivi=`0`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`10`, tudjih u lokalnoj arhivi=`4`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`23`, primljeno=`9`, tudjih u lokalnoj arhivi=`4`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHQLQSYGFQPTY` -> `(5.1900, 2.1800, 4.5400)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTY` -> `(4.9900, 2.6300, 4.5900)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.21 s` | **Iteracija:** `48.0` (`108.56 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `5` | **HV3D:** `0.2563`
- **Rasponi ocena (Z | V | I):** `[3.77-6.30] | [2.53-7.63] | [2.53-5.46]`
- **Razmena ukupno:** poslato `166`, primljeno `51`, tacaka iz drugog procesa u konacnoj arhivi `4`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`40`, primljeno=`9`, tudjih u lokalnoj arhivi=`0`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`50`, primljeno=`12`, tudjih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`38`, primljeno=`18`, tudjih u lokalnoj arhivi=`4`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`38`, primljeno=`12`, tudjih u lokalnoj arhivi=`4`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQVYGFQPTY` -> `(6.3000, 2.5300, 5.4600)`
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`

## P5 (4x1, zvezda, razlicite lam, E=5)

- **Specificni parametri:** `T=1, P=4, topologija=zvezda, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=5`

### Seme `1`
- **Ukupno vreme:** `5.08 s` | **Iteracija:** `48.0` (`105.78 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `7` | **HV3D:** `0.2643`
- **Rasponi ocena (Z | V | I):** `[2.00-6.27] | [2.54-7.63] | [2.53-5.45]`
- **Razmena ukupno:** poslato `147`, primljeno `36`, tacaka iz drugog procesa u konacnoj arhivi `6`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`78`, primljeno=`10`, tudjih u lokalnoj arhivi=`2`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`24`, primljeno=`6`, tudjih u lokalnoj arhivi=`4`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`24`, primljeno=`10`, tudjih u lokalnoj arhivi=`6`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`21`, primljeno=`10`, tudjih u lokalnoj arhivi=`6`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTY` -> `(4.9900, 2.6300, 4.5900)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVKGFNCYNPLQSYGFQPTY` -> `(2.2400, 3.1300, 2.8300)`
  - `TEIYQAGSTPCNGVKGFNCYEPLQSYGFQPTY` -> `(2.0600, 3.2000, 2.7200)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.14 s` | **Iteracija:** `48.0` (`107.14 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `4` | **HV3D:** `0.2466`
- **Rasponi ocena (Z | V | I):** `[3.98-4.75] | [2.18-9.00] | [3.00-4.21]`
- **Razmena ukupno:** poslato `103`, primljeno `38`, tacaka iz drugog procesa u konacnoj arhivi `3`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`51`, primljeno=`11`, tudjih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`20`, primljeno=`8`, tudjih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`13`, primljeno=`9`, tudjih u lokalnoj arhivi=`3`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`19`, primljeno=`10`, tudjih u lokalnoj arhivi=`3`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVLGFNCYHPLQSFGFQPTY` -> `(4.7500, 2.1800, 4.2100)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTF` -> `(4.0200, 2.4600, 3.7900)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTF` -> `(3.9800, 2.5400, 3.4700)`

### Seme `100`
- **Ukupno vreme:** `5.17 s` | **Iteracija:** `48.0` (`107.64 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `13` | **HV3D:** `0.2023`
- **Rasponi ocena (Z | V | I):** `[1.64-6.27] | [2.54-5.50] | [1.50-5.45]`
- **Razmena ukupno:** poslato `268`, primljeno `61`, tacaka iz drugog procesa u konacnoj arhivi `8`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`135`, primljeno=`14`, tudjih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`49`, primljeno=`13`, tudjih u lokalnoj arhivi=`6`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`42`, primljeno=`17`, tudjih u lokalnoj arhivi=`8`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`42`, primljeno=`17`, tudjih u lokalnoj arhivi=`8`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVVGFNCYHPLQSYGFQPTY` -> `(6.2700, 2.5400, 5.4500)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVAGFNCYYPLQSYGFQPTY` -> `(4.6600, 2.8000, 4.2100)`
  - `TEIYQAGSTPCNGVVGFNCYYPLQSYGFQPTY` -> `(2.6400, 2.9000, 2.6300)`
  - `TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTY` -> `(2.5000, 5.5000, 1.5000)`
  - `TEIYQAGSTPCNGVLGFNCYYPLQSYGFQPTY` -> `(2.4800, 2.9400, 2.6200)`
  - `TEIYQAGSTPCNGVEGFNCYRPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQAGSTPCNGVEGFNCYQPLQSYGFQPTY` -> `(2.1900, 3.3700, 1.8400)`
  - `TEIYQAGSTPCNGVAGFNCYFPLQSYGFQPTY` -> `(2.1200, 3.8800, 2.3800)`
  - `TEIYQAGSHPCNGVEGFNCYFPLQSYGFQPTN` -> `(2.1100, 4.7000, 1.5200)`
  - `TEIYQAGSTPCNGVQGFNCYFPLQSYGFQPTY` -> `(2.1000, 4.7200, 1.8500)`
  - `TEIYQAGATPCNGVRGFNCYYPLQSYGFQPTY` -> `(2.0000, 3.0900, 2.5200)`
  - `TEIYQAGSTPCNGVRGFNCFFPLQSYGFQPTY` -> `(1.6400, 3.7300, 2.6200)`

## P6 (4x1, prsten, razlicite lam, E=1)

- **Specificni parametri:** `T=1, P=4, topologija=prsten, lam=[0.707, 1.414, 2.828, 5.657], K=6, E=1`

### Seme `1`
- **Ukupno vreme:** `5.16 s` | **Iteracija:** `48.0` (`107.60 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `5` | **HV3D:** `0.1751`
- **Rasponi ocena (Z | V | I):** `[2.00-4.39] | [1.50-7.04] | [2.34-4.35]`
- **Razmena ukupno:** poslato `819`, primljeno `89`, tacaka iz drugog procesa u konacnoj arhivi `5`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`203`, primljeno=`15`, tudjih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`202`, primljeno=`20`, tudjih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`209`, primljeno=`25`, tudjih u lokalnoj arhivi=`5`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`205`, primljeno=`29`, tudjih u lokalnoj arhivi=`5`
- **Konacna arhiva (sekvenca -> ocene):**
  - `SEIYQAGSTPCNGVSGPNCYYPLQSYGFQPTY` -> `(4.3900, 1.5000, 4.3500)`
  - `TEIYQAGSTPCNGVSGFNCYNPLQSYGFQPTY` -> `(3.7300, 2.4400, 3.4100)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTD` -> `(3.4900, 7.0400, 2.3400)`
  - `TEIYQAGSTPCNGVRGFNCYNPLQSYGFQPTY` -> `(2.6800, 2.5100, 2.8000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `42`
- **Ukupno vreme:** `5.19 s` | **Iteracija:** `48.0` (`108.13 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `6` | **HV3D:** `0.3040`
- **Rasponi ocena (Z | V | I):** `[2.00-5.79] | [1.36-9.00] | [3.00-5.69]`
- **Razmena ukupno:** poslato `430`, primljeno `48`, tacaka iz drugog procesa u konacnoj arhivi `6`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`100`, primljeno=`11`, tudjih u lokalnoj arhivi=`3`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`114`, primljeno=`9`, tudjih u lokalnoj arhivi=`2`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`105`, primljeno=`16`, tudjih u lokalnoj arhivi=`6`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`111`, primljeno=`12`, tudjih u lokalnoj arhivi=`6`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVGGPNCYHPLQSYGFQPTY` -> `(5.7900, 1.3600, 5.6900)`
  - `TEIYQAGSTPCNGVGGFNCYHPLQSYGFQPTY` -> `(5.7000, 2.3700, 4.9700)`
  - `TEIYQAGSTPCNGVEGFNCYHPLQSYGFQPTY` -> `(5.0100, 2.6900, 4.3400)`
  - `TEIYQAGSTPCNGVKGFNCYHPLQSYGFQPTY` -> `(4.9900, 2.6300, 4.5900)`
  - `TEIYQAGSKPCNGVEGFNCYFPLQSYGFQPTN` -> `(4.5000, 9.0000, 3.0000)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`

### Seme `100`
- **Ukupno vreme:** `5.20 s` | **Iteracija:** `48.0` (`108.37 ms/iter`)
- **Evaluacije:** `4000` | **Velicina arhive:** `5` | **HV3D:** `0.3418`
- **Rasponi ocena (Z | V | I):** `[2.00-7.50] | [3.00-7.63] | [2.53-6.50]`
- **Razmena ukupno:** poslato `821`, primljeno `90`, tacaka iz drugog procesa u konacnoj arhivi `5`
- **Statistika po procesu:**
  - Proces `0` (`lam=0.707`): eval=`1000`, iter=`48`, poslato=`198`, primljeno=`13`, tudjih u lokalnoj arhivi=`1`
  - Proces `1` (`lam=1.414`): eval=`1000`, iter=`48`, poslato=`211`, primljeno=`18`, tudjih u lokalnoj arhivi=`3`
  - Proces `2` (`lam=2.828`): eval=`1000`, iter=`48`, poslato=`206`, primljeno=`30`, tudjih u lokalnoj arhivi=`5`
  - Proces `3` (`lam=5.657`): eval=`1000`, iter=`48`, poslato=`206`, primljeno=`29`, tudjih u lokalnoj arhivi=`5`
- **Konacna arhiva (sekvenca -> ocene):**
  - `TEIYQAGSTPCNGVAGFNCYHPLQSYGFQPTY` -> `(7.5000, 3.0000, 6.5000)`
  - `TEIYQAGSRPCNGVEGFNCYFPLQSYGFQPTN` -> `(3.7700, 7.6300, 2.5300)`
  - `TEIYQAGSTPCNGVKGFNCYRPLQSYGFQPTY` -> `(2.0600, 3.2000, 2.7200)`
  - `TEIYQAGSTPCNGVKGFNCYQPLQSYGFQPTY` -> `(2.0600, 3.2000, 2.7200)`
  - `TEIYQAGSTPCNGVKGFNCYFPLQSYGFQPTY` -> `(2.0000, 5.0000, 4.0000)`