import queue
import multiprocessing as mp
import pretraga_procesi as pp
from pareto import pareto_slojevi

START = "TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN"


def test_susedi_topologije():
    # Prsten na P=4
    assert pp.susedi(0, 4, "prsten") == [1]
    assert pp.susedi(3, 4, "prsten") == [0]

    # Zvezda na P=4 (proces 0 je centar)
    assert pp.susedi(0, 4, "zvezda") == [1, 2, 3]
    assert pp.susedi(1, 4, "zvezda") == [0]
    assert pp.susedi(2, 4, "zvezda") == [0]
    assert pp.susedi(3, 4, "zvezda") == [0]

    # Svi-svima na P=3
    assert pp.susedi(1, 3, "svi_svima") == [0, 2]


def test_prijem_poznatog_dominiranog_i_nedominiranog():
    ulazni = queue.Queue()
    lp = pp.LokalnaPretraga(
        moj_id=1, ulazni_red=ulazni, izlazni_redovi=[], K=3, E=5,
        startna_sekvenca=START, seme=1, B=100, N=10, k=3, M=5, lam=2.0, G=100
    )
    lp._pocetna_populacija()
    budzet_pre = lp.budzet_preostalo
    eval_pre = lp.broj_evaluacija

    poznata_sek = next(iter(lp.evidencija.keys()))
    dom_sek = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    nedom_sek = "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW"

    ulazni.put((0, [
        (poznata_sek, (9.0, 9.0, 9.0)),
        (dom_sek, (0.001, 0.001, 0.001)),
        (nedom_sek, (99.0, 99.0, 99.0)),
    ]))

    novi = []
    lp._prijem(novi)

    assert lp.budzet_preostalo == budzet_pre
    assert lp.broj_evaluacija == eval_pre
    assert lp.broj_duplikata == 1
    assert lp.broj_primljenih == 2
    assert {s for s, _ in novi} == {dom_sek, nedom_sek}
    assert lp.poreklo[dom_sek] == 0
    assert lp.poreklo[nedom_sek] == 0

    lp.populacija, lp.arhiva = pp.azuriraj(lp.populacija, lp.arhiva, novi, lp.N)
    sek_u_arhivi = {s for s, _, _ in lp.arhiva}
    assert nedom_sek in sek_u_arhivi
    assert dom_sek not in sek_u_arhivi


def test_spajanje_arhiva():
    rezultati = [
        {"arhiva": [("S1", (5.0, 5.0, 5.0), 1.0), ("S2", (3.0, 3.0, 3.0), 1.0)]},
        {"arhiva": [("S1", (5.0, 5.0, 5.0), 1.0), ("S3", (6.0, 4.0, 5.0), 1.0), ("S4", (2.0, 2.0, 2.0), 1.0)]},
    ]
    globalna, dominiranih = pp.spoji_arhive(rezultati)

    jedinstveni = [("S1", (5.0, 5.0, 5.0)), ("S2", (3.0, 3.0, 3.0)),
                   ("S3", (6.0, 4.0, 5.0)), ("S4", (2.0, 2.0, 2.0))]
    prvi_sloj = pareto_slojevi(jedinstveni)[0]

    assert set(globalna) == set(prvi_sloj)
    assert dominiranih == 2


def test_podela_budzeta_i_rano_gasenje_bez_blokiranja():
    P = 4
    ulazni_redovi = [mp.Queue() for _ in range(P)]
    rez_red = mp.Queue()
    budzeti = [20, 200, 200, 200]

    procesi = []
    for i in range(P):
        izlazni = [ulazni_redovi[j] for j in pp.susedi(i, P, "prsten")]
        procesi.append(mp.Process(
            target=pp._radnik,
            args=(i, ulazni_redovi[i], izlazni, rez_red, 2.0,
                  START, [1, i], budzeti[i], 15, 3, 5, 100, 3, 1)
        ))

    for p in procesi:
        p.start()

    rezultati = [rez_red.get(timeout=15) for _ in range(P)]

    for p in procesi:
        p.join(timeout=5)
        assert not p.is_alive(), f"Proces {p.name} je ostao blokiran!"
        assert p.exitcode == 0, f"Proces {p.name} pao sa kodom {p.exitcode}"

    rezultati.sort(key=lambda r: r["id"])
    for i, r in enumerate(rezultati):
        assert r["greska"] is None
        assert r["eval"] <= budzeti[i]


if __name__ == "__main__":
    test_susedi_topologije()
    test_prijem_poznatog_dominiranog_i_nedominiranog()
    test_spajanje_arhiva()
    test_podela_budzeta_i_rano_gasenje_bez_blokiranja()
    print("Svi P3-P6 testovi za vise procesa su uspesno prosli!")