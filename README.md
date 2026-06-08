# Visão Geral do Projeto

O objetivo deste projeto é desenvolver um sistema simples em linha de comando (CLI) para gerenciar o cadastro, leitura, atualização e exclusão (CRUD) de [itens]. O sistema deve permitir que o usuário mantenha um controle atualizado do seu catálogo de forma interativa e intuitiva. 

# Estrutura de dados (O que vamos guardar)

Cada [Item] gerenciado pelo sistema deve conter obrigatoriamente as seguintes informações:

* Nome: Texto que identifica o item.

* Valor: Um número (inteiro ou decimal) que representa o preço unitário do produto.

# Requisitos funcionais (O que o sistema faz)

São as ações que o usúario pode executar dentro do programa. 

* RF01 - Cadastrar: O sistema deve permitir a inserção de um novo [item] informando o seu nome e valor númerico.

* RF02 - Listar: O sistema deve exibir todos os [item] cadastrados, mostrando seu ID (posição da lista), nome e valor.

* RF03 - Editar: O sistema deve permitir que o usúario altere o valor númerico de um [item] especifico através do seu ID.

* RF04 - Excluir: O sistema deve permitir a remoção definitiva de um [item] através do seu ID.

* RF05 - Menu interativo: O sistema deve exibir um menu de opções e rodar continuamente até que o usúario escolha a opção "Sair".

# Requisitos NÃO funcionais (Como o sistema é)

* RNF01 - Interface: A interação com o usúario será inteiramente via Terminal (Linha de comando).

* RNF02 - Armazenamento: Os dados serão salvos temporariamente na memória RAM usando listas e dicionários Python (Não haverá banco de dados nesta versão)

# Regras de negócio (Restrições)

Condições que o código precisa respeitar para não quebrar ou gerar dados inválidos.

* RN01: Ao tentar editar ou excluir um [item], o sistema deve verificar se o ID digitado realmente existe na lista. Se não existir, deve exibir uma mensagem de erro ("Item não encotrado").

* RN02: Todo novo [item] cadastrado deve entrar no sistema com o Status padrão como "Verdadeira" (Ex: Ativo)




