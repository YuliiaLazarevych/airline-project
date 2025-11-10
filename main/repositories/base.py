class BaseRepository:
    def __init__(self, model):
        self._model = model  # інкапсульована властивість

    def get_all(self):
        return self._model.objects.all()

    def get_by_id(self, obj_id):
        return self._model.objects.get(id=obj_id)

    def add(self, data):
        return self._model.objects.create(**data)

    @staticmethod
    def description():
        return "Базовий репозиторій для доступу до сутностей БД"
