import requests as rq
def converter_grande_numero(texto):
    if not texto: return 0
    
    escalas = {
        'thousand': 10**3, 'million': 10**6, 'billion': 10**9,
        'trillion': 10**12, 'quadrillion': 10**15, 'quintillion': 10**18,
        'sextillion': 10**21, 'septillion': 10**24, 'octillion': 10**27,
        'nonillion': 10**30, 'decillion': 10**33
    }
    
    partes = texto.lower().strip().split()

    
    if len(partes) > 1:
        valor = float(partes[0]) 
        sufixo = partes[1]
        return int(valor * escalas.get(sufixo, 1))

    
    else:
        
        limpo = partes[0].replace('.', '')
        return int(limpo)
class Time:
    def __init__(self, id, nome, p1, p2, p3):
        self.id = id
        self.nome = nome
        self.podertotaltime = 0
        
        self.p1 = f'https://dragonball-api.com/api/characters?name={p1}'
        self.p2 = f'https://dragonball-api.com/api/characters?name={p2}'
        self.p3 = f'https://dragonball-api.com/api/characters?name={p3}'
        
        self.data1 = rq.get(self.p1).json()
        self.data2 = rq.get(self.p2).json()
        self.data3 = rq.get(self.p3).json()

        def converter_ki(texto):
            if not texto: return 0
            escalas = {
                'thousand': 10**3, 'million': 10**6, 'billion': 10**9,
                'trillion': 10**12, 'quadrillion': 10**15, 'quintillion': 10**18,
                'sextillion': 10**21, 'septillion': 10**24, 'octillion': 10**27
            }
            partes = texto.lower().strip().split()
            
            if len(partes) > 1:
                return int(float(partes[0]) * escalas.get(partes[1], 1))
            else: 
                return int(partes[0].replace('.', ''))


        self.valor_inteiro1 = converter_ki(self.data1[0]['maxKi'])
        self.valor_inteiro2 = converter_ki(self.data2[0]['maxKi'])
        self.valor_inteiro3 = converter_ki(self.data3[0]['maxKi'])
        
        self.podertotaltime = self.valor_inteiro1 + self.valor_inteiro2 + self.valor_inteiro3

    def __str__(self):
        return (f"ID time: {self.id}, Nome time: {self.nome}, Total ki: {self.podertotaltime} "
                f"personagens: {self.data1[0]['name']}, {self.data2[0]['name']}, {self.data3[0]['name']}")

