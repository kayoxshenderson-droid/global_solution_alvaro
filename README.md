# Timao Mission: Sistema de Monitoramento Espacial

Projeto da Global Solution (FIAP). É um sistema de terminal, em Python puro, que registra leituras dos sensores de uma nave e gera alertas automáticos.

## Funcionalidades

- **Inserir dados**: temperatura da nave (°C), nível de energia (%) e status da comunicação (1 = OK, 0 = falha).
- **Validação das entradas**: só aceita números e respeita os limites (energia de 0 a 100, comunicação 0 ou 1).
- **Análise automática**, que gera alertas para:
  - superaquecimento (temperatura acima de 80 °C);
  - energia baixa (abaixo de 20%);
  - falha de comunicação.
- **Status da missão**: "MISSAO ESTAVEL" ou "ATENCAO", conforme os alertas.
- **Histórico**: lista todas as leituras registradas, com o status e os alertas de cada uma.

## Menu

```
1 - Inserir dados
2 - Visualizar status atual
3 - Executar analise do status atual
4 - Ver historico das leituras
5 - Encerrar sistema
```

## Como executar

Não precisa instalar nada além do Python 3.

```bash
python main.py
```

## Arquivos

- `main.py`: código do sistema
- `pdfs_juntos.pdf`: documentação da entrega

## Autor

Kayo Henderson, Ciência da Computação, FIAP.
