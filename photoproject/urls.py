"""
URL configuration for photoproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

# django.contrib.auth を インポート auth_viewという記名で利用する
from django.contrib.auth import views as auth_views

# settingsを追加
from django.conf import settings
# staticを追加
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # photo.urlsへのURLパターン
    path('', include('photo.urls')),

    # accounts.urlsへのURLパターン
    path('', include('accounts.urls')),

    # PasswordResetView = パスワードリセットの申し込みページ
    # 役割 = ユーザーがメールアドレスを入力して「パスワードリセットリンクを送信」する    
    path('password_reset/',
         auth_views.PasswordResetView.as_view(
           template_name = "password_reset.html"),
         name ='password_reset'),
    
    # PasswordResetDoneView = メール送信完了ページ
    # 役割 = 「メールを送りました」という完了メッセージを表示する
    path('password_reset/done/',
         auth_views.PasswordResetDoneView.as_view(
           template_name = "password_reset_sent.html"),
         name ='password_reset_done'),
    
    # PasswordResetConfirmView = パスワードリセットページ
    # 役割 = メール内のリンクをクリックしたあと、「新しいパスワードを入力するフォーム」を表示する
    path('reset/<uidb64>/<token>',
         auth_views.PasswordResetConfirmView.as_view(
           template_name = "password_reset_form.html"),
         name ='password_reset_confirm'),
    
    # PasswordResetCompleteView = パスワードリセット完了ページ
    # 役割 = 「パスワードを変更しました」という完了メッセージを表示する
    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(
           template_name = "password_reset_done.html"),
         name ='password_reset_complete'),
]


# urlpatternsにmediaフォルダーのURLパターンを追加
urlpatterns += static(
   # MEDIA_URL = '/media/'
  settings.MEDIA_URL,
  # MEDIA_ROOTにリダイレクト
  document_root=settings.MEDIA_ROOT
)