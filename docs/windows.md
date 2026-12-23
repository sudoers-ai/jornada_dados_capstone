# 🪟 Preparando o Windows (WSL2 + Docker)

> ⬅️ [README principal](../README.md)

A maioria da turma usa Windows. Siga este guia **uma vez** (uns 20 minutos).
Depois, **todos os comandos do capstone são digitados no terminal do Ubuntu
(WSL)**, nunca no PowerShell.

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Ao voltar, o Ubuntu abre sozinho e pede
um **usuário e uma senha do Linux** (anote a senha: ela é usada no `sudo`).

## 2. Instale o Docker Desktop

Baixe em <https://www.docker.com/products/docker-desktop/> e instale. Em
**Settings → General**, deixe marcado **Use the WSL 2 based engine**. Em
**Settings → Resources → WSL Integration**, ligue a integração com o seu Ubuntu.
Deixe o Docker Desktop **aberto** enquanto trabalha.

## 3. Instale o `make` no Ubuntu

No terminal do **Ubuntu** (não no PowerShell):

```bash
sudo apt update && sudo apt install -y make git
```

## 4. Baixe o repositório **dentro do Linux**

Importante: clone na **pasta do Linux** (`~/jornada`), não em `/mnt/c`. Dentro do
`/mnt/c` o Docker fica lento.

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_capstone.git
cd jornada_dados_capstone
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

## 5. Confira e suba

```bash
make verificar
make subir
```

Pronto. Volte ao [README principal](../README.md) e siga a partir de
**Começando**.

> ⚠️ Regra de ouro no Windows: o terminal é sempre o do **Ubuntu**. Se um comando
> der `make: command not found`, você provavelmente está no PowerShell.
