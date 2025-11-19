from django.db import models

# accountsアプリのmodels.pyからCustomUserクラスを読み込む
from accounts.models import CustomUser

'''
投稿する写真のカテゴリを管理するモデル
'''
class Category(models.Model):
    #カテゴリという項目のフィールド
    #CharField = 短いテキストで使用
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20
    )
    
    '''
    __str__：オブジェクトを文字列に変換して返す
    
    Returns(str):カテゴリ名
    '''
    def __str__(self):
        return self.title


'''
投稿されたデータを管理するモデル
'''
class PhotoPost(models.Model):
    # CustomUserモデル(のuser_id)とPhotoPostモデルを
    # 1対多の関係で結び付ける
    # CustomUserが親でPhotoPostが子の関係となる
    
    #ユーザーという項目のフィールド
    #ForeignKey = 他のテーブルと関係を作るためのフィールド
    #CustomUser と関係を作る
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        
        #CASCADE：削除するフィールドに紐付いたフィールドの値もすべて削除します。
        on_delete=models.CASCADE
    )

    #カテゴリという項目のフィールド
    #ForeignKey = 他のテーブルと関係を作るためのフィールド
    #Category と関係を作る
    category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',

        # カテゴリに関連付けられた投稿データが存在する場合は
        # そのカテゴリを削除できないようにする
        on_delete=models.PROTECT
    )
    
    
    #タイトルという項目のフィールド
    #CharField = 短いテキストで使用
    title = models.CharField(
        verbose_name='タイトル',
        max_length=200 
    )

    #コメントという項目のフィールド
    #TextField = 長めのテキストで使用
    comment = models.TextField(
        verbose_name='コメント',
    )

    #イメージ1という項目のフィールド
    #ImageField = 画像ファイルをアップロード・保存するためのフィールド
    image1 = models.ImageField(
        verbose_name='イメージ1',
    
        #upload_to = 保存するフォルダ
        upload_to = 'photos' 
    )

    #イメージ2という項目のフィールド
    #ImageField = 画像ファイルをアップロード・保存するためのフィールド
    image2 = models.ImageField(
        verbose_name='イメージ2',
    
        #upload_to = 保存するフォルダ
        upload_to = 'photos', 
    
        #入力が空欄でもOK → 必須項目ではない
        blank=True, 

        #DBのデータにNULLを保存できる
        null=True             
    )
    
    #投稿日時という項目のフィールド
    #DateTimeField = 日付と時間の両方
    #DateField = 日付のみ
    posted_at = models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True
    )
    
    '''
    __str__：オブジェクトを文字列に変換して返す
    
    Returns(str):カテゴリ名
    '''
    def __str__(self):
        return self.title