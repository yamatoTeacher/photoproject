from django.shortcuts import render

# TemplateView = テンプレートを読み込んでHTMLドキュメントを生成
# ListView = モデルのデータを一覧で表示
from django.views.generic import TemplateView, ListView

# CreateView = モデルのデータを作成
from django.views.generic import CreateView

# reverse_lazy = リダイレクト先の指定
from django.urls import reverse_lazy

# forms.pyからPhotoPostFormクラスをインポート
from .forms import PhotoPostForm

# method_decorator = クラスベースビューのメソッドに使えるように変換
from django.utils.decorators import method_decorator

# login_required = ログインしていないユーザーをログインページへリダイレクト
from django.contrib.auth.decorators import login_required

# models.pyからPhotoPostクラスを読み込み
from .models import PhotoPost

# DetailView = モデルのデータの詳細を表示
from django.views.generic import DetailView

# DeleteView = モデルのデータを削除
from django.views.generic import DeleteView

class IndexView(ListView):
    '''
    トップページのビュー
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'

    # モデルBlogPostのオブジェクトにorder_by()を適用して
    # -がついているので投稿日時の降順で並べ替える
    queryset = PhotoPost.objects.order_by('-posted_at')

    # 1ページに表示するレコードの件数
    paginate_by = 9

# デコレーターにより、CreatePhotoViewへのアクセスはログインユーザーに限定される
# ログイン状態でなければsettings.pyのLOGIN_URLにリダイレクトされる
@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    '''
    写真投稿ページのビュー
    
    PhotoPostFormで定義されているモデルとフィールドと連携して
    投稿データをデータベースに登録する
    
    Attributes:
      form_class: モデルとフィールドが登録されたフォームクラス
      template_name: レンダリングするテンプレート
      success_url: データベスへの登録完了後のリダイレクト先
    '''
    # forms.pyのPhotoPostFormをフォームクラスとして登録
    form_class = PhotoPostForm

    # レンダリングするテンプレート
    template_name = "post_photo.html"
    
    # フォームデータ登録完了後のリダイレクト先
    success_url = reverse_lazy('photo:post_done')

    def form_valid(self, form):
        '''CreateViewクラスのform_valid()をオーバーライド
        
        フォームのバリデーションを通過したときに呼ばれる
        フォームデータの登録をここで行う
        
        parameters:
          form(django.forms.Form):
            form_classに格納されているPhotoPostFormオブジェクト
        Return:
          HttpResponseRedirectオブジェクト:
            スーパークラスのform_valid()の戻り値を返すことで、
            success_urlで設定されているURLにリダイレクトさせる
        '''
        # commit=FalseにしてPOSTされたデータを取得
        # まだ保存していない
        postdata = form.save(commit=False)

        # ログインしているユーザー情報を取得
        # 誰が投稿したのかをデータに紐づけ
        postdata.user = self.request.user

        # 投稿データをデータベースに登録
        postdata.save()

        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    '''
    投稿完了ページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
    '''
    # index.htmlをレンダリングする
    template_name ='post_success.html'

class CategoryView(ListView):
    '''
    カテゴリページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'

    # 1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
      '''
      クエリを実行する
      
      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する
      
      Returns:
        クエリによって取得されたレコード
      '''     
      # self.kwargsでURLパラメータからカテゴリIDを取得
      # /category/3/ から
      # {'category': 3} 辞書で取得
      # self.kwargs['category'] でID:3を返す
      category_id = self.kwargs['category']

      # filter(フィールド名=id)で絞り込む
      categories = PhotoPost.objects.filter(category=category_id).order_by('-posted_at')

      # クエリによって取得されたレコードを返す
      return categories
    
class UserView(ListView):
    '''
    ユーザーの投稿一覧ページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'
    
    # 1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
      '''
      クエリを実行する
      
      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する
      
      Returns:
        クエリによって取得されたレコード
      '''
      # self.kwargsでURLパラメータからユーザーIDを取得
      # /user/3/ から
      # {'user': 3} 辞書で取得
      # self.kwargs['user'] でID:3を返す
      user_id = self.kwargs['user']

      # filter(フィールド名=id)で絞り込む
      user_list = PhotoPost.objects.filter(user=user_id).order_by('-posted_at')

      # クエリによって取得されたレコードを返す
      return user_list

class DetailView(DetailView):
    '''
    詳細ページのビュー
    
    投稿記事の詳細を表示するのでDetailViewを継承する
     Attributes:
      template_name: レンダリングするテンプレート
      model: モデルのクラス
    '''
    # post.htmlをレンダリングする
    template_name ='detail.html'

    # クラス変数modelにモデルBlogPostを設定
    model = PhotoPost

class MypageView(ListView):
    '''
    マイページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
    '''
    # mypage.htmlをレンダリングする
    template_name ='mypage.html'
    
    # 1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
      '''
      クエリを実行する
      
      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する
      
      Returns:
        クエリによって取得されたレコード
      '''
      # 現在ログインしているユーザー名はHttpRequest.userに格納されている
      # filter(userフィールド=userオブジェクト)で絞り込む
      queryset = PhotoPost.objects.filter(
        user=self.request.user).order_by('-posted_at')
      
      # クエリによって取得されたレコードを返す
      return queryset
  
class PhotoDeleteView(DeleteView):
    '''
    レコードの削除を行うビュー
    
    Attributes:
      model: モデル
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
      success_url: 削除完了後のリダイレクト先のURL
    '''
    # 操作の対象はPhotoPostモデル
    model = PhotoPost

    # photo_delete.htmlをレンダリングする
    template_name ='photo_delete.html'
    
    # 処理完了後にマイページにリダイレクト
    success_url = reverse_lazy('photo:mypage')

    def delete(self, request, *args, **kwargs):
        '''
        レコードの削除を行う
        
        Parameters:
        self: PhotoDeleteViewオブジェクト
        request: WSGIRequest(HttpRequest)オブジェクト
        args: 引数として渡される辞書(dict)
        kwargs: キーワード付きの辞書(dict)
                {'pk': 21}のようにレコードのidが渡される
        
        Returns:
        HttpResponseRedirect(success_url)を返して
        success_urlにリダイレクト
        '''
        # スーパークラスのdelete()を実行
        return super().delete(request, *args, **kwargs)