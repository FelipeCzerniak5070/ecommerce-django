from django.contrib import admin

from loja.models import Categoria, Produto, ProdutoImagem

# Register your models here.
class ProdutoImagemInline(admin.TabularInline):
    model = ProdutoImagem
    extra = 3

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug']
    prepopulated_fields = {'slug': ('nome',)}

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'preco', 'disponivel', 'criado', 'atualizado']
    list_filter = ['disponivel', 'criado', 'atualizado']
    list_editable = ['preco', 'disponivel']
    prepopulated_fields = {'slug': ('nome',)}
    inlines = [ProdutoImagemInline]