from app.domain.validators.validate_cpf import validate_cpf


def test_known_valid_cpf():
    assert validate_cpf("52998224725") is True


def test_invalid_cpf():
    assert validate_cpf("11111111111") is False


def test_wrong_length():
    assert validate_cpf("123") is False
