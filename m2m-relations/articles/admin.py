from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        """Проверка, что указан ровно один основной раздел"""
        main_count = 0
        has_tags = False
        
        for form in self.forms:
            # Пропускаем формы, помеченные на удаление или пустые
            if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                has_tags = True
                if form.cleaned_data.get('is_main'):
                    main_count += 1
        
        # Проверяем только если есть хотя бы один тег
        if has_tags:
            if main_count == 0:
                raise ValidationError('Укажите основной раздел')
            elif main_count > 1:
                raise ValidationError('Основным может быть только один раздел')
        
        return super().clean()


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at', 'get_tags')
    list_filter = ('published_at',)
    inlines = [ScopeInline]
    
    def get_tags(self, obj):
        return ", ".join([scope.tag.name for scope in obj.scopes.all()])
    get_tags.short_description = 'Теги'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_articles_count')
    
    def get_articles_count(self, obj):
        return obj.articles.count()
    get_articles_count.short_description = 'Количество статей'
