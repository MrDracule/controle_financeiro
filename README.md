# Finance Control 💰

Sistema web de controle financeiro pessoal desenvolvido com **Python e Django**, permitindo cadastrar cartões, organizar categorias, registrar movimentações financeiras e acompanhar receitas e despesas por meio de dashboards e relatórios.

## 📌 Sobre o projeto

O Finance Control foi desenvolvido com o objetivo de facilitar o gerenciamento das finanças pessoais, oferecendo uma visão organizada das movimentações financeiras.

Com ele, é possível acompanhar os gastos de diferentes cartões, identificar as categorias com maiores despesas e consultar relatórios de movimentações em períodos específicos.

## ✨ Funcionalidades

### Dashboard
- Resumo de despesas, receitas e saldo.
- Gráfico de despesas por categoria.
- Gráfico de despesas por cartão.
- Filtro por cartão.
- Filtro por período:
  - Todo o histórico.
  - Este mês.
  - Mês passado.
  - Últimos 3 meses.
  - Este ano.
  - Período personalizado.

### Gerenciamento de cartões
- Cadastro de cartões.
- Identificação do banco emissor.
- Personalização da cor do cartão.
- Definição do limite de crédito.
- Edição e exclusão de cartões.

### Gerenciamento de categorias
- Cadastro de categorias personalizadas.
- Personalização de cores e ícones.
- Edição e exclusão de categorias.

### Transações financeiras
- Cadastro de receitas e despesas.
- Associação de transações a cartões.
- Associação de transações a categorias.
- Registro de descrição, valor e data.
- Edição e exclusão de movimentações.
- Filtros por cartão, categoria, tipo e período.

### Relatórios
- Resumo financeiro.
- Consulta de movimentações.
- Filtros por período, cartão, categoria e tipo.
- Exportação de relatórios em CSV.
- Exportação de relatórios em PDF.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| Django 5.2 | Framework web |
| SQLite | Banco de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização |
| Bootstrap 5 | Interface responsiva |
| JavaScript | Interatividade |
| Chart.js | Gráficos do dashboard |
| ReportLab | Geração de relatórios PDF |
| python-dotenv | Gerenciamento de variáveis de ambiente |

## 📂 Estrutura do projeto

```text
controle_financeiro/
│
├── apps/
│   ├── cards/          # Gerenciamento de cartões
│   ├── categories/     # Gerenciamento de categorias
│   ├── transactions/   # Movimentações financeiras
│   ├── dashboard/      # Painel financeiro
│   └── reports/        # Relatórios e exportações
│
├── config/             # Configurações do Django
├── static/             # Arquivos estáticos
│
├── templates/
│   ├── cards/
│   ├── categories/
│   ├── transactions/
│   ├── dashboard/
│   ├── reports/
│   └── base.html
│
├── .env                # Variáveis de ambiente (não versionado)
├── .gitignore
├── db.sqlite3          # Banco de dados local (não versionado)
├── manage.py
└── requirements.txt
```

## 🚀 Instalação e execução

Siga os passos abaixo para instalar e executar o Finance Control em seu computador.

### Pré-requisitos

Antes de começar, você precisará ter instalado:

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads/)
- Um editor de código, como [Visual Studio Code](https://code.visualstudio.com/)

### 1. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
```

Entre na pasta do projeto:

```bash
cd controle_financeiro
```

### 2. Criar o ambiente virtual

O ambiente virtual mantém as dependências do projeto isoladas de outras aplicações Python.

```powershell
python -m venv .venv
```

### 3. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate
```

Após a ativação, deverá aparecer `(.venv)` no início da linha do terminal.

### 4. Instalar as dependências

Com o ambiente virtual ativado, execute:

```powershell
pip install -r requirements.txt
```

Aguarde a instalação de todas as bibliotecas.

### 5. Configurar as variáveis de ambiente

Na raiz do projeto, crie um arquivo chamado `.env`.

Adicione:

```env
SECRET_KEY=sua-chave-secreta
DEBUG=True
```

Gere uma chave secreta própria para seu ambiente. Não utilize a chave de outro ambiente e nunca envie o arquivo `.env` ao GitHub.

### 6. Configurar o banco de dados

Execute as migrações do Django:

```powershell
python manage.py migrate
```

Esse comando cria as tabelas necessárias no banco de dados SQLite.

### 7. Criar um usuário administrador (opcional)

Para acessar o painel administrativo do Django:

```powershell
python manage.py createsuperuser
```

Siga as instruções do terminal para cadastrar usuário, e-mail e senha.

### 8. Iniciar o servidor

Execute:

```powershell
python manage.py runserver
```

Se tudo estiver correto, o servidor estará disponível em:

```text
http://127.0.0.1:8000/
```

Acesse esse endereço no navegador para utilizar o Finance Control.

### 9. Encerrar o servidor

Para desligar o servidor, volte ao terminal e pressione:

```text
CTRL + C
```

## 🔄 Como iniciar o projeto novamente

Depois que o projeto já estiver instalado, não é necessário repetir todo o processo.

Sempre que quiser utilizá-lo:

1. Abra o terminal na pasta `controle_financeiro`.
2. Ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate
```

3. Inicie o servidor:

```powershell
python manage.py runserver
```

4. Abra o navegador em:

```text
http://127.0.0.1:8000/
```

## 🗄️ Banco de dados

O projeto utiliza SQLite para armazenar os dados financeiros.

As informações cadastradas são persistidas no banco de dados local `db.sqlite3`.

**Importante:** o banco de dados local não é enviado ao repositório. Em uma instalação nova, as migrações criam a estrutura do banco, mas os registros anteriores não são transferidos automaticamente.

## 🔐 Segurança

- A `SECRET_KEY` é armazenada em variável de ambiente.
- O arquivo `.env` é ignorado pelo Git.
- O banco de dados local não é versionado.
- O ambiente virtual `.venv` não é enviado ao repositório.

## 📈 Objetivo

Este projeto também tem como objetivo colocar em prática conhecimentos de desenvolvimento web com Python, arquitetura de aplicações Django, operações CRUD, integração com banco de dados, geração de relatórios e visualização de dados.

---

**Finance Control** — Organização e controle das suas finanças em um só lugar.
