from django.shortcuts import render
from django.views.generic import CreateView, TemplateView
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

class SignUpView(CreateView):
  '''
  サインアップページのビュー
  '''
  # forms.pyで定義したフォームのクラス
  form_class = CustomUserCreationForm

  # 使用するテンプレート
  template_name = "signup.html"
  
  # サインアップ完了後のリダイレクト先のURL
  success_url = reverse_lazy('accounts:signup_success')

  def form_valid(self, form):
    '''
    CreateViewクラスのform_valid()をオーバーライド
    
    フォームのバリデーションを通過したときに呼ばれる
    フォームデータの登録を行う
    
    parameters:
      form(django.forms.Form):
        form_classに格納されているCustomUserCreationFormオブジェクト
    Return:
      HttpResponseRedirectオブジェクト:
        スーパークラスのform_valid()の戻り値を返すことで、
        success_urlで設定されているURLにリダイレクトさせる
    '''
    # フォームに入力された値をデータベースに保存
    user = form.save()
    
    # 保存したユーザーをビューインスタンスの属性に保持
    # これがないと上手くリダイレクトされないので必要
    self.object = user
    
    # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
    return super().form_valid(form)

class SignUpSuccessView(TemplateView):
  '''
  サインアップ成功ページのビュー
  '''

  # 使用するテンプレート
  template_name = "signup_success.html"