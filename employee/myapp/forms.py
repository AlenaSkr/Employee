from django import forms

PROFS = ((1, 'Программист'), (2, "Директор"), (3, 'Веб-дизайнер'), (4, 'Оператор'))

class UserForm(forms.Form):
    name = forms.CharField(label='ФИО')
    phone = forms.IntegerField(label='Телефон')
    num = forms.IntegerField(label='Уникальный номер')
    email = forms.EmailField(label='Почта')
    prof = forms.ChoiceField(label='Должность',choices=PROFS)