import math
import pretraga
from pretraga import Pretraga, ALFABET
from pareto import dominira, pareto_slojevi, razredjenost, azuriraj

START = "TEIYQAGSTPCNGVEGFNCYFPLQSYGFQPTN"


def test_dominacija():
    assert dominira((5.0, 4.0, 3.0), (3.0, 4.0, 3.0)) is True
    assert dominira((5.0, 4.0, 3.0), (6.0, 2.0, 3.0)) is False
    assert dominira((5.0, 4.0, 3.0), (5.0, 4.0, 3.0)) is False


def test_pareto_slojevi_i_razredjenost():
    kandidati = [
        ("A", (5.0, 5.0, 5.0)),  # rang 1
        ("B", (6.0, 4.0, 5.0)),  # rang 1
        ("C", (4.0, 4.0, 4.0)),  # rang 2 (dominiran od A i B)
        ("D", (2.0, 2.0, 2.0)),  # rang 3 (dominiran od svih)
    ]
    slojevi = pareto_slojevi(kandidati)
    assert len(slojevi) == 3
    assert {s for s, _ in slojevi[0]} == {"A", "B"}
    assert [s for s, _ in slojevi[1]] == ["C"]
    assert [s for s, _ in slojevi[2]] == ["D"]

    # Provera mere razredjenosti (sa jednim kriterijumom koji ima raspon 0)
    sloj = [
        ("S1", (1.0, 5.0, 2.0)),
        ("S2", (3.0, 5.0, 4.0)),
        ("S3", (5.0, 5.0, 10.0)),
    ]
    mere = razredjenost(sloj)
    assert mere["S1"] == math.inf
    assert mere["S3"] == math.inf
    # Za S2: (5.0 - 1.0)/4.0 + 0 (nulti raspon) + (10.0 - 2.0)/8.0 = 2.0
    assert math.isclose(mere["S2"], 2.0)


def test_generisanje_duplikati_i_azuriranje():
    p = Pretraga(START, seme=1, B=50, N=10, k=3, M=5, lam=2.0)
    p._pocetna_populacija()
    assert len(p.populacija) == 10
    assert len(p.evidencija) == 10

    # Generisanje deteta cuva duzinu i validan alfabet
    dete = p._generisi_dete()
    assert dete is not None
    assert len(dete) == len(START)
    assert all(ch in ALFABET for ch in dete)

    # Provera da _novi_kandidat odbija vec poznatu sekvencu
    p.evidencija[dete] = (1.0, 1.0, 1.0)
    orig_gen = p._generisi_dete
    p._generisi_dete = lambda: dete
    assert p._novi_kandidat() is None
    p._generisi_dete = orig_gen

    # Provera azuriranja populacije (ogranicenje na N=2 uz prednost razredjenosti)
    pop, arh = azuriraj(
        populacija=[],
        arhiva=[],
        novi=[
            ("K1", (1.0, 9.0, 5.0)),
            ("K2", (5.0, 5.0, 5.0)),
            ("K3", (9.0, 1.0, 5.0)),
        ],
        N=2,
    )
    assert len(arh) == 3  # cela nedominirana arhiva ostaje
    assert len(pop) == 2  # populacija secena na N=2 (krajnji K1 i K3 imaju inf)
    assert {s for s, _, _, _ in pop} == {"K1", "K3"}


def test_uslovi_zavrsetka():
    # 1. Uslov: Mali budzet (B=15)
    p_mali = Pretraga(START, seme=1, B=15, N=10, k=3, M=5, lam=2.0)
    p_mali.pokreni()
    assert p_mali.broj_evaluacija == 15
    assert p_mali.budzet_preostalo == 0

    # 2. Uslov: Dostignut prag neuspeha G=100 na malom prostoru sekvenci (duzina 2 -> max 400 komada)
    orig_oceni = pretraga.oceni
    try:
        pretraga.oceni = lambda s: (1.0, 1.0, 1.0)
        p_prag = Pretraga("AC", seme=1, B=2000, N=10, k=2, M=5, lam=1.0, G=100)
        p_prag.pokreni()
        assert p_prag.broj_neuspeha >= 100
        assert p_prag.budzet_preostalo > 0
        assert p_prag.broj_evaluacija <= 400
    finally:
        pretraga.oceni = orig_oceni


if __name__ == "__main__":
    test_dominacija()
    test_pareto_slojevi_i_razredjenost()
    test_generisanje_duplikati_i_azuriranje()
    test_uslovi_zavrsetka()

    # Standardno probno pokretanje P1 (1x1)
    p = Pretraga(START, seme=1, B=200, N=10, k=3, M=5, lam=2.0)
    arhiva = p.pokreni()
    assert p.broj_evaluacija == len(p.evidencija)

    print("Svi P1 testovi su uspesno prosli!")
    print(f"Evaluacija: {p.broj_evaluacija}, Budzet preostalo: {p.budzet_preostalo}, Velicina arhive: {len(arhiva)}")