# Felipe Oliveira · Engenharia da Computação

[← Portfólio](README.md) · [Casos de campo e fotos](midia-digital-ti.md) · [Demo em Python](examples/indicadores/README.md)

Meu foco em programação está em três frentes: lógica que transforma dados em conteúdo dinâmico, aplicações web com regras e persistência e integração de software com equipamentos. A formação em Engenharia da Computação (UniFatecie, 2022–2025) e em Produção Audiovisual complementa esse trabalho.

## Projetos profissionais · mídia digital e automação

**Apex Tool Group — indicador de dias sem acidentes.** Trabalhei nos ajustes e na depuração do script que calcula indicadores separados para produção e centro de distribuição. As datas de referência eram editáveis no Scala e a lógica em Python atualizava as variáveis compartilhadas que alimentavam o template. O trabalho de compatibilidade incluiu sintaxe aceita no Python 2.7 e tratamento de datas vazias, tipos e formatos inconsistentes.

**Schaeffler — contagem regressiva Stronger Together.** Ajustei a lógica de uma contagem regressiva exibida no Scala. Em uma das implementações registradas, o script lia a data-alvo de um arquivo, calculava dias, horas e minutos e passava o valor formatado ao template. A depuração envolveu logs, permissões de gravação e compatibilidade com o interpretador legado.

```mermaid
flowchart LR
    A["Datas editáveis (Apex)"] --> C["Python 2.7 / ActiveX"]
    B["Data-alvo (Schaeffler)"] --> C
    C --> D["Variáveis compartilhadas / scalalib"]
    D --> E["Template Scala"]
```

**Construtora Planeta — controle web e projeção.** A equipe integrou uma interface web local no tablet à estação que rodava o Resolume Arena. O fluxo permitia acionar a reprodução sem operar diretamente o computador. Participei dos ajustes do fluxo na sala imersiva e da instalação de cabos RS-232 em dois projetores. O agendamento automatizado do acionamento ficou como etapa a concluir. A interface de seleção que aparece na [galeria](midia-digital-ti.md) documenta a operação visual, sem atribuir toda a autoria à mesma pessoa.

## Engenharia na operação: GLPI e monitoramento

No [estudo de operação e infraestrutura](operacao-e-infraestrutura.md), detalho a prova de conceito de chamados e inventário no GLPI, o monitoramento dos pontos da operação, a imagem Windows e as configurações por destino. O [laboratório Python + SQLite](labs/monitoramento/README.md) demonstra regras de detecção e histórico com dados de exemplo, sem conexão com os sistemas históricos.

## Aplicações web e dados · projetos independentes

| Projeto | Fluxo técnico | Decisões e limites |
| --- | --- | --- |
| [Sky High Tech](sky-high-tech.md) | Formulário → API Next.js → validação Zod → Prisma/PostgreSQL → painel autenticado | Validação no servidor e separação entre interface pública e operação interna. Entrega de e-mail, permissões e configuração de implantação exigem validação no ambiente de destino. |
| [Kathellyn Cruz Studio](kathellyn-booking.md) | Serviço → horário disponível → solicitação pendente → aprovação administrativa | Regras de agenda separadas da interface. PGlite para desenvolvimento local e PostgreSQL para o ambiente alvo. Pagamentos e sincronização externa fora do escopo. |
| [Gabrielle Castilho Studio](gabrielle-studio.md) | Seleção do intervalo → verificação no servidor → solicitação armazenada no Supabase | Cálculo de disponibilidade centralizado e lógica de persistência fora da interface. Concorrência e configuração de permissões requerem validação. |
| [Lead Hunter Pro](lead-hunter.md) | Pesquisa e análise → painel Streamlit → armazenamento local → CSV/XLSX | Python e pandas, com módulos separados para pesquisa, análise, configuração e dados. Integrações externas são opcionais; dados operacionais não são publicados. |

Outros estudos: [interfaces e catálogo em JavaScript](rw-wear.md) · [design responsivo e navegação](ludmila-studio.md) · [documentação e automação de fluxos](sky-os.md).

## Código que pode ser executado

A [demonstração pública de indicadores](examples/indicadores/README.md) é uma reimplementação didática em Python 3, criada para este portfólio com datas fictícias. Roda sem serviços externos. As funções recebem a data/hora como entrada para tornar o comportamento reproduzível. A interface de linha de comando emite JSON, preserva a diferença entre dado ausente e zero, exige fuso explícito na contagem e retorna erro para entradas inválidas.

A suíte tem **13 testes** de lógica e linha de comando, incluindo ano bissexto, formato inválido, mudança de ano, ocorrência futura, equivalência entre fusos e expiração. Esses testes se referem exclusivamente à demo pública, não aos sistemas históricos ou às aplicações privadas.
