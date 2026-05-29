
# ARES Return System

## Descrição

O ARES Return System é uma solução desenvolvida para auxiliar o gerenciamento de astronautas em missões de longa duração em Marte. O sistema utiliza uma estrutura de fila para armazenar os tripulantes e identificar aqueles que estão há mais tempo no planeta, permitindo seu retorno à Terra e a substituição por novos astronautas.

A proposta busca resolver um problema real da exploração espacial: o desgaste causado pela permanência prolongada fora da Terra. Além de contribuir para futuras missões espaciais, a lógica pode ser adaptada para o gerenciamento de equipes em ambientes remotos e de alta complexidade.

## Funcionalidades

- Visualizar a fila de astronautas em missão.
- Identificar o astronauta com mais tempo em Marte.
- Retornar astronautas para a Terra.
- Adicionar automaticamente um substituto à missão.
- Gerenciar a tripulação utilizando estrutura de fila.

## Estrutura Utilizada

O sistema utiliza uma fila implementada com a estrutura deque da biblioteca collections.

A fila armazena mais de 30 informações referentes aos astronautas da missão. O algoritmo percorre a estrutura para identificar qual astronauta está há mais tempo em Marte e deve retornar à Terra.

## Lógica da Solução

1. Os astronautas são inseridos na fila.
2. O sistema analisa os dias de permanência em Marte.
3. O astronauta com maior tempo em missão é selecionado para retorno.
4. Um novo astronauta é enviado para substituí-lo.
5. A fila é atualizada automaticamente.

## Funções Utilizadas

### adicionar_astronauta()
Responsável por inserir astronautas na fila.

### mostrar_astronautas()
Exibe todos os astronautas atualmente em missão.

### retornar_astronauta()
Identifica o astronauta com mais tempo em Marte, realiza seu retorno e adiciona um substituto.

## Dados Utilizados

O sistema foi inicializado com 30 astronautas fictícios.

Cada astronauta possui:
- Nome
- Dias em Marte
