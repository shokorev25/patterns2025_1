from abc import ABC
import uuid
from Src.Core.validator import validator, operation_exception
from Src.Core.abstract_logic import abstract_logic
from Src.Core.observe_service import observe_service
from Src.Core.event_type import event_type

"""
Абстрактный класс для наследования моделей
Содержит в себе только генерацию уникального кода
"""
class abstact_model(ABC):
    __unique_code:str

    def __init__(self) -> None:
        super().__init__()
        self.__unique_code = uuid.uuid4().hex

    """
    Уникальный код
    """
    @property
    def unique_code(self) -> str:
        return self.__unique_code
    
    @unique_code.setter
    def unique_code(self, value: str):
        validator.validate(value, str)
        self.__unique_code = value.strip()

    # Отдельный общий метод для формирования Dto структуры
    def to_dto(self):
        pass

    """
    Перегрузка штатного варианта сравнения
    """
    def __eq__(self, value) -> bool:
        if value is  None: return False
        if not isinstance(value, abstact_model): return False

        return self.unique_code == value.unique_code

    """
    Обработка событий
    """
    def handle(self, event:str, params):
        from Src.Core.common import common
        from Src.Dtos.logger_dto import logger_dto
        super().handle(event, params)

        if event == event_type.update_dependencies():
            from Src.Dtos.update_dependencies_dto import update_dependencies_dto
            validator.validate(params, update_dependencies_dto)
            old_model = params.old_model
            new_model = params.new_model
            for field in common.get_fields(self):
                if getattr(self, field) == old_model:
                    setattr(self, field, new_model)
                    # Логгирование
                    log_message = f"Изменение объекта {self} по причине: зависимость от объекта {old_model}, который был изменен."
                    log_dto = logger_dto().create_debug("CRUD", log_message)
                    observe_service.create_event(event_type.log(), log_dto)
        elif event == event_type.check_dependencies():
            from Src.Dtos.check_dependencies_dto import check_dependencies_dto
            validator.validate(params, check_dependencies_dto)
            model = params.model
            for field in common.get_fields(self):
                if getattr(self, field) == model:
                    # Логгирование
                    log_message = f"Отказ в удалении объекта по причине: удаляемый объект содержится в {self}"
                    log_dto = logger_dto().create_error("CRUD", log_message)
                    observe_service.create_event(event_type.log(), log_dto)
                    raise operation_exception(f"Отказ в удалении объекта {model} по причине: удаляемый объект содержится в {self}.")