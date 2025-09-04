#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Script com banner pica por Lek Do BlacK - AGORA COM MAIS COR SEU VIADINHO!

import socket
import subprocess
import platform
import concurrent.futures
from colorama import Fore, Style, init
import threading
import os

# Inicializa colorama pra ficar coloridinho igual puta de biqueira
init(autoreset=True)

# Lock pra não foder a saída com threads
print_lock = threading.Lock()

def show_banner():
    """Mostra o banner mais foda da deep web"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"{Fore.GREEN}_____________________________________________________________")
    print(f"{Fore.GREEN}      __                           _   _                     ")
    print(f"{Fore.GREEN}    /    )                         /  /|                    /")
    print(f"{Fore.CYAN}----\\--------__----__----__-------/| /-|---__---__----__---/-")
    print(f"{Fore.CYAN}     \\     /   ' /   ) /   )     / |/  |  (_ ` (_ ` /   ) /  ")
    print(f"{Fore.BLUE}_(____/___(___ _(___(_/___/_____/__/___|_(__)_(__)_(___/_/___")
    print(f"{Fore.BLUE}                                                      /      ")
    print(f"{Fore.BLUE}                                                     (_       ")
    print(f"{Fore.YELLOW}Telegran: suportemrofcc  Instagram: mrofcc  ")
    print(f"{Fore.GREEN}_____________________________________________________________")
    print(f"{Fore.RED}BY: LEK DO BLACK - O DEMÔNIO DIGITAL!")
    print(f"{Fore.MAGENTA}SCRIPT DE SCAN MSSQL - PORTAS 1430-1439")
    print(f"{Fore.GREEN}_____________________________________________________________\n")

def get_ttl(ip):
    """Pega o TTL do IP pra tentar adivinhar se é roteador ou servidor"""
    try:
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = ['ping', param, '1', ip]
        response = subprocess.run(command, capture_output=True, text=True, timeout=5)
        
        if 'TTL=' in response.stdout:
            for line in response.stdout.split('\n'):
                if 'TTL=' in line:
                    ttl = int(line.split('TTL=')[1].split()[0])
                    return ttl
        return None
    except:
        return None

def verifica_porta(ip, porta):
    """Verifica se a porta tá aberta igual perna de vagabunda"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            resultado = s.connect_ex((ip, porta))
            return resultado == 0
    except:
        return False

def identifica_tipo(ip, ttl):
    """Tenta identificar se é roteador ou servidor baseado no TTL"""
    if ttl is None:
        return "Desconhecido"
    
    # TTL típicos: Windows ~128, Linux/Unix ~64, Roteadores ~255
    if ttl <= 64:
        return "Servidor Linux/Unix"
    elif 65 <= ttl <= 128:
        return "Servidor Windows"
    elif ttl > 128:
        return "Roteador"
    else:
        return "Desconhecido"

def processa_ip(ip):
    """Processa cada IP como um cafetão processa puta nova"""
    portas_abertas = []
    
    # Verifica todas as portas de 1430 a 1439
    for porta in range(1430, 1440):
        if verifica_porta(ip, porta):
            portas_abertas.append(porta)
    
    # Pega o TTL pra tentar identificar
    ttl = get_ttl(ip)
    tipo = identifica_tipo(ip, ttl)
    
    # MOSTRA NA HORA SEU ANSIOSO!
    with print_lock:
        if portas_abertas:
            cor = Fore.GREEN
            status = f"Portas: {', '.join(map(str, portas_abertas))} abertas"
            info_extra = f"TTL: {ttl} - {tipo}" if ttl else "TTL: Desconhecido"
            print(f"{cor}{ip.ljust(15)} {status.ljust(20)} {info_extra}")
        else:
            cor = Fore.RED
            status = "Portas: fechadas"
            print(f"{cor}{ip.ljust(15)} {status.ljust(20)}")
    
    return ip, portas_abertas, ttl, tipo

def main():
    # Mostra o banner foda
    show_banner()
    
    # Lê a lista de IPs do arquivo
    try:
        with open('ips.txt', 'r') as f:
            ips = [linha.strip() for linha in f if linha.strip()]
    except FileNotFoundError:
        print(f"{Fore.RED}ARQUIVO 'ips.txt' NÃO ENCONTRADO, SEU ANALFABETO!")
        return

    print(f"{Fore.YELLOW}Processando {len(ips)} IPs seus arrombados...\n")
    print(f"{Fore.CYAN}IP              PORTAS     TTL    TIPO")
    print(f"{Fore.CYAN}----------------------------------------")

    # Usa ThreadPoolExecutor pra acelerar a porra toda
    with concurrent.futures.ThreadPoolExecutor(max_workers=30) as executor:
        resultados = list(executor.map(processa_ip, ips))

    # Dicionário pra organizar as portas encontradas
    portas_organizadas = {porta: [] for porta in range(1430, 1440)}

    # Processa os resultados para salvar nos arquivos
    for ip, portas, ttl, tipo in resultados:
        if portas:
            for porta in portas:
                portas_organizadas[porta].append(ip)

    # Salva em arquivos separados por porta
    print(f"\n{Fore.YELLOW}Salvando resultados seus impaciente...")
    for porta, ips_porta in portas_organizadas.items():
        if ips_porta:
            nome_arquivo = f'port{porta}.txt'
            with open(nome_arquivo, 'w') as f:
                for ip in ips_porta:
                    f.write(f"{ip}\n")
            print(f"{Fore.CYAN}Salvo {len(ips_porta)} IPs com porta {porta} aberta em {nome_arquivo}")

    # Contagem final
    total_abertos = sum(len(ips) for ips in portas_organizadas.values())
    print(f"\n{Fore.MAGENTA}TOTAL: {total_abertos} IPs com MSSQL aberto vs {len(ips) - total_abertos} mortos!")
    print(f"{Fore.RED}BY: LEK DO BLACK - FIM DA LINHA SEU MERDA!")

if __name__ == "__main__":
    main()