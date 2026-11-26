# Demo pública · Indicadores de mídia digital

Demonstração didática criada para este portfólio, com dados fictícios. É uma implementação independente em **Python 3.10+**, inspirada no tipo de lógica usado nos casos de mídia digital. Não é o código dos clientes, não usa `scalalib` e não roda dentro da instalação legada de Python 2.7.

## Rodar localmente

Dentro desta pasta, apenas com a biblioteca padrão:

```sh
python indicadores.py dias --hoje 26/11/2026 --producao 23/11/2026
python indicadores.py contagem --agora 2026-11-26T09:00:00-03:00 --alvo 2026-11-28T12:30:00-03:00
python -m unittest -v
```

Saídas dos dois comandos:

```json
{"producao": 3, "distribuicao": null}
{"days": 2, "hours": 3, "minutes": 30}
```

- **Ausente é diferente de zero:** data ausente retorna `null`; o mesmo dia retorna `0`.
- **Datas verificáveis:** rejeita formato inválido e ocorrência com data futura.
- **Fuso explícito e saída previsível:** a contagem utiliza horários com offset e para em zero ao chegar à data-alvo.
- **Núcleo separado da interface:** as funções recebem o relógio como argumento, de modo que os testes não dependem da data do computador. A interface de linha de comando apenas interpreta argumentos e escreve JSON.
