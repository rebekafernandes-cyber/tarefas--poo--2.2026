from pathlib import Path
import json

class DAO:
    def __init__(self, arquivo, classe):
        self.__arquivo = Path(__file__).resolve().parent.parent / "arquivosJSON" / arquivo
        self.__classe = classe
        self._objetos = []

    def __abrir(self):
        self._objetos = []
        arquivo = open(self.__arquivo, mode="r")
        objetos_json = json.load(arquivo)      # lista de dicionários
        for obj in objetos_json:               # cada objeto é um dicionário  
            self._objetos.append(self.__classe.from_json(obj))
        arquivo.close()
    def __salvar(self):
        self.__arquivo.parent.mkdir(parents=True, exist_ok=True)

        with self.__arquivo.open('w', encoding='utf-8') as f:
            json.dump(
                [obj.to_json() for obj in self._objetos],
                f,
                ensure_ascii=False,
                indent=2
            )

    def inserir(self, obj):
        self.__abrir()

        proximo = max(
            (x.get_id() for x in self._objetos),
            default=0
        ) + 1

        obj.set_id(proximo)
        self._objetos.append(obj)
        self.__salvar()

        return obj

    def listar(self):
        self.__abrir()
        return self._objetos

    def listar_id(self, id):
        return next(
            (obj for obj in self.listar() 
             if obj.get_id() == int(id)),
            None
        )

    def atualizar(self, obj):
        self.__abrir()

        for i, atual in enumerate(self._objetos):
            if atual.get_id() == obj.get_id():
                self._objetos[i] = obj
                self.__salvar()
                return obj

        raise ValueError('Registro não encontrado.')

    def excluir(self, id):
        self.__abrir()

        self._objetos = [
            obj for obj in self._objetos
            if obj.get_id() != int(id)
        ]

        self.__salvar()