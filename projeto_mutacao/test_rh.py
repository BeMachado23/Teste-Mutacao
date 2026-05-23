from rh import calcular_bonus_natal


def test_deve_dar_bonus_para_desenvolvedor_com_mais_de_2_anos():
    resultado = calcular_bonus_natal(10000, 3, "DESENVOLVEDOR")

    assert resultado == 1500


def test_nao_deve_dar_bonus_para_desenvolvedor_com_exatamente_2_anos():
    resultado = calcular_bonus_natal(10000, 2, "DESENVOLVEDOR")

    assert resultado == 0


def test_nao_deve_dar_bonus_para_desenvolvedor_com_menos_de_2_anos():
    resultado = calcular_bonus_natal(10000, 1, "DESENVOLVEDOR")

    assert resultado == 0


def test_nao_deve_dar_bonus_para_outro_cargo_mesmo_com_mais_de_2_anos():
    resultado = calcular_bonus_natal(10000, 3, "ANALISTA")

    assert resultado == 0


def test_nao_deve_dar_bonus_para_cargo_diferente_de_desenvolvedor():
    resultado = calcular_bonus_natal(10000, 5, "GERENTE")

    assert resultado == 0