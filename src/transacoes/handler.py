import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from fornecedores.models import Fornecedores
import inventario
import setores
from setores.models import Setores
from transacoes.models import Status, TipoEntrada, TipoRealocacao, TipoSaida, TipoTransacao, TransacaoInventarioInsumo, Transacoes
from produtos.models import Produtos
from django.db.models import Q
from anexo.forms import AnexoForm
import json
from jsonschema import validate
from inventario.models import InventarioAtivo, InventarioInsumo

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
        
    def respose(self, transacaosInventarioInsumo):
        result = []
        for transacaoInventarioInsumo in transacaosInventarioInsumo:
            data = {'transacao_inventario_insumo_id': transacaoInventarioInsumo.id,
            'transacao_id': transacaoInventarioInsumo.transacao_id,
             'inventario': {
            'fornecedor_id': transacaoInventarioInsumo.inventario.fornecedor_id,
            'custo': transacaoInventarioInsumo.inventario.custo,
            'fornecedor_id': transacaoInventarioInsumo.inventario.fornecedor_id,
            'setor_id': transacaoInventarioInsumo.inventario.setor_id
            }
             }
            result.append(data)
        return result
        
    def add_transacao_inventario_insumo(self, inventario_insumos, transacao):
        list_transacao_inventario_insumo = []
        for inventario_insumo_obj in inventario_insumos:
            # inventario_insumo = Produtos.objects.get(id=inventario_insumo_obj.id)
            transacao =  Transacoes.objects.get(id=transacao.id)
            transacao_inventario_insumo_payload = {
                'transacao':  transacao,
                'inventario': inventario_insumo_obj
            }
            transacao_inventario_insumo = TransacaoInventarioInsumo.objects.create(**transacao_inventario_insumo_payload)
            list_transacao_inventario_insumo.append(transacao_inventario_insumo)
        
        return list_transacao_inventario_insumo
    
    def add_transacao_insumo(self, data, transacao):
        inventario_insumos = []
        for item_inventario in data:
            produto = Produtos.objects.get(id=item_inventario.get('produto'))
            setor = Setores.objects.get(id=item_inventario.get('setor'))
            fornecedor = Fornecedores.objects.get(id=item_inventario.get('fornecedor'))
            custo = item_inventario.get('fornecedor')
            payload_inventario_insumo = {
                'produto': produto,
                'setor': setor,
                'fornecedor': fornecedor,
                'custo': custo,
            }
            
            # Crie cada objeto individualmente
            inventario_insumo = InventarioInsumo.objects.create(**payload_inventario_insumo)
            
             # Adicione o objeto à lista
            inventario_insumos.append(inventario_insumo)
        return self.add_transacao_inventario_insumo(inventario_insumos, transacao)
    
    def add_transacao_ativo(self, data, transacao):
        inventario_ativos = []
        for item_inventario in data:
            inventario_ativo = InventarioAtivo.objects.add(item_inventario)
            inventario_ativos.append(inventario_ativo)
        return inventario_ativos


    def create_transacao(self, payload, valor_total):
        tipo_transacao = TipoTransacao.objects.get(id=payload.get('tipo_transacao'))
        status = Status.objects.get(id=payload.get('status'))
        tipo_entrada = TipoEntrada.objects.get(id=payload.get('tipo_entrada'))
        if  payload.get('tipo_realocacao'):
            tipo_realocacao = TipoRealocacao.objects.get(id=payload.get('tipo_realocacao'))
        else: tipo_realocacao = None
        if payload.get('tipo_saida'):
            tipo_saida = TipoSaida.objects.get(id=payload.get('tipo_saida'))
        else: tipo_saida = None
        setor = Setores.objects.get(id=payload.get('setor'))
        
        dto = {
        'valor_total': valor_total,
        'tipo_transacao': tipo_transacao,
        'status': status,
        'tipo_entrada': tipo_entrada,
        'tipo_realocacao': tipo_realocacao,
        'tipo_saida': tipo_saida,
        'setor': setor,
    }
        return Transacoes.objects.create(**dto)
        
        
    def add_tipo_entrada(self, payload):
        produtos = []
        produtos_tipo_insumo = []
        produtos_tipo_ativo = []
        total_custo = 0
        for produto_payload in payload.get('produtos'):
            produto = Produtos.objects.get(id=produto_payload.get('produto'))

            total_custo += produto_payload.get('custo')
            if produto.tipo == "Insumo":
                produtos_tipo_insumo.append(produto_payload)
            elif produto.tipo == "Ativo":
                produtos_tipo_ativo.append(produto_payload)
            produtos.append(produto)

        transacao = self.create_transacao(payload, total_custo)
        if len(produtos_tipo_insumo):
            result = self.add_transacao_insumo(produtos_tipo_insumo, transacao)
            
        if len(produtos_tipo_ativo):
            result = self.add_transacao_ativo(produtos_tipo_ativo, transacao)
        return result        
        

    def add(self, request):
        payload = json.loads(request.body)
        schema = {
  "type": "object",
  "properties": {
    "tipo_transacao": {"type": "integer"},
    "tipo_entrada": {"type": ["integer", "null"]},
    "tipo_saida": {"type": ["integer", "null"]},
    "tipo_realocacao": {"type": ["integer", "null"]},
    "status": {"type": "integer"},
    "setor": {"type": "integer"},
    "produtos": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "produto": {"type": "integer"},
          "setor": {"type": "integer"},
          "fornecedor": {"type": "integer"},
          "custo": {"type": "number"},
          
          "numero_serie": {"type": ["string", "null"]},
          "numero_patrimonio": {"type": ["string", "null"]},
          "numero_anotacao": {"type": ["string", "null"]},
          
        },
        "required": ["produto", "custo", "setor", "fornecedor"]
      }
    }
  },
  "required": ["tipo_transacao", "status", "setor", "produtos"]
}

        validate(instance=payload, schema=schema)
        # Entrada
        if payload.get('tipo_transacao') == 1:
            try:
                data = self.add_tipo_entrada(payload)
            except Exception as e:
                return HandlerResult("Erro ao na transação!", error=True,exception=str(e))
            return HandlerResult("Produtos Adicionados!", self.respose(data))
        # Realocacao
        elif payload.get('tipo_transacao') == 2:
            pass
        # Saida
        elif payload.get('tipo_transacao') == 3:
            pass
        else:
            raise 'Tipo de Transação Invalido'

        # return HandlerResult('', payload_validate)
    # def dtoInventario(self, instace, payload):
    #     if instace.tipo == 'Insumo':
    #         return {'produto': }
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
