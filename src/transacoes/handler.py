import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from transacoes.models import Transacoes
from produtos.models import Produtos
from django.db.models import Q
from anexo.forms import AnexoForm
import json
from jsonschema import validate


class TransacoesHandler():
    def __init__(self):
        pass

    def _transacoes_dict(self, formdata):
        return {
            'id': formdata.id,
            'tipo_transacao': formdata.tipo_transacao.id,
            'tipo_entrada': formdata.tipo_entrada,
            'tipo_saida': formdata.tipo_saida,
            'tipo_realocacao': formdata.tipo_realocacao,
            'status': formdata.status.id,
            'setor': formdata.setor.id,
            "produtos": formdata.produtos
        }

    def add_transacao_insumo(self, payload):
        # Produtos.objects.get
        pass

    def calcula_total_produto(self, payload):
        return len(payload.get('produtos'))

    def add_tipo_entrada(self, payload):
        produtos = []
        produtos_tipo_insumo = []
        produtos_tipo_ativo = []
        for produto_id in payload.get('produtos'):
            produto = Produtos.objects.get(id=produto_id)
            if produto.tipo == "Insumo":
                produtos_tipo_insumo.append(produto)
            elif produto.tipo == "Ativo":
                produtos_tipo_ativo.append(produto)
            produtos.append(produto)

    def add(self, request):
        payload = json.loads(request.body)
        schema = {
            "properties": {
                'tipo_transacao': {'type': 'integer'},
                'tipo_entrada': {'type': ['integer', 'null']},
                'tipo_saida': {'type': ['integer', 'null']},
                'tipo_realocacao': {'type': ['integer', 'null']},
                'status': {'type': 'integer'},
                'setor': {'type': 'integer'},
                "produtos": {
                    "type": "array",

                }
            }

        }
        validate(instance=payload, schema=schema)
        # Entrada
        if payload.get('tipo_transacao') == 1:
            self.add_tipo_entrada(payload)
        # Realocacao
        elif payload.get('tipo_transacao') == 2:
            pass
        # Saida
        elif payload.get('tipo_transacao') == 3:
            pass
        else:
            raise 'Tipo de Transação Invalido'

        # return HandlerResult('', payload_validate)

    def get_paginate(self, request):
        query = Q()
        parameter_mapping = {
            'id': 'id',
            'tipo_transacao': 'tipo_transacao',
            'tipo_entrada': 'tipo_entrada',
            'tipo_saida': 'tipo_saida',
            'tipo_realocacao': 'tipo_realocacao',
            'status': 'status',
            'setor': 'setor',
            'inventario_insumo': 'inventario_insumo',
            'inventario_ativo': 'inventario_ativo',
        }
        for parameter, field in parameter_mapping.items():
            value = request.GET.get(parameter)
            if value is not None:
                query &= Q(**{field: value})
        transacao = Transacoes.objects.filter(query)
        page_number = request.GET.get("page", 1)
        paginator = Paginator(transacao, 10)
        page_obj = paginator.get_page(page_number)
        transacaos = [
            self._transacoes_dict(transacao)
            for transacao in page_obj
        ]
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=transacaos,
                             pagination=paginator)
