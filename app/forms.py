from django import forms

from app.models import *




class TopicModelForm(forms.ModelForm):
    reemail = forms.EmailField()
    botcatcher = forms.CharField(widget=forms.HiddenInput,required=False)
    class Meta:
        model = Topic
        fields = '__all__'
    def clean(self):
        e = self.cleaned_data['email']
        re = self.cleaned_data['reemail']
        if e!=re:
            raise forms.ValidationError('not matched email')
    def clean_botcatcher(self):
        bat = self.cleaned_data['botcatcher']
        if len(bat) > 0:
            raise forms.ValidationError('invalide')