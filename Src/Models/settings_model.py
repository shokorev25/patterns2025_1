from Src.Models.company_model import company_model
from Src.Core.validator import validator, argument_exception
from Src.Core.response_formats import response_formats
from datetime import datetime
from Src.Core.log_level import log_level
from Src.Core.log_mode import log_mode

######################################
# Модель настроек приложения
class settings_model:
    __company: company_model = None
    __default_response_format:str =  response_formats.csv()
    __block_period:datetime

    # Настройки логирования
    __logging_level: log_level = None
    __logging_mode: log_mode = None
    __logging_dir: str = None
    __logging_format: str = None

    # Дата блокировки
    @property
    def block_period(self) -> datetime:
        return self.__block_period

    @block_period.setter    
    def block_period(self, value:datetime):
        validator.validate(value, datetime)
        self.__block_period = value

    # Текущая организация
    @property
    def company(self) -> company_model:
        return self.__company
    
    @company.setter
    def company(self, value: company_model):
        validator.validate(value, company_model)
        self.__company = value


    @property
    def default_response_format(self) -> str:
        return self.__default_response_format

    # Формат ответа по умолчанию
    @default_response_format.setter
    def default_response_format(self, value:str):
        validator.validate(value, str)
        if value not in response_formats.list_all_formats():
            raise argument_exception("Некорректно указан тип формата!")
        
        self.__default_response_format = value


    @property
    def logging_level(self) -> log_level:
        return self.__logging_level
    
    @logging_level.setter
    def logging_level(self, value: str):
        validator.validate(value, str)
        if value in log_level.levels():
            self.__logging_level = log_level[value]

    @property
    def logging_mode(self) -> log_mode:
        return self.__logging_mode
    
    @logging_mode.setter
    def logging_mode(self, value: str):
        validator.validate(value, str)
        if value in log_mode.mods():
            self.__logging_mode = log_mode[value]

    @property
    def logging_dir(self) -> str:
        return self.__logging_dir
    
    @logging_dir.setter
    def logging_dir(self, value: str):
        validator.validate(value, str)
        self.__logging_dir = value

    @property
    def logging_format(self) -> str:
        return self.__logging_format
    
    @logging_format.setter
    def logging_format(self, value: str):
        validator.validate(value, str)
        self.__logging_format = value