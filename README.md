# Monitor do Notebook

Programa em Python que mostra, em tempo real, como está o computador: uso do processador, memória RAM, espaço em disco, velocidade da internet e bateria. A cada 2 segundos ele atualiza as informações e mostra um alerta quando o processador, a memória ou o disco passam de 90%.

## O que ele mostra
- Processador (CPU): quanto está sendo usado, em %
- Memória RAM: uso em % e em GiB
- Disco: quanto está ocupado e quanto espaço sobra
- Rede: velocidade de download e upload, em Mbps
- Bateria: carga e se o carregador está conectado

## Como rodar
1. Instale a biblioteca psutil:
   pip install psutil
2. Rode o programa:
   python3 monitor_notebook.py
3. Para parar, aperte Ctrl + C.

## Exemplo de saída
========================================
MONITOR DO NOTEBOOK
========================================
Processador: 12.5%
RAM: 61.3% (4.80 de 7.84 GiB)
Disco utilizado: 45.2%            
Espaço livre: 120.35 GiB
Download: 3.20 Mbps
Upload: 0.85 Mbps
Bateria: 78%
Carregador conectado

## O que eu aprendi
- Para medir a velocidade da internet, o programa olha o total de dados duas vezes (antes e depois) e divide a diferença pelo tempo, igual calcular a velocidade de um carro pelo hodômetro.

- A internet é medida em bits, não em bytes: 1 byte tem 8 bits. Por isso o código multiplica por 8 e depois divide por 1 milhão para mostrar em Mbps (megabits por segundo), a mesma unidade do plano de internet.

- Nem todo computador tem bateria. Nesses casos, o psutil devolve None (nada), e por isso o código confere antes se a bateria existe. Sem essa verificação, o programa daria erro e pararia. 
