# Sinais, Sistemas e Controle Linear com Python

Material introdutorio de sinais e sistemas e controle linear usando Python, pensado para estudantes de graduacao em Engenharia Mecanica da Universidade Federal de Santa Maria (UFSM), campus Cachoeira do Sul.

## Objetivos

- Apresentar conceitos fundamentais de sinais continuos e discretos.
- Estudar sistemas lineares invariantes no tempo.
- Relacionar modelos matematicos, funcoes de transferencia e resposta temporal.
- Usar Python como ferramenta de simulacao, visualizacao e experimentacao.

## Publico-alvo

Estudantes de graduacao em Engenharia Mecanica com conhecimentos basicos de calculo, equacoes diferenciais e programacao.

## Ferramentas

O material usa principalmente:

- Python 3
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook
- python-control

## Estrutura

```text
notebooks/
  01-introducao-python.ipynb
  02-sinais-continuos-discretos.ipynb
  03-sistemas-lineares.ipynb
  04-transformada-laplace.ipynb
  05-funcoes-transferencia.ipynb
  06-resposta-temporal-controle.ipynb
scripts/
  exemplos_basicos.py
figuras/
dados/
referencias.md
```

## Como executar

Crie um ambiente virtual e instale as dependencias:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Depois abra os notebooks:

```bash
jupyter lab
```

## Status

Este repositorio esta em construcao. A proposta inicial e organizar exemplos, notebooks e exercicios progressivos para apoiar disciplinas introdutorias de sinais, sistemas dinamicos e controle linear.

## Autor

Andre Caldeira

Universidade Federal de Santa Maria, campus Cachoeira do Sul.
