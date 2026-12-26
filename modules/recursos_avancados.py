"""Recursos complementares do StructureFrame.

Mantém os módulos legados intactos e fornece catálogo paramétrico de seções,
recuperação de esforços, histórico, persistência e dados de relatório MEF.
Unidades devem ser consistentes com o restante do modelo.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import copy
import numpy as np
from modules.diagrama.diagrama_esforcos import DiagramaEsforcos


@dataclass
class SecaoPropriedade:
    name: str
    A: float
    I: float
    dimensions: dict
    W: float
    Q: float = 0.0
    web_thickness: float = 0.0
    shape: str = "generic"


class SectionCatalog:
    """Catálogo paramétrico de seções; dimensões em uma unidade comum."""
    @staticmethod
    def rectangle(b, h):
        b, h = float(b), float(h)
        if min(b, h) <= 0: raise ValueError("b e h devem ser positivos.")
        A = b * h
        I = (b * h**3) / 12
        return SecaoPropriedade("Retangular", A, I, {"b" : b,"h" : h}, I / (h/2), (b * h ** 2) / 8, b, "rectangle")

    @staticmethod
    def circle(d):
        d = float(d)
        if d <= 0: raise ValueError("d deve ser positivo.")
        A = (np.pi * d ** 2)/ 4; I = (np.pi * d ** 4) / 64
        return SecaoPropriedade("Circular maciça", A, I, {"d":d}, I/(d/2), 2*d**3/3, np.pi*d/4, "circle")

    @staticmethod
    def hollow_circle(D, t):
        D,t=float(D),float(t); d=D-2*t
        if D<=0 or t<=0 or d<=0: raise ValueError("Exige D > 2t > 0.")
        A=np.pi*(D**2-d**2)/4; I=np.pi*(D**4-d**4)/64
        return SecaoPropriedade("Circular vazada",A,I,{"D":D,"t":t,"d":d},I/(D/2),0,t,"tube")

    @staticmethod
    def i_section(h, bf, tf, tw):
        h,bf,tf,tw=map(float,(h,bf,tf,tw))
        if min(h,bf,tf,tw)<=0 or 2*tf>=h or tw>=bf:
            raise ValueError("Dimensões inválidas para perfil I.")
        hw=h-2*tf
        A=2*bf*tf+hw*tw
        I=2*(bf*tf**3/12+bf*tf*(h/2-tf/2)**2)+tw*hw**3/12
        Q=bf*tf*(h/2-tf/2)+(tw*hw/2)*(hw/4)
        return SecaoPropriedade("Perfil I",A,I,{"h":h,"bf":bf,"tf":tf,"tw":tw},I/(h/2),Q,tw,"i")

    @staticmethod
    def channel(h, bf, tf, tw):
        s=SectionCatalog.i_section(h,bf,tf,tw)
        # canal U: uma mesa superior e inferior e alma lateral
        A=2*bf*tf+(h-2*tf)*tw
        # centroide x deslocado; Ix sobre eixo horizontal permanece igual ao I de perfil I
        return SecaoPropriedade("Perfil U/C",A,s.I,{"h":h,"bf":bf,"tf":tf,"tw":tw},s.I/(h/2),s.Q,tw,"channel")

    @staticmethod
    def angle(a, b, t):
        a,b,t=map(float,(a,b,t))
        if min(a,b,t)<=0 or t>=min(a,b): raise ValueError("Dimensões inválidas para cantoneira.")
        A=a*t+b*t-t*t
        # Aproximação por composição de retângulos, eixo horizontal passando pelo centroide.
        parts=[(a*t, a/2, t/2),(b*t,t/2,b/2),(t*t,t/2,t/2)]
        xbar=sum(Ai*x for Ai,x,y in parts)/A
        ybar=sum(Ai*y for Ai,x,y in parts)/A
        Ix=sum((w*hh**3/12+Ai*(y-ybar)**2) for Ai,w,hh,x,y in
               [(a*t,a,t,a/2,t/2),(b*t,t,b,t/2,b/2),(t*t,t,t,t/2,t/2)]) # estimativa geométrica
        return SecaoPropriedade("Cantoneira L",A,max(Ix,1e-12),{"a":a,"b":b,"t":t,"xbar":xbar,"ybar":ybar},max(Ix,1e-12)/max(a,b),0,t,"angle")

    @classmethod
    def build(cls, kind, **p):
        methods={"retangular":cls.rectangle,"circular":cls.circle,
                 "circular vazada":cls.hollow_circle,"perfil i":cls.i_section,
                 "perfil u/c":cls.channel,"cantoneira":cls.angle}
        key=kind.strip().lower()
        if key not in methods: raise ValueError(f"Seção não cadastrada: {kind}")
        return methods[key](**p)

def calcular_secao_tensao(section: SecaoPropriedade, N, V, M, y=0.0, theta_deg=0.0):
    """Tensões de flexão e cisalhamento aproximadas no eixo principal da seção.
    Para I/U usa fluxo de cisalhamento simplificado na alma; validar fora do TCC.
    """
    A,I=section.A,section.I
    if A<=0 or I<=0: raise ValueError("A e I devem ser positivos.")
    h=float(section.dimensions.get("h",section.dimensions.get("d",0)))
    if section.shape=="rectangle":
        b=section.dimensions["b"]; h=section.dimensions["h"]
        tau=1.5*V/A*(1-4*y*y/h**2)
    elif section.shape in ("i","channel"):
        tau=V*section.Q/(I*section.web_thickness) if section.web_thickness else 0.0
    elif section.shape=="circle":
        R=section.dimensions["d"]/2
        tau=4*V/(3*A)*(1-(y/R)**2)**0.5 if abs(y)<=R else 0.0
    elif section.shape=="tube":
        tau=V/A
    else:
        tau=V/A
    sx = (N / A) - (M * y) / I
    sy = 0.0
    th=np.radians(2*float(theta_deg))
    avg=(sx+sy)/2; 
    half=(sx-sy)/2
    sxp=avg+half*np.cos(th)+tau*np.sin(th)
    syp=avg-half*np.cos(th)-tau*np.sin(th)
    txyp=-half*np.sin(th)+tau*np.cos(th)
    R=float(np.hypot(half,tau))
    return {"N":N,"V":V,"M":M,"sx":float(sx),"sy":sy,"txy":float(tau),
            "s1":float(avg+R),"s2":float(avg-R),"tau_max":R,
            "theta_p":float(.5*np.degrees(np.arctan2(2*tau,sx-sy))),
            "sxp":float(sxp),"syp":float(syp),"txyp":float(txyp),
            "media":float(avg),"raio":R,"tau_max_plano":R}


class UndoRedo:
    """Histórico de snapshots de estado lógico (sem artistas Matplotlib)."""
    def __init__(self, limit=100):
        self.limit=limit; self.undo_stack=[]; self.redo_stack=[]
    def checkpoint(self, state):
        self.undo_stack.append(copy.deepcopy(state))
        self.undo_stack=self.undo_stack[-self.limit:]; self.redo_stack.clear()
    def undo(self, current):
        if not self.undo_stack: return None
        self.redo_stack.append(copy.deepcopy(current))
        return self.undo_stack.pop()
    def redo(self, current):
        if not self.redo_stack: return None
        self.undo_stack.append(copy.deepcopy(current))
        return self.redo_stack.pop()


def _plain(value):
    if isinstance(value,np.ndarray): return value.tolist()
    if isinstance(value,dict): return {str(k):_plain(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [_plain(v) for v in value]
    if isinstance(value,(str,int,float,bool)) or value is None: return value
    if hasattr(value,"__dict__"): return {k:_plain(v) for k,v in value.__dict__.items() if not k.startswith("_")}
    return repr(value)


def save_model_json(model, path):
    """Salva estado estrutural e propriedades principais em JSON."""
    payload={"version":1,"nodes":_plain(model.no.CoordNo),"positions":_plain(model.no.pos),
             "elements":_plain(model.elem.elem),"supports":_plain(model.apoio.apoios),
             "restrictions":_plain(model.no.restricao),"nodal_loads":_plain(model.no.forca_no),
             "distributed_loads":_plain(model.carga_distribuida.carregamento),
             "sections":_plain(model.prop_secao.__dict__),
             "materials":_plain(model.prop_elem.__dict__)}
    Path(path).write_text(json.dumps(payload,indent=2,ensure_ascii=False),encoding="utf-8")
    return Path(path)


def calculate_section_stress(section, N, V, M, y=0.0, theta_deg=0.0):
    """Alias em inglês mantido para compatibilidade com integrações antigas."""
    return calcular_secao_tensao(section, N, V, M, y, theta_deg)

def mohr_values(sx, sy, txy, theta_deg):
    th=np.radians(2*theta_deg); avg=(sx+sy)/2; half=(sx-sy)/2
    return avg+half*np.cos(th)+txy*np.sin(th), -half*np.sin(th)+txy*np.cos(th)


def load_model_json(path):
    # """Reconstrói um ModeloEstrutural salvo por save_model_json."""
    # from model.estrutura import ModeloEstrutural
    # data=json.loads(Path(path).read_text(encoding="utf-8"))
    # if data.get("version") != 1: raise ValueError("Versão de arquivo não suportada.")
    # model=ModeloEstrutural()
    # for xy in data["nodes"]:
    #     model.no.no(float(xy[0]),float(xy[1]))
    # # Restaura as restrições por grau de liberdade.
    # restrictions=data.get("restrictions",[])
    # if len(restrictions)==len(model.no.restricao):
    #     model.no.restricao=[int(v) for v in restrictions]
    # for key,pair in data.get("elements",{}).items():
    #     model.elem.elemento(int(pair[0]),int(pair[1]))
    # model.apoio.apoios={int(k):v for k,v in data.get("supports",{}).items()}
    # model.no.forca_no=[ [float(v[0])] if isinstance(v,list) else [float(v)] for v in data.get("nodal_loads",model.no.forca_no)]
    # loads=data.get("distributed_loads",{})
    # for key,load in loads.items():
    #     model.carga_distribuida.carga_dist(int(key),*load[:1],*map(float,load[1:]))
    # sections=data.get("sections",{})
    # sec_e=sections.get("secao_elem",{})
    # sec_d=sections.get("dict_secao",{})
    # model.prop_secao.secao_elem={int(k):v for k,v in sec_e.items()}
    # model.prop_secao.dict_secao={int(k):v for k,v in sec_d.items()}
    # materials=data.get("materials",{}).get("prop_elem",{})
    # model.prop_elem.prop_elem={int(k):float(v) for k,v in materials.items()}
    # return model
    pass


def plot_mohr_interactive(stress, parent=None):
    """Abre círculo de Mohr com slider angular em graus."""
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider
    sx,sy,txy=stress["sx"],stress.get("sy",0.0),stress["txy"]
    center=(sx+sy)/2; radius=float(np.hypot((sx-sy)/2,txy))
    fig,ax=plt.subplots(figsize=(8,6))
    fig.subplots_adjust(bottom=.22)
    ang=np.linspace(0,2*np.pi,361)
    ax.plot(center+radius*np.cos(ang),radius*np.sin(ang),label="Círculo de Mohr")
    ax.axhline(0,color="black",linewidth=.8); ax.axvline(0,color="black",linewidth=.8)
    ax.plot([sx,sy],[txy,-txy],"o",label="Estados nas faces")
    point,=ax.plot([],[],"ro",label="Estado transformado")
    slider_ax=fig.add_axes([.2,.08,.6,.04])
    slider=Slider(slider_ax,"Ângulo θ (graus)",-180,180,valinit=0)
    def update(value):
        th=np.radians(2*value)
        xx=center+(sx-sy)/2*np.cos(th)+txy*np.sin(th)
        yy=-(sx-sy)/2*np.sin(th)+txy*np.cos(th)
        point.set_data([xx],[yy])
        ax.set_title(f"θ = {value:.1f}° | σθ = {xx:.5g} | τθ = {yy:.5g}")
        fig.canvas.draw_idle()
    slider.on_changed(update); update(0)
    ax.set_xlabel("Tensão normal"); ax.set_ylabel("Tensão de cisalhamento")
    ax.grid(True); ax.axis("equal"); ax.legend()
    plt.show()
    return fig,slider