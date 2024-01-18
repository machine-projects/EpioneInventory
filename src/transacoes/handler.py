import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from fornecedores.models import Fornecedores
import inventario
import setores
from setores.models import Setores
from transacoes.models import Status, TipoEntrada, TipoRealocacao, TipoSaida, TipoTransacao, TransacaoInventarioInsumo, TransacaoInventarioAtivo, Transacoes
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
            'tipo_transacao': formdata.tipo_transacao_id or None,
            'tipo_entrada': formdata.tipo_entrada_id or None,
            'tipo_saida': formdata.tipo_saida_id or None,
            'tipo_realocacao': formdata.tipo_realocacao_id or None,
            'status': formdata.status_id or None,
            'setor': formdata.setor_id or None
        }

    def respose(self, transacaosInventarioInsumo):
        result = []
        for transacaoInventarioInsumo in transacaosInventarioInsumo:
            data = {transacaoInventarioInsumo._meta.db_table: transacaoInventarioInsumo.id,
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

    def add_transacao_inventario(self, inventarios, transacao, tipo_transacao):
        list_transacao_inventario = []
        for inventario_obj in inventarios:
            # inventario = Produtos.objects.get(id=inventario_obj.id)
            transacao = Transacoes.objects.get(id=transacao.id)
            transacao_inventario_payload = {
                'transacao':  transacao,
                'inventario': inventario_obj
            }
            if tipo_transacao == 'Insumo':
                transacao_inventario = TransacaoInventarioInsumo.objects.create(
                    **transacao_inventario_payload)
            else:
                transacao_inventario = TransacaoInventarioAtivo.objects.create(
                    **transacao_inventario_payload)
            list_transacao_inventario.append(transacao_inventario)

        return list_transacao_inventario

    def add_inventario(self, data, transacao, tipo_transacao):
        inventario_list = []
        for item_inventario in data:
            produto = Produtos.objects.get(id=item_inventario.get('produto'))
            setor = Setores.objects.get(id=item_inventario.get('setor'))
            fornecedor = Fornecedores.objects.get(
                id=item_inventario.get('fornecedor'))
            custo = item_inventario.get('fornecedor')
            payload_inventario = {
                'produto': produto,
                'setor': setor,
                'fornecedor': fornecedor,
                'custo': custo,
            }

            # Crie cada objeto individualmente
            if tipo_transacao == "Ativo":
                inventario = InventarioAtivo.objects.create(
                    **payload_inventario)
            else:
                inventario = InventarioInsumo.objects.create(
                    **payload_inventario)

             # Adicione o objeto à lista
            inventario_list.append(inventario)
        return self.add_transacao_inventario(inventario_list, transacao, tipo_transacao)

    def add_saida_inventario(self, data, transacao, tipo_transacao):
        inventario_list = []
        for item_inventario in data:
            produto = Produtos.objects.get(id=item_inventario.get('produto'))
            setor = Setores.objects.get(id=item_inventario.get('setor'))
            fornecedor = Fornecedores.objects.get(
                id=item_inventario.get('fornecedor'))
            custo = item_inventario.get('fornecedor')
            payload_inventario = {
                'produto': produto,
                'setor': setor,
                'fornecedor': fornecedor,
                'custo': custo,
            }

            # Crie cada objeto individualmente
            if tipo_transacao == "Ativo":
                inventario = InventarioAtivo.objects.create(
                    **payload_inventario)
            else:
                inventario = InventarioInsumo.objects.create(
                    **payload_inventario)

             # Adicione o objeto à lista
            inventario_list.append(inventario)
        return self.add_transacao_inventario(inventario_list, transacao, tipo_transacao)

    def create_transacao(self, payload, valor_total):
        tipo_transacao = TipoTransacao.objects.get(
            id=payload.get('tipo_transacao'))
        status = Status.objects.get(id=payload.get('status'))
        tipo_entrada = TipoEntrada.objects.get(id=payload.get('tipo_entrada'))
        if payload.get('tipo_realocacao'):
            tipo_realocacao = TipoRealocacao.objects.get(
                id=payload.get('tipo_realocacao'))
        else:
            tipo_realocacao = None
        if payload.get('tipo_saida'):
            tipo_saida = TipoSaida.objects.get(id=payload.get('tipo_saida'))
        else:
            tipo_saida = None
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

    def separar_tipos_protutos(self, payload):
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
        return {"produtos": produtos, "produtos_insumo": produtos_tipo_insumo, "produtos_ativo": produtos_tipo_ativo, 'total_custo': total_custo}

    def add_tipo_entrada(self, payload):
        produtos = self.separar_tipos_protutos(payload)
        transacao = self.create_transacao(payload, produtos['total_custo'])
        if len(produtos['produtos_insumo']):
            result = self.add_inventario(
                produtos['produtos_insumo'], transacao, 'Insumo')
        if len(produtos['produtos_ativo']):
            result = self.add_inventario(
                produtos['produtos_ativo'], transacao, 'Ativo')
        return result

    def add_saida_insumo(self, produtos, transacao, tipo_produto):

        pass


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
                return HandlerResult("Erro ao na transação!", error=True, exception=str(e))
            return HandlerResult("Produtos Adicionados!", self.respose(data))
        else:
            raise 'Tipo de Transação Invalido'

    def remove(self, request):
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
                            "inventario": {"type": "integer"},
                        },
                        "required": ["produto", "setor", "inventario"]
                    }
                }
            },
            "required": ["tipo_transacao", "tipo_saida", "status", "setor", "produtos"]
        }

        validate(instance=payload, schema=schema)
        # Entrada
        if payload.get('tipo_transacao') == 2:
            try:
                produtos = self.separar_tipos_protutos(payload)
                transacao = self.create_transacao(payload, produtos.get('total_custo'))
                produtos_insumo = produtos.get('produtos_insumo')
                insumos_ids = [
                    insumo.get('id')
                    for insumo in produtos_insumo
                ]
                InventarioInsumo.objects.filter(id__in=insumos_ids).update(existencia_produto=0)
                produtos_ativo = produtos.get('produtos_ativo')
                ativos_ids = [
                    ativo.get('id')
                    for ativo in produtos_ativo
                ]
                InventarioAtivo.objects.filter(id__in=ativos_ids).update(existencia_produto=0)
                
                
                #update transacao com produtos
                data = self.add_tipo_entrada(payload)
            except Exception as e:
                return HandlerResult("Erro no tipo de transação!", error=True, exception=str(e))
            return HandlerResult("Produtos Adicionados!", self.respose(data))
        else:
            raise 'Tipo de Transação Invalido'

        # return HandlerResult('', payload_validate)
    # def dtoInventario(self, instace, payload):
    #     if instace.tipo == 'Insumo':
    #         return {'produto': }
    def get_paginate(self, request):
        params = {
            'id': request.GET.get("id", False),
            'tipo_transacao_id': request.GET.get('tipo_transacao', False),
            'tipo_entrada_id': request.GET.get("tipo_entrada", False),
            'tipo_realocacao_id': request.GET.get("tipo_realocacao", False),
            'tipo_saida_id': request.GET.get("tipo_saida", False),
            'setor_id': request.GET.get("setor", False),
            'status_id': request.GET.get("status", False)
        }
        query = {}
        for key in params.keys():
            param = params.get(key)
            if param: query[key]=int(param)
        # if query.get('setor')
        transacao = Transacoes.objects.filter(**query)
        
        page_number = request.GET.get("page", 1)
        paginator = Paginator(transacao, 10)
        
        page_obj = paginator.get_page(page_number)
        transacaos = [
            self._transacoes_dict(transacao)
            for transacao in page_obj
        ]
        produtos = []
        for item in transacaos:
            id = item.get('id')
            if id:
                transacao_inventario_ativo = TransacaoInventarioAtivo.objects.filter(transacao_id=id)
                transacao_inventario_insumo = TransacaoInventarioInsumo.objects.filter(transacao_id=id)
                produtos = [*produtos, *transacao_inventario_ativo, *transacao_inventario_insumo]
        
        print(produtos)
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=transacaos,
                             pagination=paginator)
