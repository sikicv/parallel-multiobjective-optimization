import time
import pretraga
from pretraga import Pretraga
import pretraga_procesi as pp

START = "TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN"
SEMENA = [1, 42, 100]
B = 4000
N = 50
k = 4
M = 20
LAM = 2.0
G = 100
K = 6


# ======================================================================
# METRIKE KVALITETA ARHIVE (Hipervolumen po specifikaciji)
# ======================================================================

def hv2d(tacke, ref):
    """Površina koju dominiraju tačke (x, y) u odnosu na ref; maksimizacija."""
    povrsina, najbolji_y = 0.0, ref[1]
    for x, y in sorted(tacke, reverse=True):
        if y > najbolji_y:
            povrsina += (x - ref[0]) * (y - najbolji_y)
            najbolji_y = y
    return povrsina


def hv3d(tacke, ref):
    """Zapremina koju dominiraju tačke (x, y, z) u odnosu na ref; maksimizacija."""
    tacke = sorted(tacke, key=lambda t: t[2], reverse=True)
    zapremina = 0.0
    for i, (_, _, z) in enumerate(tacke):
        sledeci_z = tacke[i + 1][2] if i + 1 < len(tacke) else ref[2]
        visina = z - sledeci_z
        if visina > 0:
            sloj = [(x, y) for x, y, _ in tacke[: i + 1]]
            zapremina += hv2d(sloj, ref[:2]) * visina
    return zapremina


def izracunaj_hv(arhiva, lo=(0.0, 0.0, 0.0), hi=(10.0, 10.0, 10.0), ref=(-0.1, -0.1, -0.1)):
    """Normalizuje ocene na opseg [0, 1] i računa 3D hipervolumen."""
    if not arhiva:
        return 0.0
    ocene = [st[1] for st in arhiva]
    norm = [tuple((v - l) / (h - l) for v, l, h in zip(o, lo, hi)) for o in ocene]
    return round(hv3d(norm, ref), 4)


def rasponi_ocena(arhiva):
    """Vraća raspon svake ocene u formatu [min-max]."""
    if not arhiva:
        return "N/A"
    ocene = [st[1] for st in arhiva]
    rasponi = []
    for m in range(3):
        val = [o[m] for o in ocene]
        rasponi.append(f"[{min(val):.2f}-{max(val):.2f}]")
    return " | ".join(rasponi)


def _formatiraj_arhivu(arhiva):
    redovi = []
    for st in sorted(arhiva, key=lambda x: x[1], reverse=True):
        sek, oc = st[0], st[1]
        oc_str = ", ".join(f"{float(v):.4f}" for v in oc)
        redovi.append(f"  - `{sek}` -> `({oc_str})`")
    return "\n".join(redovi)


# ======================================================================
# IZVRŠAVANJE KONFIGURACIJA
# ======================================================================

def pokreni_p1(seme):
    orig_azuriraj = pretraga.azuriraj
    broj_poziva = [0]

    def brojac_azuriraj(*args, **kwargs):
        broj_poziva[0] += 1
        return orig_azuriraj(*args, **kwargs)

    try:
        pretraga.azuriraj = brojac_azuriraj
        t0 = time.perf_counter()
        p = Pretraga(START, seme=seme, B=B, N=N, k=k, M=M, lam=LAM, G=G)
        arhiva = p.pokreni()
        vreme = time.perf_counter() - t0
    finally:
        pretraga.azuriraj = orig_azuriraj

    iteracije = max(1, broj_poziva[0] - 1)
    return {
        "vreme": vreme,
        "iteracije": iteracije,
        "avg_iter_ms": (vreme / iteracije) * 1000.0,
        "eval": p.broj_evaluacija,
        "arhiva_velicina": len(arhiva),
        "hv": izracunaj_hv(arhiva),
        "rasponi": rasponi_ocena(arhiva),
        "tudje": 0,
        "poslato": 0,
        "primljeno": 0,
        "po_procesu": [],
        "arhiva": arhiva,
    }


def pokreni_p2(seme, T=4):
    orig_azuriraj = pretraga.azuriraj
    broj_poziva = [0]

    def brojac_azuriraj(*args, **kwargs):
        broj_poziva[0] += 1
        return orig_azuriraj(*args, **kwargs)

    try:
        pretraga.azuriraj = brojac_azuriraj
        t0 = time.perf_counter()
        p = Pretraga(START, seme=seme, B=B, N=N, k=k, M=M, lam=LAM, G=G)
        arhiva = p.pokreni_p2(T=T)
        vreme = time.perf_counter() - t0
    finally:
        pretraga.azuriraj = orig_azuriraj

    iteracije = max(1, broj_poziva[0] - 1)
    return {
        "vreme": vreme,
        "iteracije": iteracije,
        "avg_iter_ms": (vreme / iteracije) * 1000.0,
        "eval": p.broj_evaluacija,
        "arhiva_velicina": len(arhiva),
        "hv": izracunaj_hv(arhiva),
        "rasponi": rasponi_ocena(arhiva),
        "tudje": 0,
        "poslato": 0,
        "primljeno": 0,
        "po_procesu": [],
        "arhiva": arhiva,
    }


