from Src.Models.settings_model import settings_model
from Src.Core.validator import operation_exception
from Src.Core.validator import validator
from Src.Models.company_model import company_model
from Src.Core.common import common
from Src.Core.response_formats import response_formats
import json
from datetime import datetime
from Src.Core.abstract_manager import abstract_manager
from Src.Core.abstract_logic import abstract_logic
from Src.Core.event_type import event_type
from Src.Core.observe_service import observe_service
from datetime import datetime
from Src.Dtos.logger_dto import logger_dto

####################################################3
# Менеджер настроек. 
# Предназначен для управления настройками и хранения параметров приложения
class settings_manager(abstract_manager):

    # Настройки
    __settings:settings_model = None

    # Логгер
    __logger = None

    # Singletone
    def __new__(cls):
        if not hasattr(cls, 'instance'):
            cls.instance = super(settings_manager, cls).__new__(cls)
            observe_service.add(cls.instance)
        return cls.instance 
    
    def __init__(self):
        self.__set_default()

    # Текущие настройки
    @property
    def settings(self) -> settings_model:
        return self.__settings

    @property
    def logger(self):
        return self.__logger
    
    @logger.setter
    def logger(self, logger):
        from Src.Logics.print_service import print_service
        validator.validate(logger, print_service)
        self.__logger = logger

    # Загрузить настройки из Json файла
    def load(self) -> bool:
        if self.file_name == "":
            raise operation_exception("Не найден файл настроек!")

        try:
            with open( self.file_name, 'r') as file_instance:
                settings = json.load(file_instance)

                # Реквизиты оргаизации
                if "company" in settings.keys():
                    data = settings["company"]
                    result = self.__deserialize(data)
                
                # Формат по умолчанию
                if "default_format" in settings.keys() and result == True:
                    data = settings["default_format"]
                    if data in response_formats.list_all_formats():
                        self.settings.default_response_format = data

                # Дата блокировки
                if "block_period" in settings.keys() and result == True:
                    data = settings["block_period"]
                    date_format = "%Y-%m-%d"
                    date = datetime.strptime(data, date_format)
                    self.__settings.block_period = date
                

                # Logging settings
                if "logging" in settings.keys() and result == True:
                    data = settings["logging"]
                    self.__settings.logging_level = data["logging_level"]
                    self.__settings.logging_mode = data["logging_mode"]
                    self.__settings.logging_dir = data["logging_dir"]
                    self.__settings.logging_format = data["logging_format"]

                return result
            return False
        except:
            return False
        
    # Обработать полученный словарь    
    def __deserialize(self, data: dict) -> bool:
        validator.validate(data, dict)

        fields = common.get_fields(self.__settings.company)
        matching_keys = list(filter(lambda key: key in fields, data.keys()))

        try:
            for key in matching_keys:
                setattr(self.__settings.company, key, data[key])
        except:
            return False        

        return True

    # Параметры настроек по умолчанию
    def __set_default(self):
        company = company_model()
        company.name = "Рога и копыта"
        company.inn = -1
        
        self.__settings = settings_model()
        self.__settings.company = company
        self.__settings.logging_level = "DEBUG"
        self.__settings.logging_mode = "BOTH"
        self.__settings.logging_format = "{timestamp} | {level} | {source} | {message}"
        self.__settings.logging_dir = "logs"
        



