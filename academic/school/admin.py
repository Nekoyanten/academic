from django.contrib import admin
from .models import Country, Department, City, IdentificationType, User, Person, Student

admin.site.register(Country)
admin.site.register(Department)
admin.site.register(City)
admin.site.register(IdentificationType)
admin.site.register(User)
admin.site.register(Person)
admin.site.register(Student)