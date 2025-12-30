from Src.Core.entity_model import entity_model
from Src.Core.abstract_model import abstact_model
from Src.Core.validator import argument_exception, operation_exception

# Набор статических общих методов
class common:

    """
    Получить список наименований всех моделей
    """
    @staticmethod
    def get_models() -> list:
        result = []
        for  inheritor in entity_model.__subclasses__():
            result.append(inheritor.__name__)

        return result  

    """
    Получить полный список полей любой модели
        - is_common = True - исключить из списка словари и списки
    """
    @staticmethod
    def get_fields(source, is_common: bool = False) -> list:
        if source is None:
            raise argument_exception("Некорректно переданы аргументы!")

        items = list(filter(lambda x: not x.startswith("_") , dir(source))) 
        result = []

        for item in items:
            attribute = getattr(source.__class__, item)
            if isinstance(attribute, property):
                value = getattr(source, item)

                # Флаг. Только простые типы и модели включать
                if is_common == True and (isinstance(value, dict) or isinstance(value, list) ):
                    continue

                result.append(item)

        return result
   

    """
    Сконвертировать список моделей в dto
    """
    @staticmethod
    def models_to_dto(items:list) -> list:
        result = []
        for item in items:
            if isinstance(item, abstact_model):
                result.append(  item.to_dto() )

        return result        

    """
    Скопировать все значения всех совпадающих свойств
    """
    @staticmethod
    def copy(source: abstact_model, data:dict, ignore_error:bool = True):
        source_fields = common.get_fields(source)

        # Объединяем список
        items = list(filter(lambda x: not x is source_fields and x != "unique_code" , data.keys())) 
        for item in items:
            value = data[ item ] 
            try:
                setattr(source, item, value)
            except Exception as ex:
                if  ignore_error == True:
                    continue
                else:
                     raise operation_exception(f"{ex}")

                       
