import goku_classe1 as gc
import requests as rq

class Repositorio:
    def __init__(self):
        self.listadetimes=[]

    def criartime(self, id, nome,p1,p2,p3):
        time=gc.Time(id, nome,p1,p2,p3)
        self.listadetimes.append(time)



    def comparar_times(self, id1, id2):
        time1 = self.buscartime(id1)
        time2 = self.buscartime(id2)
        
        if not time1 or not time2:
            return None
        
        if time1.podertotaltime > time2.podertotaltime:
            return f"O time '{time1.nome}' é mais forte! (Ki: {time1.podertotaltime})"
        elif time2.podertotaltime > time1.podertotaltime:
            return f"O time '{time2.nome}' é mais forte! (Ki: {time2.podertotaltime})"
        else:
            return "Empate técnico! Ambos têm o mesmo poder."

    def removertime(self,iddado):
        cont=-1
        for i in self.listadetimes:
            cont+=1
            if i.id==iddado:
                self.listadetimes.pop(cont)
    def buscartime(self,iddado):
        cont=-1
        for i in self.listadetimes:
            cont+=1
            if i.id==iddado:
                return self.listadetimes[cont]
    def editartime(self,iddado,nome,p1,p2,p3):
        cont=-1
        for i in self.listadetimes:
            cont+=1
            if i.id==iddado:
                time=gc.Time(iddado, nome,p1,p2,p3)
                self.listadetimes[cont]=time
                return self.listadetimes[cont]
