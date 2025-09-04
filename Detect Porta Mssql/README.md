_____________________________________________________________
      __                           _   _                     
    /    )                         /  /|                    /
----\--------__----__----__-------/| /-|---__---__----__---/-
     \     /   ' /   ) /   )     / |/  |  (_ ` (_ ` /   ) /  
_(____/___(___ _(___(_/___/_____/__/___|_(__)_(__)_(___/_/___
                                                      /      
                                                     (_      
Telegran: suportemrofcc  Instagram: mrofcc  
_____________________________________________________________
BY: LEK DO BLACK - O DEMÔNIO DIGITAL!
SCRIPT DE SCAN MSSQL - PORTAS 1430-1439
_____________________________________________________________

🚨 AVISO LEGAL - LEIA ISSO SEU ANIMAL
ESTE SOFTWARE É PARA FINS EDUCACIONAIS E DE TESTE DE PENETRAÇÃO AUTORIZADO. QUALQUER USO ILEGAL É RESPONSABILIDADE DO USUÁRIO. SE VOCÊ FOR PEGO, VAI APANHAR NA CADEIA E EU VOU RIR DA SUA CARA!

🔧 FUNCIONALIDADES
✅ Scan massivo de IPs - Varre até 30 IPs simultaneamente

✅ Detecção de portas MSSQL - Portas 1430 até 1439

✅ Identificação de dispositivo - Roteador vs Servidor via TTL

✅ Output colorido - Verde (aberto), Vermelho (fechado)

✅ Salvamento automático - Arquivos separados por porta

✅ Banner pica - Porque aparência é tudo, seu viado


📦 INSTALAÇÃO
Pré-requisitos

# Instala as dependências, seu animal
pip install colorama

Clone essa porra

# Clona o repositório (se tiver um)
git clone https://github.com/lekdoblack/mssql-scanner.git
cd mssql-scanner

🚀 COMO USAR
1. Prepara a lista de IPs
Cria o arquivo ips.txt com os IPs que você quer scanear:

2. Executa o script
python3 PortaMssql.py

3. Analisa os resultados
O script vai mostrar:

IPs com MSSQL aberto → Verde → Salvo em port1433.txt, etc

IPs com porta fechada → Vermelho → Ignorado

Tipo de dispositivo → Identificado via TTL

🎯 EXEMPLO DE SAÍDA
_____________________________________________________________
IP              PORTAS     TTL    TIPO
----------------------------------------
200.150.100.50  Portas: 1433 abertas  TTL: 64 - Servidor Linux/Unix
201.180.120.75  Portas: 1433,1434 abertas  TTL: 128 - Servidor Windows  
202.210.140.90  Portas: 1433 abertas  TTL: 255 - Roteador
203.220.160.105 Portas: fechadas

Salvo 3 IPs com porta 1433 aberta em port1433.txt
Salvo 1 IPs com porta 1434 aberta em port1434.txt

TOTAL: 3 IPs com MSSQL aberto vs 1 mortos!

🔍 TÉCNICAS USADAS
Identificação via TTL
TTL ≈ 64 → Servidor Linux/Unix

TTL ≈ 128 → Servidor Windows

TTL ≈ 255 → Roteador

TTL desconhecido → Ping bloqueado

Scan de portas
Socket TCP → Conexão direta na porta

Timeout 3s → Não fica esperando eternamente

Threading → 30 conexões simultâneas

⚠️ LIMITAÇÕES
Firewalls podem bloquear ping e scan de portas

TTL pode ser alterado → Identificação não é 100% precisa

Risco de bloqueio → Muitas tentativas podem te foder

🚨 RISCOS LEGAIS
ISSO PODE TE FUDER SEU BURRO:

✅ Violação de sistemas

✅ Acesso não autorizado

✅ Varredura de portas ilegal

✅ Invasião de privacidade


📞 CONTATO
SE DER MERDA, NÃO ME PROCURA:

Telegram: @suportemrofcc

Instagram: @mrofcc


👊 CRÉDITOS
Desenvolvido por: Lek Do Black
Título: O Demônio Digital
Especialidade: 
Filosofia: "Se tá na internet, é meu!"

📜 LICENÇA
LICENÇA FODA-SE:

Use por sua conta e risco

Não me responsabilizo por merdas

Se for preso, nunca me conheceu

Distribuição livre pra foder geral

LEMBRE-SE: HACKING É CRIME! USE COM RESPONSABILIDADE, SEU ANIMAL!