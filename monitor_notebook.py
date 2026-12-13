import psutil
import time
import os

intervalo = 2

# Identifica o disco onde está sua pasta de usuário.
pasta_usuario = os.path.expanduser("~")

while True:
    rede_antes = psutil.net_io_counters()
    tempo_antes = time.monotonic()

    # Mede o processador durante o intervalo.
    cpu = psutil.cpu_percent(interval=intervalo)

    tempo_depois = time.monotonic()
    rede_depois = psutil.net_io_counters()

    memoria = psutil.virtual_memory()
    disco = psutil.disk_usage(pasta_usuario)
    bateria = psutil.sensors_battery()

    # Calcula quantos bytes passaram por segundo.
    segundos = tempo_depois - tempo_antes

    download = (
        rede_depois.bytes_recv - rede_antes.bytes_recv
    ) / segundos

    upload = (
        rede_depois.bytes_sent - rede_antes.bytes_sent
    ) / segundos

    # Converte bytes por segundo para megabits por segundo.
    download_mbps = download * 8 / 1_000_000
    upload_mbps = upload * 8 / 1_000_000

    # Converte bytes para GiB.
    memoria_usada = memoria.used / (1024 ** 3)
    memoria_total = memoria.total / (1024 ** 3)
    disco_livre = disco.free / (1024 ** 3)

    print("\n" + "=" * 40)
    print("MONITOR DO NOTEBOOK")
    print("=" * 40)

    print(f"Processador: {cpu:.1f}%")
    print(
        f"RAM: {memoria.percent:.1f}% "
        f"({memoria_usada:.2f} de {memoria_total:.2f} GiB)"
    )

    print(f"Disco utilizado: {disco.percent:.1f}%")
    print(f"Espaço livre: {disco_livre:.2f} GiB")

    print(f"Download: {download_mbps:.2f} Mbps")
    print(f"Upload: {upload_mbps:.2f} Mbps")

    if bateria is not None:
        print(f"Bateria: {bateria.percent:.0f}%")

        if bateria.power_plugged:
            print("Carregador conectado")
        else:
            print("Funcionando pela bateria")
    else:
        print("Bateria: informação indisponível")

    if cpu >= 90:
        print("ALERTA: uso alto do processador")

    if memoria.percent >= 90:
        print("ALERTA: uso alto da memória RAM")

    if disco.percent >= 90:
        print("ALERTA: disco quase cheio")
