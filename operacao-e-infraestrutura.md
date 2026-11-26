# Engenharia aplicada à operação de TI

[← Portfólio](README.md) · [Estudos de software](engenharia-de-software.md) · [Laboratório executável](labs/monitoramento/README.md)

Casos da minha atuação na Combo Mídia Indoor e na Eletromidia: da modelagem de inventário à investigação de falhas de rede, aplicação e hardware. Algumas iniciativas chegaram a prova de conceito; outras faziam parte de uma operação real. As duas coisas estão separadas abaixo.

## 1. GLPI · prova de conceito de chamados e inventário

**Problema.** A equipe precisava organizar chamados e saber quais equipamentos estavam no estoque, em bancada ou instalados. O parque incluía mini PCs, TV boxes, fontes com tensões/conectores diferentes, cabos e periféricos. Parte dos equipamentos já tinha etiqueta de patrimônio e código de barras, sem um fluxo consistente de entrada, movimentação e saída.

**O que fiz.** Instalei e configurei um ambiente de avaliação do GLPI, criei campos para adequar o cadastro à operação e apresentei a proposta e as configurações à liderança técnica. Avaliei o uso de patrimônio, número de série, localização e categoria para identificar os equipamentos, além da relação entre chamados, ativos e estoque.

**Decisão de engenharia.** Avaliei adaptar uma plataforma existente em vez de reimplementar todo o fluxo. A empresa já tinha outra ferramenta em desenvolvimento, então a apresentação incluiu a sobreposição entre as duas opções. A automação com agentes, a abertura automática de chamados, o uso de leitor e um dashboard personalizado foram pontos de expansão levantados, não entregas comprovadas em produção.

## 2. Monitoramento operacional · pontos de mídia distribuídos

**Problema.** Um ponto fora do ar nem sempre tinha problema de internet: o equipamento podia estar acessível enquanto o player travava, o conteúdo não sincronizava ou a tela permanecia desligada.

**O que fiz.** Acompanhei pontos e endpoints em ferramentas da operação, incluindo Zabbix e os sistemas de mídia. Produzi relatórios por unidade, investiguei sintomas, realizei ajustes remotos e encaminhei casos de campo ou de dependência da TI local. GLPI apoiava a gestão de chamados; MeshCentral e TeamViewer eram ferramentas de acesso remoto. O fluxo abaixo resume a atuação, não representa uma integração automática entre produtos:

```mermaid
flowchart LR
    A["Sinal de indisponibilidade ou falha visual"] --> B["Triagem: rede, host, player, tela"]
    B --> C["Ajuste remoto quando possível"]
    B --> D["Encaminhamento: TI local, bancada ou campo"]
    C --> E["Checagem do estado e registro"]
    D --> E
```

**Exemplos.** Na Unimed, diferenciei falhas de sincronização, travamentos do player e pontos com falha de hardware. Em pontos Megatempo, relatei restauração após reconfiguração de imagem, correção de conectividade ou troca de equipamento, conforme a causa encontrada. Não há atribuição de autoria do Zabbix nem alegação de que todos os pontos tinham a mesma integração.

## 3. Imagem Windows e preparação de endpoints

Gerei uma ISO customizada no projeto de padronização. O trabalho envolveu preparação de imagem Windows, Sysprep, DISM e empacotamento com ferramentas de imagem, além de planejamento dos testes finais. Usei uma configuração-base e checklists com passos específicos por destino. A geração da imagem está documentada; homologação completa, escala de distribuição e métricas de tempo não estão confirmadas.

**Decisão:** separar o que era repetível (sistema, drivers e ferramentas padrão) do que variava por ponto (aplicações, integrações e configuração local). Isso evita acoplar particularidades de um cliente à imagem-base.

## 4. AppServer, RSS e migração de players

Na **Kanjiko**, o checklist do mini PC previa AppServer e RSS além da preparação padrão. O trabalho em campo incluiu integração e ajustes de pontos da unidade de Salto, em equipe. Não atribuo a mim o desenvolvimento do AppServer.

Na **Unimed, Apex, Céu Azul e Parque Tecnológico**, organizei ou acompanhei a lista de pontos pendentes de migração. Os registros distinguiam instalações comuns e interfaces touch. Não afirmo que todos os pontos listados foram migrados por mim ou concluídos na mesma etapa.

## 5. LED Megatempo · diagnóstico de causa e recuperação

- **Colinas do Sol:** diagnóstico no caminho de rede, correção de conector RJ45 e retorno do ponto; outro registro documenta troca de mini PC e reconfiguração.
- **Reserva Ipanema:** investigação de inicialização após queda de energia, troca de bateria CMOS e ajuste para ligar após retorno de energia, em equipe.
- **Horto Villagio:** ajuste de proporção e reconfiguração do sistema; o relato também separa o sintoma visual da instabilidade no modem.

## Laboratório público · monitoramento com Python e SQLite

[Executar o laboratório](labs/monitoramento/README.md). Uma simulação independente com eventos fictícios: recebe sinais JSONL, separa indisponibilidade de falha de reprodução, confirma a falha em dois sinais consecutivos, controla duplicatas e preserva histórico de incidentes no SQLite. O laboratório não acessa rede, não coleta telemetria e não se conecta a GLPI, Zabbix ou ao ambiente de nenhuma empresa. A suíte tem 11 testes.
