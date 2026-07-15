"""
Geradores de dados sintéticos (mas fisicamente coerentes) usados nos
exemplos de Engenharia Civil espalhados pela apresentação.
Nenhuma dependência externa além de numpy/pandas.
"""
import numpy as np
import pandas as pd


def viga_biapoiada_carga_central(L=6.0, P=20.0, E=25e9, I=8e-4, n=120):
    """
    Flecha de uma viga biapoiada com carga concentrada no meio do vão.
    L: vão (m) | P: carga (kN) | E: módulo de elasticidade (Pa) | I: inércia (m^4)
    Retorna x (m) e y (mm) - deslocamento vertical ao longo do vão.
    """
    x = np.linspace(0, L, n)
    P_n = P * 1000  # kN -> N
    y = np.zeros_like(x)
    a = L / 2
    for i, xi in enumerate(x):
        if xi <= a:
            y[i] = (P_n * xi * (3 * L**2 - 4 * xi**2)) / (48 * E * I)
        else:
            xr = L - xi
            y[i] = (P_n * xr * (3 * L**2 - 4 * xr**2)) / (48 * E * I)
    y_mm = -y * 1000  # metros -> mm, negativo = para baixo
    flecha_max = y_mm.min()
    flecha_admissivel = -(L * 1000) / 250  # L/250 em mm
    return x, y_mm, flecha_max, flecha_admissivel


def curva_tensao_deformacao_concreto(fck=30.0, n=200):
    """
    Diagrama parábola-retângulo simplificado (NBR 6118) para o concreto em compressão.
    fck em MPa. Retorna deformação (‰) e tensão (MPa).
    """
    fcd = fck / 1.4
    eps_c2 = 2.0  # per mil
    eps_cu = 3.5  # per mil
    eps = np.linspace(0, eps_cu, n)
    sigma = np.where(
        eps <= eps_c2,
        0.85 * fcd * (1 - (1 - eps / eps_c2) ** 2),
        0.85 * fcd,
    )
    return eps, sigma


def serie_pluviometrica(dias=60, semente=7):
    """
    Série sintética de chuva diária (mm), no estilo dos dados de pluviógrafo
    da Bacia do Rio Gramame já trabalhados por Kamillo em outras atividades.
    """
    rng = np.random.default_rng(semente)
    datas = pd.date_range("2026-01-01", periods=dias, freq="D")
    base = rng.gamma(shape=0.6, scale=6.0, size=dias)
    chuvoso = rng.random(dias) < 0.35
    chuva = np.where(chuvoso, base, base * 0.15)
    chuva = np.round(np.clip(chuva, 0, None), 1)
    df = pd.DataFrame({"data": datas, "chuva_mm": chuva})
    df["acumulado_mm"] = df["chuva_mm"].cumsum()
    df["media_movel_7d"] = df["chuva_mm"].rolling(7, min_periods=1).mean().round(2)
    return df


def dataset_monitoramento_obra(n=90, semente=42):
    """
    Dataset sintético de monitoramento de uma obra: leituras de um piezômetro
    (nível d'água) e de recalque (mm) ao longo do tempo — usado como dataset
    padrão do dashboard prático (upload de CSV/Excel).
    """
    rng = np.random.default_rng(semente)
    datas = pd.date_range("2026-01-01", periods=n, freq="D")
    tendencia = np.linspace(0, 8, n)
    ruido = rng.normal(0, 0.6, n)
    recalque_mm = np.round(tendencia + np.cumsum(ruido) * 0.05, 2)
    nivel_agua_m = np.round(3.2 + 0.4 * np.sin(np.linspace(0, 6, n)) + rng.normal(0, 0.08, n), 2)
    setor = rng.choice(["Setor A", "Setor B", "Setor C"], size=n, p=[0.4, 0.35, 0.25])
    df = pd.DataFrame({
        "data": datas,
        "setor": setor,
        "recalque_mm": recalque_mm,
        "nivel_agua_m": nivel_agua_m,
    })
    return df
