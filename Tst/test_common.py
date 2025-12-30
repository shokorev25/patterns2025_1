import unittest
from Src.Core.common import common

# Тут указать любую модель
from Src.Models.company_model import company_model
from Src.Models.range_model import range_model

# Набор тестов для основных методов
class test_common(unittest.TestCase):

    """
    Проверить работу метода get_models класса common
    """
    def test_any_common_get_models(self):
        # Подготовка

        # Действие
        result = common.get_models()

        # Проверка
        assert len(result) > 0

    """
    Проверить работу метода get_fields класса common
    """
    def test_any_common_get_fields(self):
        # Подготовка
        company = company_model()

        # Действие
        result = common.get_fields(company)

        # Проверка
        assert len(result) > 0

    """
    Проверить работу метода copy класса common
    """
    def test_common_copy(self):
        # Подготовка
        source = company_model()
        data = {"name":"test1"}

        # Действие
        common.copy(source, data)

        # Проверка"
        assert source.name == "test1"
  
if __name__ == '__main__':
    unittest.main()  