# Laboratório de monitoramento · Python + SQLite

Exemplo didático criado para o portfólio, inspirado na diferença entre um player inacessível e um player acessível sem reprodução. Usa eventos fictícios e a biblioteca padrão do **Python 3.10+**. Não lê dispositivos, não envia notificações e não faz integrações com plataformas de terceiros.

```sh
python monitor.py --db observacoes.sqlite sinais.jsonl
python -m unittest -v
```

Use um banco dedicado ao laboratório. O exemplo termina com dois incidentes registrados: um recuperado e outro ainda aberto.

| Decisão | Comportamento |
| --- | --- |
| Contrato de entrada | JSONL com identificador do ponto, timestamp com fuso, alcance e estado de reprodução. |
| Normalização | Datas convertidas para UTC; categorias `offline`, `reproducao` e `normal`. |
| Redução de ruído | Dois sinais consecutivos da mesma categoria de falha para abrir um incidente. |
| Idempotência | Repetir o lote não abre novos incidentes. Sinais contraditórios ou inéditos fora de ordem são rejeitados. |
| Persistência | Transação por evento e índice único para impedir dois incidentes abertos no mesmo ponto. |
| Recuperação | Um sinal normal fecha o incidente ativo e preserva o histórico. |

São **11 testes** de regras e linha de comando. O lote não é atômico: se uma linha falhar, as anteriores já foram gravadas. A categoria do incidente aberto reflete a observação mais recente. O laboratório não mede disponibilidade/SLA, não substitui um monitor de produção e não tenta inferir causa raiz.
