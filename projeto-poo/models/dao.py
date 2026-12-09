from pathlib import Path
import json

class DAO:
    def __init__(self, arquivo, classe):
        self.__arquivo = arquivo
        self.__classe = classe
        self._objetos = []
    def inserir(self, obj):
        self.__abrir()
        id = 0
        if len(self._objetos) != 0:
            id = max(self._objetos, key = lambda x : x.get_id()).get_id()
        obj.set_id(id + 1)    
        self._objetos.append(obj)
        self.__salvar()
    def listar(self):
        self.__abrir()
        return self._objetos
    def listar_id(self, id):
        self.__abrir()
        for obj in self._objetos:
            if obj.get_id() == id: return obj
        return None
    def atualizar(self, obj):
        aux = self.listar_id(obj.get_id())
        if aux != None:
            self._objetos.remove(aux)
            self._objetos.append(obj)
            self.__salvar()
    def excluir(self, id):
        aux = self.listar_id(id)
        if aux != None:
            self._objetos.remove(aux)
            self.__salvar()
    
    def __abrir(self):
        self._objetos = []
        arquivo = open(self.__arquivo, mode="r")
        objetos_json = json.load(arquivo)      # lista de dicionários
        for obj in objetos_json:               # cada objeto é um dicionário  
            self._objetos.append(self.__classe.from_json(obj))
        arquivo.close()
    def __salvar(self):
      self._objetos = []
      try:
            with open(self.__arquivo, mode="r", encoding="utf-8") as arquivo:
                list_dic = json.load(arquivo)

                for dic in list_dic:
                    obj = self.__classe.from_json(dic)
                    self._objetos.append(obj)

      except FileNotFoundError:
          self._objetos = []