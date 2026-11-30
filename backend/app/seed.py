from sqlalchemy.dialects.sqlite import insert
from sqlalchemy.orm import Session
from .database import engine
from . import models


def initialize():
    models.Base.metadata.create_all(engine)
    with Session(engine) as session, session.begin():
        session.execute(insert(models.Faculty).on_conflict_do_nothing(),
            [{'id': 1, 'name': 'Весь университет'},
             {'id': 2, 'name': 'Инженерный факультет'},
             {'id': 3, 'name': 'Гуманитарный факультет'}])
        session.execute(insert(models.Person).on_conflict_do_nothing(),
            [{'id': 1, 'name': 'Алексей Смирнов', 'role': 'student', 'faculty': 2},
             {'id': 2, 'name': 'Пресс-служба', 'role': 'editor', 'faculty': 1}])
        session.execute(insert(models.Category).on_conflict_do_nothing(),
            [{'id': 1, 'name': 'Учёба'},
             {'id': 2, 'name': 'Наука'},
             {'id': 3, 'name': 'Спорт'},
             {'id': 4, 'name': 'Культура'},
             {'id': 5, 'name': 'Бытовое'},
             {'id': 6, 'name': 'Администрация'}])
        session.execute(insert(models.Tag).on_conflict_do_nothing(),
            [{'id': 1, 'name': 'Расписание'}, {'id': 2, 'name': 'Регистрация'}, {'id': 3, 'name': 'Встречи'}])
        session.execute(insert(models.News).on_conflict_do_nothing(),
            [{'id': 1,
              'title': 'Изменилось расписание зимней сессии',
              'body': 'Деканат обновил график экзаменов инженерного факультета. Проверьте дату консультации на стенде '
                      'кафедры и подтвердите ознакомление.',
              'category': 1,
              'faculty': 2,
              'author': 2,
              'priority': 'Критический'},
             {'id': 2,
              'title': 'Открыт набор в студенческую лабораторию',
              'body': 'Лаборатория робототехники ждёт студентов всех курсов. Для регистрации обратитесь в аудиторию '
                      'Б-204 по будням с 14 до 17 часов.',
              'category': 2,
              'faculty': 1,
              'author': 2,
              'priority': 'Обычный'},
             {'id': 3,
              'title': 'Вечер камерной музыки в актовом зале',
              'body': 'В пятницу в 18 часов ансамбль университета исполнит произведения современных композиторов. Вход '
                      'свободный.',
              'category': 4,
              'faculty': 1,
              'author': 2,
              'priority': 'Обычный'},
             {'id': 4,
              'title': 'Стартует первенство кампуса по волейболу',
              'body': 'Соберите команду из шести игроков и подайте заявку на кафедру физкультуры до пятницы.',
              'category': 3,
              'faculty': 1,
              'author': 2,
              'priority': 'Важный'}])
        session.execute(insert(models.NewsTag).on_conflict_do_nothing(),
            [{'news': 1, 'tag': 1}, {'news': 2, 'tag': 2}, {'news': 3, 'tag': 3}, {'news': 4, 'tag': 2}])
        session.execute(insert(models.Account).on_conflict_do_nothing(),
            [{'person': 2,
              'login': 'editor',
              'salt': '5bfc12adaaa3b51de7551e087188cc42',
              'verifier': '38d3951b7560b6168aef18d8644c661f9c9c45f25a1ec27c2ebca7511da60c0a'}])
