# forms.py
from django import forms
from django.contrib.auth.models import Group, Permission, User

class GroupForm(forms.ModelForm):
    permissions =forms.ModelMultipleChoiceField(queryset=Permission.objects.all(), widget=forms.CheckboxSelectMultiple)
    class Meta:
        model = Group
        fields = ['name', 'permissions']

class GroupChangeForm(forms.ModelForm):
    id = forms.IntegerField(required=True)
    class Meta:
        model = Group
        fields = ['name', 'permissions', 'id']


class AddUserToGroupForm(forms.Form):
    group = forms.ModelChoiceField(queryset=Group.objects.all(), empty_label="Selecionar Grupo")
    users = forms.ModelMultipleChoiceField(queryset=User.objects.all(), widget=forms.CheckboxSelectMultiple)

    def save(self):
        group = self.cleaned_data['group']
        users = self.cleaned_data['users']
        for user in users:
            group.user_set.add(user)
        return group
