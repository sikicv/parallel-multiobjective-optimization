import time
import threading
from concurrent.futures import ThreadPoolExecutor

import pretraga
from pretraga import Pretraga
from pareto import pareto_slojevi

START = "TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN"


def test_paralelno_rangiranje():
    kandidati = [
        (f"SEK_{i}", (float((i * 7) % 11), float((i * 3) % 13), float((i * 5) % 9)))
        for i in range(60)
    ]
    slojevi_sek = pareto_slojevi(kandidati, executor=None)
    with ThreadPoolExecutor(max_workers=4) as pool:
        slojevi_par = pareto_slojevi(kandidati, executor=pool)

    assert len(slojevi_sek) == len(slojevi_par)
    for s1, s2 in zip(slojevi_sek, slojevi_par):
        assert set(s1) == set(s2), "Paralelno rangiranje se razlikuje od sekvencijalnog!"


def test_veliki_broj_niti_mali_prostor():
    """
    Testira T=16 niti nad kratkom sekvencom duzine 2 (ukupno 20^2 = 400 mogucih sekvenci).
    Belezi svaki stvarni poziv funkcije oceni() da dokaze da nijedna sekvenca
    nije evaluirana vise puta uprkos velikom broju sudara.
    """
    orig_oceni = pretraga.oceni
    pozvane_sekvence = []
    lock_pozivi = threading.Lock()

    def mock_oceni(sek):
        with lock_pozivi:
            pozvane_sekvence.append(sek)
        time.sleep(0.0005)  # simulira trajanje evaluacije radi preklapanja niti
        return (float(len(set(sek))), 1.0, 2.0)

    try:
        pretraga.oceni = mock_oceni
        p = Pretraga("AC", seme=7, B=2000, N=15, k=2, M=10, lam=1.5, G=100)
        p.pokreni_p2(T=16)

        assert len(pozvane_sekvence) == len(set(pozvane_sekvence)), "Detektovana dupla evaluacija!"
        assert p.broj_evaluacija == len(p.evidencija) == len(pozvane_sekvence)
        assert all(v is not None for v in p.evidencija.values()), "Ostala nedovrsena None rezervacija!"
        assert p.broj_neuspeha >= 100, "Pretraga nije stala na pragu G=100!"
    finally:
        pretraga.oceni = orig_oceni


def test_nedeljivi_parametri_i_granice_iteracije():
    """
    Proverava slucaj kada B i M nisu deljivi brojem niti T (T=5, B=47, M=13),
    i garantuje da nijedna iteracija ne prikupi vise od M kandidata niti prekoraci budzet.
    """
    orig_azuriraj = pretraga.azuriraj
    velicine_iteracija = []

    def proveri_azuriraj(populacija, arhiva, novi, N, executor=None):
        assert len(novi) <= 13, f"Iteracija prikupila {len(novi)} > M=13!"
        assert all(oc is not None for _, oc in novi), "U azuriranje usao kandidat bez ocena!"
        velicine_iteracija.append(len(novi))
        return orig_azuriraj(populacija, arhiva, novi, N, executor=executor)

    try:
        pretraga.azuriraj = proveri_azuriraj
        p = Pretraga(START, seme=42, B=47, N=11, k=3, M=13, lam=2.0, G=100)
        p.pokreni_p2(T=5)

        assert p.broj_evaluacija == 47
        assert p.budzet_preostalo == 0
        assert p.broj_evaluacija == len(p.evidencija)
        assert sum(velicine_iteracija) == 47 - 11  # ukupno van pocetne populacije
    finally:
        pretraga.azuriraj = orig_azuriraj


if __name__ == "__main__":
    test_paralelno_rangiranje()
    test_veliki_broj_niti_mali_prostor()
    test_nedeljivi_parametri_i_granice_iteracije()

    print("Svi P2 testovi ispravnosti su uspesno prosli!")

    for T in [1, 4]:
        p = Pretraga(START, seme=1)
        arhiva = p.pokreni_p2(T=T)
        bez_duplih_eval = (p.broj_evaluacija == len(p.evidencija))
        sve_ocenjene = all(v is not None for v in p.evidencija.values())
        print(f"T={T}: arhiva={len(arhiva)} eval={p.broj_evaluacija} "
              f"budzet={p.budzet_preostalo} ispravna_evidencija={bez_duplih_eval and sve_ocenjene}")