def pokreni_procesni_eksperiment(seme, topologija, razlicite_lam, E, P=4):
    ulazni_redovi = [pp.mp.Queue() for _ in range(P)]
    rez_red = pp.mp.Queue()
    lams = pp.lambde(LAM, P) if razlicite_lam else [LAM] * P

    procesi = []
    for i in range(P):
        izlazni = [ulazni_redovi[j] for j in pp.susedi(i, P, topologija)]
        procesi.append(pp.mp.Process(
            target=pp._radnik,
            args=(i, ulazni_redovi[i], izlazni, rez_red, lams[i],
                  START, [seme, i], B // P, N, k, M, G, K, E)
        ))

    t0 = time.perf_counter()
    for p in procesi:
        p.start()

    rezultati = [rez_red.get() for _ in range(P)]
    for p in procesi:
        p.join()
    vreme = time.perf_counter() - t0

    rezultati.sort(key=lambda r: r["id"])
    globalna, _ = pp.spoji_arhive(rezultati)

    # Tačan broj jedinstvenih tačaka u konačnoj arhivi koje potiču iz drugog procesa
    iz_tudjeg = 0
    for sek, _ in globalna:
        migrirala = any(
            sek in {s for s, *_ in r["arhiva"]} and r["poreklo"].get(sek, r["id"]) != r["id"]
            for r in rezultati
        )
        if migrirala:
            iz_tudjeg += 1

    ukupno_eval = sum(r["eval"] for r in rezultati)
    poslato = sum(r["poslato"] for r in rezultati)
    primljeno = sum(r["primljeno"] for r in rezultati)
    prosek_iter = sum(r["iteracije"] for r in rezultati) / P

    return {
        "vreme": vreme,
        "iteracije": round(prosek_iter, 1),
        "avg_iter_ms": (vreme / max(1.0, prosek_iter)) * 1000.0,
        "eval": ukupno_eval,
        "arhiva_velicina": len(globalna),
        "hv": izracunaj_hv(globalna),
        "rasponi": rasponi_ocena(globalna),
        "tudje": iz_tudjeg,
        "poslato": poslato,
        "primljeno": primljeno,
        "po_procesu": rezultati,
        "arhiva": globalna,
    }


# ======================================================================
# GLAVNI BENCHMARK LOOP I GENERISANJE rezultati.md
# ======================================================================

if __name__ == "__main__":
    konfiguracije = [
        ("P1 (1x1, sekvencijalno)", "T=1, P=1, lam=2.0", lambda s: pokreni_p1(s)),
        ("P2 (1x4, višenitno)", "T=4, P=1, lam=2.0", lambda s: pokreni_p2(s, T=4)),
        ("P3 (4x1, prsten, iste lam, E=5)", "T=1, P=4, topologija=prsten, lam=[2.0]*4, K=6, E=5", lambda s: pokreni_procesni_eksperiment(s, "prsten", False, 5)),
        ("P4 (4x1, prsten, različite lam, E=5)", f"T=1, P=4, topologija=prsten, lam={pp.lambde(LAM, 4)}, K=6, E=5", lambda s: pokreni_procesni_eksperiment(s, "prsten", True, 5)),
        ("P5 (4x1, zvezda, različite lam, E=5)", f"T=1, P=4, topologija=zvezda, lam={pp.lambde(LAM, 4)}, K=6, E=5", lambda s: pokreni_procesni_eksperiment(s, "zvezda", True, 5)),
        ("P6 (4x1, prsten, različite lam, E=1)", f"T=1, P=4, topologija=prsten, lam={pp.lambde(LAM, 4)}, K=6, E=1", lambda s: pokreni_procesni_eksperiment(s, "prsten", True, 1)),
    ]

    print("Započinjem merenja za P1-P6 kroz semena:", SEMENA)
    print("=" * 80)

    zbirna_tabela = []
    detaljni_blokovi = []

    for naziv, opis_param, fn in konfiguracije:
        print(f"Pokrećem {naziv}...")
        rezultati_po_semenu = []

        detaljni_blokovi.append(f"## {naziv}\n")
        detaljni_blokovi.append(f"- **Specifični parametri:** `{opis_param}`\n")

        for s in SEMENA:
            res = fn(s)
            rezultati_po_semenu.append((s, res))

            detaljni_blokovi.append(f"### Seme `{s}`")
            detaljni_blokovi.append(
                f"- **Ukupno vreme:** `{res['vreme']:.2f} s` | "
                f"**Iteracija:** `{res['iteracije']}` (`{res['avg_iter_ms']:.2f} ms/iter`)"
            )
            detaljni_blokovi.append(
                f"- **Evaluacije:** `{res['eval']}` | "
                f"**Veličina arhive:** `{res['arhiva_velicina']}` | "
                f"**HV3D:** `{res['hv']:.4f}`"
            )
            detaljni_blokovi.append(f"- **Rasponi ocena (Z | V | I):** `{res['rasponi']}`")

            if res["po_procesu"]:
                detaljni_blokovi.append(
                    f"- **Razmena ukupno:** poslato `{res['poslato']}`, primljeno `{res['primljeno']}`, "
                    f"tačaka iz drugog procesa u konačnoj arhivi `{res['tudje']}`"
                )
                detaljni_blokovi.append("- **Statistika po procesu:**")
                for r in res["po_procesu"]:
                    detaljni_blokovi.append(
                        f"  - Proces `{r['id']}` (`lam={r['lam']}`): eval=`{r['eval']}`, "
                        f"iter=`{r['iteracije']}`, poslato=`{r['poslato']}`, "
                        f"primljeno=`{r['primljeno']}`, tuđih u lokalnoj arhivi=`{r['iz_tudjeg']}`"
                    )

            detaljni_blokovi.append("- **Konačna arhiva (sekvenca -> ocene):**")
            detaljni_blokovi.append(_formatiraj_arhivu(res["arhiva"]) + "\n")

        n_sem = len(SEMENA)
        avg_vreme = sum(r["vreme"] for _, r in rezultati_po_semenu) / n_sem
        avg_iter_ms = sum(r["avg_iter_ms"] for _, r in rezultati_po_semenu) / n_sem
        avg_eval = sum(r["eval"] for _, r in rezultati_po_semenu) / n_sem
        avg_arhiva = sum(r["arhiva_velicina"] for _, r in rezultati_po_semenu) / n_sem
        avg_hv = sum(r["hv"] for _, r in rezultati_po_semenu) / n_sem
        avg_tudje = sum(r["tudje"] for _, r in rezultati_po_semenu) / n_sem
        avg_poslato = sum(r["poslato"] for _, r in rezultati_po_semenu) / n_sem
        avg_primljeno = sum(r["primljeno"] for _, r in rezultati_po_semenu) / n_sem

        zbirna_tabela.append({
            "konfig": naziv,
            "vreme": f"{avg_vreme:.2f}s",
            "iter_ms": f"{avg_iter_ms:.2f}ms",
            "eval": f"{avg_eval:.0f}",
            "arhiva": f"{avg_arhiva:.1f}",
            "hv": f"{avg_hv:.4f}",
            "tudje": f"{avg_tudje:.1f}",
            "poslato_primljeno": f"{avg_poslato:.0f} / {avg_primljeno:.0f}",
        })

    zaglavlje_tabele = (
        "| Oznaka pokretanja | Vreme (s) | Prosečna iteracija | Broj evaluacija | Veličina arhive | Hipervolumen (HV3D) | Tačke iz drugog proc. | Poslato / Primljeno (prosek) |\n"
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |"
    )
    redovi_tabele = [
        f"| {r['konfig']} | {r['vreme']} | {r['iter_ms']} | {r['eval']} | {r['arhiva']} | {r['hv']} | {r['tudje']} | {r['poslato_primljeno']} |"
        for r in zbirna_tabela
    ]
    tabela_md = zaglavlje_tabele + "\n" + "\n".join(redovi_tabele)

    print("\n" + "=" * 80)
    print("ZBIRNA TABELA REZULTATA (Prosek po semenima: 1, 42, 100)")
    print("=" * 80 + "\n")
    print(tabela_md)

    with open("rezultati.md", "w", encoding="utf-8") as f:
        f.write("# Rezultati pokretanja P1–P6\n\n")
        f.write("## Zajednički ulazni parametri\n\n")
        f.write(f"- **Početna sekvenca (`START`):** `{START}` (dužina 32)\n")
        f.write(f"- **Semena (`Seme`):** `{SEMENA}`\n")
        f.write(f"- **Ukupan budžet (`B`):** `{B}` | **Populacija (`N`):** `{N}` | **Početne mutacije (`k`):** `{k}`\n")
        f.write(f"- **Kandidata po iteraciji (`M`):** `{M}` | **Prag neuspeha (`G`):** `{G}` | **Veličina razmene (`K`):** `{K}`\n\n")
        f.write("## Zbirna tabela rezultata (prosek kroz sva tri semena)\n\n")
        f.write(tabela_md + "\n\n---\n\n")
        f.write("## Pojedinačni rezultati po pokretanjima i semenima\n\n")
        f.write("\n".join(detaljni_blokovi))

    print("\nKompletni rezultati i konačne arhive su sačuvani u fajl: rezultati.md")