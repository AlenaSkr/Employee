## Проект по django "Employee"
### Руководство пользователя.
Проект представляет собой сайт из 3-х страниц с функцией записи сотрудника. 
На главной странице отображается писок сотрудников

<img width="1920" height="356" alt="image" src="https://github.com/user-attachments/assets/4d40e7f2-44d7-4a74-ae61-8af7a038a14d" />


На странице "Распорядок" содержутся правила внутреннего трудового распорядка.

<img width="956" height="585" alt="image" src="https://github.com/user-attachments/assets/ad64813c-db0f-480a-a4e1-fcc8e5d9c57e" />


Для добавления нового сотрудника нужно перейти на страницу "Добавить" и заполнить форму.

(Пустая форма)
<img width="949" height="380" alt="image" src="https://github.com/user-attachments/assets/6e14ccc4-757e-4d89-b4c9-a48a3fa7bcf7" />

(Заполненная форма)
<img width="956" height="372" alt="image" src="https://github.com/user-attachments/assets/07b953a8-9ea4-41c1-be5c-101f00b0c263" />


После заполнения и отправки формы ваша запись появится на главной странице.

<img width="954" height="325" alt="image" src="https://github.com/user-attachments/assets/09a10e7e-35fe-4ff4-b7db-deba11ffaefd" />


### Руководство программиста
> Django — это высокоуровневый, бесплатный фреймворк для веб-разработки на языке Python, который позволяет создавать безопасные и масштабируемые веб-сайты быстрее и проще, предоставляя готовые компоненты для типовых задач.
Начало работы со средой:
```
#  Создание вирт.среды
python -m venv .venv
# Активация вирт.среды
.venv\Scripts\activate
# Установка библиотеки
pip install django==5
# Создаю проект
djanho-admin startproject testdrive
# Перехожу
cd testdrive
# Создаю приложение
python manage.py startapp myapp
# Перейдите в файл settings.py и в разделе INSTALLED_APPS впишите(в конец) название приложения "myapp"
# Запускаю проект
python manage.py runserver 
```
