from modules.no import no_

class Apoio:
    def __init__(self, apoios=None, *, nos=None):
        self.nos = no_ if nos is None else nos
        self.apoios = {} if apoios is None else apoios

    def rolete_hoz(self, no_id):

        coord_x = self.nos.pos[no_id][0]
        coord_y = self.nos.pos[no_id][1]

        for i in range(len(self.nos.CoordNo)):
            if self.nos.CoordNo[i][0] == coord_x and self.nos.CoordNo[i][1] == coord_y:
                self.nos.restricao[3*i + 1] = 1

        self.apoios[no_id] = 'móvel' #[ 0 1 0]
    def rolete_vert(self, no_id):

        coord_x = self.nos.pos[no_id][0]
        coord_y = self.nos.pos[no_id][1]

        for i in range(len(self.nos.CoordNo)):
            if self.nos.CoordNo[i][0] == coord_x and self.nos.CoordNo[i][1] == coord_y:
                self.nos.restricao[3*i] = 1

        self.apoios[no_id] = 'móvel' #[ 0 1 0]

    def pino(self, no_id):

        coord_x = self.nos.pos[no_id][0]
        coord_y = self.nos.pos[no_id][1]

        for i in range(len(self.nos.CoordNo)):
            if self.nos.CoordNo[i][0] == coord_x and self.nos.CoordNo[i][1] == coord_y:
                self.nos.restricao[3 * i] = 1
                self.nos.restricao[3 * i + 1] = 1

        self.apoios[no_id] = 'fixo' #[1 1 0]

    def engaste(self, no_id):
        
        coord_x = self.nos.pos[no_id][0]
        coord_y = self.nos.pos[no_id][1]

        for i in range(len(self.nos.CoordNo)):
            if self.nos.CoordNo[i][0] == coord_x and self.nos.CoordNo[i][1] == coord_y:
                self.nos.restricao[3*i] = 1
                self.nos.restricao[3*i + 1] = 1
                self.nos.restricao[3*i + 2] = 1

        self.apoios[no_id] = 'engaste' #[1 1 1]
    
    def resetar_apoios(self):
        self.apoios.clear()
    
    def remover_apoio(self, no_id):
        if no_id in self.apoios:
            del self.apoios[no_id]

apoio = Apoio()