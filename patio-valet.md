# Pátio Valet · Operação de estacionamento

[Voltar ao portfólio](README.md) · **Estudo de caso público · código e operação privados**

## O problema

Em um evento, entrada, estacionamento e entrega podem ficar a cargo de pessoas diferentes. A posição do veículo, o local da chave e a etapa do atendimento precisam continuar claros para toda a equipe, inclusive quando a conexão está instável.

## O que desenvolvi

- **Entrada assistida por foto.** A câmera guiada ou a galeria enviam uma imagem para análise. O sistema sugere placa e características do veículo quando há informação legível. A equipe confere e corrige os campos antes de registrar. A foto, por si só, não cria um atendimento.
- **Mapa com vagas fixas.** A equipe distribui os carros por setor e vaga. Quando um carro sai, a vaga é liberada sem renumerar os demais veículos. O local da chave é registrado separadamente da posição do carro.
- **Fila de retirada.** Cada solicitação passa por solicitado, em busca e pronto. A equipe acompanha o responsável; na entrega, confere cartão e placa antes da baixa.
- **Continuidade com conexão instável.** Alterações podem ficar pendentes no aparelho até serem confirmadas. Quando duas pessoas editam o mesmo campo, o sistema sinaliza o conflito para revisão, em vez de tratar a última edição como sempre correta.

## Fluxo de ponta a ponta

```mermaid
flowchart LR
    A["Entrada manual ou por foto"] --> B["Conferir dados"]
    B --> C["Mapear veículo e chave"]
    C --> D["Solicitar retirada"]
    D --> E["Em busca"]
    E --> F["Pronto"]
    F --> G["Conferir cartão e placa"]
    G --> H["Confirmar entrega"]
```

## Engenharia e decisões

| Camada | Implementação |
| --- | --- |
| Interface | HTML, CSS e JavaScript, com foco em navegadores móveis e uso por toque. |
| Persistência | Supabase para dados compartilhados; fila local e confirmação remota para lidar com perda de conexão. |
| Câmera | Captura guiada e análise com Gemini no servidor. Lanterna quando o aparelho e o navegador oferecem suporte. |
| Entrega | Vercel e testes automatizados para regras operacionais, API e fluxos no navegador em ambiente isolado. |

A prioridade foi manter a equipe no controle das decisões críticas: a leitura da placa é uma sugestão, a posição no mapa corresponde a uma vaga física e a entrega exige conferência. Os testes automatizados não substituem validar câmera, iluminação e trabalho em equipe em dispositivos reais.

Este material apresenta as decisões e o fluxo do projeto. Não contém código-fonte, acesso ao sistema, capturas da operação ou registros reais.
