import pandas as pd
import numpy as np
import folium
from flask import Flask, render_template_string
from dataclasses import dataclass
from typing import List, Dict, Literal, TypedDict, Optional

# ==============================================================================
# 1. DEFINIÇÃO DE TIPOS E MODELOS (Python 3.12+)
# ==============================================================================

# Definindo um tipo literal para os status possíveis (Segurança de Tipo)
NutritionalStatus = Literal["RISCO_ALTO_FERROPRIVA", "ANEMIA_INVESTIGAR", "NORMAL", "FORA_DO_ESCOPO", "ERRO_DADOS"]

@dataclass
class ReferenceValue:
    """Define os cortes de referência para uma faixa etária."""
    min_mo: int
    max_mo: int
    hb_min: float
    vcm_min: float
    label: str

@dataclass
class PatientRecord:
    """Representa um registro único de hemograma ingerido."""
    id: int
    age_months: int
    hb: float
    vcm: float
    region_name: str
    lat: float
    lon: float

class RegionStats(TypedDict):
    """Estrutura para agregação de dados por região."""
    total_kids: int
    risk_cases: int
    risk_percentage: float
    lat: float
    lon: float

# ==============================================================================
# 2. LÓGICA DE NEGÓCIO E DADOS DE REFERÊNCIA
# ==============================================================================

# Tabela de Referência Pediátrica (Constante)
PEDIATRIC_REF_TABLE: List[ReferenceValue] = [
    ReferenceValue(6, 24, 11.0, 70.0, "Lactente"),
    ReferenceValue(25, 60, 11.1, 75.0, "Pré-Escolar"),
    ReferenceValue(61, 144, 11.5, 77.0, "Escolar")
]

class NutritionalSentinel:
    """Classe responsável pela lógica de triagem e análise."""

    @staticmethod
    def analyze_patient(age: int, hb: float, vcm: float) -> NutritionalStatus:
        """
        Analisa um paciente e retorna seu status nutricional.
        """
        if age < 6 or age > 144:
            return "FORA_DO_ESCOPO"

        # Busca a referência correta (Next com generator expression)
        ref: Optional[ReferenceValue] = next(
            (r for r in PEDIATRIC_REF_TABLE if r.min_mo <= age <= r.max_mo),
            None
        )

        if not ref:
            return "ERRO_DADOS"

        is_anemic: bool = hb < ref.hb_min
        is_microcytic: bool = vcm < ref.vcm_min

        if is_anemic and is_microcytic:
            return "RISCO_ALTO_FERROPRIVA"
        elif is_anemic:
            return "ANEMIA_INVESTIGAR"

        return "NORMAL"

    @staticmethod
    def process_batch(df: pd.DataFrame) -> pd.DataFrame:
        """Processa um DataFrame inteiro aplicando a lógica linha a linha."""
        # Wrapper para usar o apply do Pandas com tipagem
        def _apply_logic(row: pd.Series) -> str:
            return NutritionalSentinel.analyze_patient(
                age=int(row['idade_meses']),
                hb=float(row['hemoglobina']),
                vcm=float(row['vcm'])
            )

        df['status_nutricional'] = df.apply(_apply_logic, axis=1)
        return df

# ==============================================================================
# 3. GERAÇÃO DE DADOS MOCK (Contexto Goiânia)
# ==============================================================================

def generate_goiania_data(n: int = 1000) -> pd.DataFrame:
    """Gera dados simulados distribuídos em regiões de Goiânia."""
    np.random.seed(42)

    # Coordenadas aproximadas de bairros de Goiânia
    regions = {
        'Bueno (Nobre)': {'lat': -16.705, 'lon': -49.260, 'risk_factor': 0.05},
        'Noroeste (Vulnerável)': {'lat': -16.630, 'lon': -49.330, 'risk_factor': 0.40}, # 40% chance de afetar dados
        'Leste (Misto)': {'lat': -16.670, 'lon': -49.190, 'risk_factor': 0.15},
        'Centro': {'lat': -16.680, 'lon': -49.255, 'risk_factor': 0.10}
    }

    records: List[Dict] = []

    for _ in range(n):
        reg_name = np.random.choice(list(regions.keys()))
        reg_data = regions[reg_name]

        # Base saudável
        hb = np.random.normal(12.0, 1.0)
        vcm = np.random.normal(82.0, 5.0)
        age = np.random.randint(6, 140)

        # Inserindo viés de fome/desnutrição baseado na região
        if np.random.random() < reg_data['risk_factor']:
            hb -= 2.5  # Cria anemia
            vcm -= 12.0 # Cria microcitose

        records.append({
            'idade_meses': age,
            'hemoglobina': hb,
            'vcm': vcm,
            'regiao': reg_name,
            'lat': reg_data['lat'] + np.random.normal(0, 0.005), # Jitter geográfico
            'lon': reg_data['lon'] + np.random.normal(0, 0.005)
        })

    return pd.DataFrame(records)

