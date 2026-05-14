import qrcode

def gerar_qrcode_wifi(ssid, senha, tipo="WPA", nome_arquivo="wifi_qrcode.png"):
    """
    Gera um QR Code para conexão Wi-Fi.

    :param ssid: Nome da rede Wi-Fi
    :param senha: Senha da rede Wi-Fi
    :param tipo: Tipo de segurança (WEP, WPA ou nopass)
    :param nome_arquivo: Nome do arquivo de saída
    """
    dados_wifi = f"WIFI:T:{tipo};S:{ssid};P:{senha};;"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(dados_wifi)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(nome_arquivo)
    print(f"QR Code gerado e salvo como {nome_arquivo}")


# Exemplo de uso
ssid = input("Wi-Fi SSID: ")
senha= input("Senha Wi-Fi: ")

gerar_qrcode_wifi(ssid, senha, "WPA2")
