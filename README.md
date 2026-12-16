# Simulação e Análise de Ataques de Força Bruta

**Projeto prático de cibersegurança — DIO**

Ambiente de laboratório: Kali Linux, Metasploitable 2, DVWA e VirtualBox.

# SUMÁRIO

1. Preparação do laboratório
   - 1.1 Objetivo
   - 1.2 Ferramentas utilizadas
   - 1.3 Configuração da rede
   - 1.4 Teste de conectividade
   - 1.5 Resultado da etapa

2. Simulações práticas
   - 2.1 Reconhecimento com Nmap
   - 2.2 Auditoria de autenticação FTP
   - 2.3 Testes de autenticação no DVWA
   - 2.4 Enumeração SMB no Metasploitable 2
   - 2.5 Password Spraying — demonstração controlada

# Evidências do projeto

As capturas de tela abaixo documentam as etapas
realizadas durante o laboratório.

### 1. Preparação da rede
![Rede](evidencias/01-rede-conectividade.png)

### 2. Reconhecimento com Nmap
![Nmap](evidencias/02-reconhecimento-nmap.png)

### 3. Auditoria FTP
![FTP](evidencias/03-auditoria-ftp.png)

### 4. Testes DVWA
![DVWA](evidencias/04-testes-dvwa.png)

### 5. Enumeração SMB
![SMB](evidencias/05-enumeracao-smb.png)

### 6. Compartilhamento SMB
![Compartilhamento](evidencias/06-smb-compartilhamento.png)

### 7. Password Spraying
![Password Spraying](evidencias/07-password-spraying.png)

3. Análise de segurança e recomendações

4. Conclusão da análise

5. Referências

---

# 1. Preparação do laboratório

## 1.1 Objetivo

Preparar um laboratório isolado para estudar tentativas de autenticação, força bruta e medidas de proteção, utilizando Kali Linux, Metasploitable 2 e DVWA.

## 1.2 Ferramentas utilizadas

- Oracle VirtualBox: virtualização das máquinas.
- Kali Linux: sistema utilizado nos testes.
- Metasploitable 2: máquina vulnerável para laboratório.
- DVWA: aplicação web utilizada nos testes de autenticação.
- Nmap: reconhecimento de serviços.
- smbclient: consulta aos compartilhamentos SMB.
- Python: desenvolvimento do simulador de Password Spraying.

## 1.3 Configuração da rede

Foi configurada uma rede Host-Only no VirtualBox para manter a comunicação entre as máquinas virtuais isolada da rede externa.

| Máquina | Endereço IP |
|---|---|
| Kali Linux | 192.168.216.10 |
| Metasploitable 2 | 192.168.216.20 |
| Adaptador Host-Only Windows | 192.168.216.1 |

## 1.4 Teste de conectividade

Foi utilizado o comando ping para verificar a comunicação entre as máquinas virtuais.

```bash
ping -c 4 192.168.216.20
```

Resultado: comunicação estabelecida entre as máquinas.

## 1.5 Resultado da etapa

O laboratório foi configurado e a comunicação entre as máquinas foi confirmada, permitindo iniciar os testes controlados.

# 2. Simulações práticas

## 2.1 Reconhecimento com Nmap

Foi utilizado o Nmap para identificar portas abertas, serviços ativos e suas versões no Metasploitable 2.

Comando utilizado:

```bash
nmap -sV 192.168.216.20
```

Resultado: foram identificadas 23 portas TCP abertas na varredura ampla documentada.

## 2.2 Auditoria de autenticação FTP

Foi realizado um teste de conexão com o servidor FTP do Metasploitable 2.

Servidor identificado: vsFTPd 2.3.4.

Porta: 21/TCP.

O teste confirmou a aceitação de autenticação anônima, sem necessidade de senha.

Resultado: acesso anônimo permitido e listagem do diretório concluída, sem itens exibidos.

## 2.3 Testes de autenticação no DVWA

Foram realizados testes no módulo Brute Force do DVWA, utilizando diferentes credenciais.

Resultados:

| Usuário | Senha | Resultado |
|---|---|---|
| admin | 123456 | Acesso negado |
| admin | teste123 | Acesso negado |
| admin | password | Acesso permitido |

Também foi observada a requisição HTTP utilizando a ferramenta Network do navegador.

## 2.4 Enumeração SMB no Metasploitable 2

Foi utilizado o smbclient para consultar os compartilhamentos disponíveis no servidor.

Comando utilizado:

```bash
smbclient -L //192.168.216.20 -N
```

Foi identificado acesso anônimo à listagem dos compartilhamentos.

Também foi analisado o compartilhamento tmp, permitindo listar arquivos e consultar metadados.

O servidor permitiu a enumeração, mas negou a leitura do arquivo 4505.jsvc_up.

## 2.5 Password Spraying — demonstração controlada

Foi desenvolvido um simulador em Python para demonstrar o conceito de Password Spraying sem realizar tentativas contra serviços de rede.

Execução:

```bash
python3 simulador.py
```

Usuários fictícios utilizados:

- aluno01
- aluno02
- aluno03

Resultado:

| Usuário | Resultado |
|---|---|
| aluno01 | Senha incorreta |
| aluno02 | Senha correta |
| aluno03 | Senha incorreta |

A simulação demonstrou o conceito utilizando dados fictícios em ambiente local.

# 3. Análise de segurança e recomendações

Os testes permitiram identificar situações que merecem atenção:

- Aceitação de autenticação anônima no FTP.
- Aceitação de senha previsível no DVWA.
- Enumeração anônima de compartilhamentos SMB.
- Exposição de diversos serviços de rede.

### Medidas de proteção

1. Utilizar senhas fortes e exclusivas.
2. Implementar autenticação multifator (MFA).
3. Limitar tentativas consecutivas de autenticação.
4. Desabilitar acessos anônimos desnecessários.
5. Restringir permissões de leitura e escrita.
6. Monitorar registros de acesso.
7. Desativar serviços desnecessários.
8. Manter sistemas e serviços atualizados.
9. Configurar regras de firewall.

# 4. Conclusão da análise

O projeto proporcionou experiência prática com ferramentas de segurança da informação e permitiu compreender os riscos relacionados a falhas de autenticação, permissões inadequadas e serviços expostos.

Os testes demonstraram a importância de senhas fortes, controle de acesso, autenticação multifator, monitoramento e atualização dos sistemas.

Todas as atividades foram realizadas em ambiente virtual isolado, com finalidade exclusivamente educacional.

# 5. Referências

- NMAP PROJECT. https://nmap.org/book/man.html
- KALI LINUX. https://www.kali.org/docs/
- DVWA. https://github.com/digininja/DVWA
- ORACLE VIRTUALBOX. https://www.virtualbox.org/manual/
- SAMBA. https://www.samba.org/samba/docs/
