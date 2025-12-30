import connexion

from Src.Core.validator import operation_exception
from Src.start_manager import start_manager
from Src.Core.observe_service import observe_service
from Src.Core.event_type import event_type
from Src.Logics.reference_service import reference_service
from Src.Logics.print_service import print_service
from Src.Dtos.logger_dto import logger_dto
from Src.Logics.convert_factory import convert_factory
from Src.Core.abstract_model import abstact_model

# Инициализация сервиса
service = start_manager()
service.start()
logger = print_service()
reference = reference_service()
factory = convert_factory()

    
api = connexion.FlaskApp(__name__, specification_dir='./')

"""
Проверить доступность REST API
"""
@api.route("/api/accessibility", methods=['GET'])
def formats():
    return "SUCCESS"

"""
Получить сущность (GET)
"""
@api.route("/api/reference/{id}", methods=['GET'])
async def get_reference(id:str):
    model = service.repo.get_by_unique_code(id)

    log_message = f"GET /api/reference/{id} - поиск объекта по уникальному коду"
    log_dto = logger_dto().create_info("API", log_message)
    observe_service.create_event(event_type.log(), log_dto)

    if model:
        log_message = f"Объект с кодом {id} найден"
        log_dto = logger_dto().create_debug("API", log_message)
        observe_service.create_event(event_type.log(), log_dto)
        result = factory.serialize(model)
        return result
    else:
        log_message = f"Объект с кодом {id} не найден"
        log_dto = logger_dto().create_error("API", log_message)
        observe_service.create_event(event_type.log(), log_dto)

        raise operation_exception(f"Объект с кодом {id} не найден.")

"""
Создать сущность (PUT)
"""
@api.route("/api/reference", methods=['PUT'])
async def put_reference(request):
    log_message = f"PUT /api/reference - запрос на добавление нового объекта в репозиторий"
    log_dto = logger_dto().create_info("API", log_message)
    observe_service.create_event(event_type.log(), log_dto)

    try:
        reference_service.add(request.type, request.properties)
        return {"status":"SUCCESS"}
    except Exception as ex:
        raise operation_exception(f"{ex}")
    
"""
Изменить свойства сущности (PATСH)
"""
@api.route("/api/reference", methods=['PATСH'])
async def patch_reference(request: abstact_model):
    log_message = f"PATCH /api/reference - запрос на изменение объекта в репозитории"
    log_dto = logger_dto().create_info("API", log_message)
    observe_service.create_event(event_type.log(), log_dto)

    model = service.repo.get_by_unique_code(id)
    if model is None:
        raise operation_exception(f"Невозможно найти модель по коду {request.unique_code}!")
    try:
        reference_service.change(request.type, request.properties)
        return {"status":"SUCCESS"}
    except Exception as ex:
        raise operation_exception(f"{ex}")

"""
Удалить сущность (DELETE)
"""
@api.route("/api/reference", methods=['DELETE'])
async def delete_reference(request: abstact_model):
    log_message = f"DELETE /api/reference - запрос на удаление объекта из репозитория"
    log_dto = logger_dto().create_info("API", log_message)
    observe_service.create_event(event_type.log(), log_dto)

    if not "unique_code" in request.properties.keys():
        raise operation_exception(f"Отсутствует необходимое поле unique_code")
    try:
        reference_service.remove(request.type, request.properties)
        return {"status":"SUCCESS"}
    except Exception as ex:
        raise operation_exception(f"{ex}")

if __name__ == '__main__':
    api.add_api('swagger.yaml' )
    api.run(host="0.0.0.0", port = 8080)