# ==============================================================================
# 4. FLASK APP & VIEW
# ==============================================================================

app = Flask(__name__)

@app.route('/')
def dashboard() -> str:
    # 1. Ingestão e Processamento
    df_raw: pd.DataFrame = generate_goiania_data(2000)
    df_processed: pd.DataFrame = NutritionalSentinel.process_batch(df_raw)

    # 2. Agregação por Região
    stats_by_region: Dict[str, RegionStats] = {}

    # Agrupando para calcular % de risco
    grouped = df_processed.groupby('regiao')

    for name, group in grouped:
        total = len(group)
        risk_count = len(group[group['status_nutricional'] == 'RISCO_ALTO_FERROPRIVA'])
        pct = (risk_count / total) * 100

        stats_by_region[name] = {
            'total_kids': total,
            'risk_cases': risk_count,
            'risk_percentage': pct,
            'lat': group['lat'].mean(),
            'lon': group['lon'].mean()
        }

    # 3. Construção do Mapa (Folium)
    # Centro em Goiânia
    m = folium.Map(location=[-16.6869, -49.2648], zoom_start=12)

    for region, stats in stats_by_region.items():
        # Lógica de cor baseada na gravidade (Heatmap simplificado)
        color = 'green'
        if stats['risk_percentage'] > 10: color = 'orange'
        if stats['risk_percentage'] > 25: color = 'red'

        # Círculo indicando a região e gravidade
        folium.CircleMarker(
            location=[stats['lat'], stats['lon']],
            radius=stats['risk_percentage'] * 1.5, # Tamanho baseado no risco
            popup=f"<b>{region}</b><br>Risco Nutricional: {stats['risk_percentage']:.1f}%<br>Casos: {stats['risk_cases']}/{stats['total_kids']}",
            color=color,
            fill=True,
            fill_opacity=0.6
        ).add_to(m)

    # Convertendo mapa para HTML
    map_html: str = m._repr_html_()

    # Template HTML Simples embutido
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sentinela Nutricional - GO</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body class="bg-light">
        <div class="container py-5">
            <div class="row mb-4">
                <div class="col">
                    <h1 class="display-5 fw-bold text-primary">Sentinela Nutricional 🛡️</h1>
                    <p class="lead">Monitoramento de Insegurança Alimentar Infantil via Hemograma</p>
                    <span class="badge bg-info">Dados: 2000 Pacientes (Simulado)</span>
                    <span class="badge bg-warning text-dark">Foco: Anemia Ferropriva</span>
                </div>
            </div>

            <div class="card shadow-sm mb-4">
                <div class="card-body">
                    <h5 class="card-title">Mapa de Calor: Risco Nutricional por Região</h5>
                    <p class="text-muted small">Círculos maiores e vermelhos indicam alta prevalência de anemia + microcitose.</p>
                    {map_html}
                </div>
            </div>

            <div class="row">
                <div class="col-12">
                    <div class="card shadow-sm">
                        <div class="card-header">Detalhamento dos Dados</div>
                        <div class="card-body">
                            <table class="table table-striped">
                                <thead>
                                    <tr>
                                        <th>Região</th>
                                        <th>Total Crianças</th>
                                        <th>Casos de Risco</th>
                                        <th>Índice de Insegurança (%)</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {"".join([f"<tr><td>{r}</td><td>{s['total_kids']}</td><td>{s['risk_cases']}</td><td><strong>{s['risk_percentage']:.1f}%</strong></td></tr>" for r, s in stats_by_region.items()])}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    return render_template_string(html_template)

if __name__ == '__main__':
    app.run(debug=True, port=5000)