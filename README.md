# Sistema de Gerenciamento de Notas de Estudantes

Aplicação de linha de comando em **Python** para cadastrar estudantes, calcular
médias, verificar a situação de aprovação e gerar um relatório no terminal.
Desenvolvida com foco em **boas práticas**, **modularização** e **validação por
testes**.

---

## Índice

- [Sobre o projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Requisitos](#requisitos)
- [Estrutura de arquivos](#estrutura-de-arquivos)
- [Estrutura de dados](#estrutura-de-dados)
- [Funções do sistema](#funções-do-sistema)
- [Como executar](#como-executar)
- [Exemplo de saída](#exemplo-de-saída)
- [Validação por testes](#validação-por-testes)
- [Boas práticas adotadas](#boas-práticas-adotadas)
- [Possíveis evoluções](#possíveis-evoluções)
- [Autor](#autor)

---

## Sobre o projeto

A partir de uma lista de estudantes e suas notas, o sistema processa as
informações e mostra quem foi aprovado e quem foi reprovado. A arquitetura é
simples e didática: os dados ficam em uma lista de dicionários e a lógica é
distribuída em funções pequenas, independentes e de responsabilidade única — o
que facilita a leitura, a manutenção e os testes.

---

## Funcionalidades

- **Armazenamento de estudantes** em uma estrutura clara e extensível.
- **Cadastro com validação**: recusa nomes vazios e notas fora do intervalo de 0 a 10.
- **Cálculo de média** aritmética, com proteção contra lista vazia.
- **Verificação de aprovação** com nota de corte configurável (padrão: 7.0).
- **Geração de relatório** no terminal, com nome, média e situação alinhados.
- **Tratamento de casos de borda**, como ausência de notas ou de estudantes.

---

## Requisitos

- **Python 3.8** ou superior.
- Nenhuma biblioteca externa: apenas recursos nativos da linguagem.

---

## Estrutura de arquivos

Os dois arquivos devem ficar no mesmo diretório:

```
.
├── sistema_notas.py   # o sistema: cadastro, cálculo e relatório
└── test_notas.py      # a suíte de testes, que importa e valida o sistema
```

Manter os testes separados do sistema mantém a aplicação limpa e os testes
reutilizáveis.

---

## Estrutura de dados

A base é uma **lista de dicionários**: a lista guarda todos os estudantes e cada
estudante é um dicionário com campos nomeados.

```python
{
    'nome':  'Ana Souza',         # str  -> identifica o estudante
    'notas': [8.5, 7.0, 9.2],     # list -> notas obtidas (float)
}
```

A **lista** mantém os estudantes em ordem, é fácil de percorrer com `for` e cresce
com `.append()`. O **dicionário** dá nomes claros aos campos, tornando o código
legível e extensível (basta acrescentar chaves como `matricula` sem quebrar o que
já existe).

> A **média não é armazenada**: é calculada sob demanda, mantendo as notas como
> única fonte de verdade e evitando inconsistências.

---

## Funções do sistema

Todas seguem `snake_case`, com nome iniciado por verbo e docstrings no estilo
Google (`Args` / `Returns`).

### `inicializar_sistema()`

Cria a estrutura base (lista vazia).

```python
def inicializar_sistema():
    """Inicializa o sistema de gerenciamento de notas.

    Returns:
        list: uma lista vazia que armazenará os registros dos estudantes.
    """
    return []
```

### `cadastrar_estudante(estudantes, nome, notas)`

Valida e adiciona um estudante. Recusa nome vazio ou nota fora de 0–10, lançando
`ValueError` — falhando cedo, em vez de inserir dados inválidos.

```python
def cadastrar_estudante(estudantes, nome, notas):
    """Valida os dados e cadastra um novo estudante na lista.

    Args:
        estudantes (list[dict]): lista onde o estudante será inserido.
        nome (str): nome do estudante.
        notas (list[float]): notas do estudante (cada uma entre 0 e 10).

    Returns:
        dict: o registro do estudante recém-cadastrado.

    Raises:
        ValueError: se o nome estiver vazio ou se alguma nota estiver fora
            do intervalo de 0 a 10.
    """
    if not nome or not nome.strip():
        raise ValueError('O nome do estudante não pode ser vazio.')

    for nota in notas:
        if not (0 <= nota <= 10):
            raise ValueError(f'Nota inválida: {nota}. As notas devem estar entre 0 e 10.')

    estudante = {'nome': nome.strip(), 'notas': notas}
    estudantes.append(estudante)
    return estudante
```

### `calcular_media(notas)`

Média aritmética das notas; retorna `0.0` em lista vazia (evita divisão por zero).

```python
def calcular_media(notas):
    """Calcula a média aritmética de uma lista de notas.

    Args:
        notas (list[float]): notas obtidas pelo estudante.

    Returns:
        float: a média aritmética das notas; 0.0 se a lista estiver vazia.
    """
    if not notas:
        return 0.0
    return sum(notas) / len(notas)
```

### `verificar_aprovacao(media, media_minima=7.0)`

Usa `>=`, então a média igual ao corte é aprovação. Nota de corte configurável.

```python
def verificar_aprovacao(media, media_minima=7.0):
    """Verifica se a média atinge a nota mínima de aprovação.

    Args:
        media (float): média do estudante.
        media_minima (float, optional): nota de corte para aprovação.
            Padrão: 7.0.

    Returns:
        bool: True se a média for maior ou igual à mínima; False caso contrário.
    """
    return media >= media_minima
```

### `gerar_relatorio(estudantes)`

Reutiliza as funções de cálculo e imprime o relatório, tratando o caso sem
estudantes cadastrados.

```python
def gerar_relatorio(estudantes):
    """Exibe no terminal o relatório de notas de todos os estudantes.

    Args:
        estudantes (list[dict]): lista de estudantes, cada um com as chaves
            'nome' (str) e 'notas' (list[float]).

    Returns:
        None: a função apenas imprime o relatório; não retorna valor.
    """
    print('=' * 45)
    print(f'{"RELATÓRIO DE NOTAS":^45}')
    print('=' * 45)

    if not estudantes:
        print('Nenhum estudante cadastrado.')
        print('=' * 45)
        return

    for estudante in estudantes:
        media = calcular_media(estudante['notas'])
        situacao = 'Aprovado' if verificar_aprovacao(media) else 'Reprovado'
        print(f'{estudante["nome"]:<18} | Média: {media:5.2f} | {situacao}')

    print('=' * 45)
```

---

## Como executar

Com `sistema_notas.py` e `test_notas.py` no mesmo diretório:

```bash
python3 sistema_notas.py   # demonstração: cadastra exemplos e exibe o relatório
python3 test_notas.py      # roda a suíte de testes
```

Uso típico (bloco de demonstração de `sistema_notas.py`):

```python
if __name__ == '__main__':
    estudantes = inicializar_sistema()
    cadastrar_estudante(estudantes, 'Ana Souza',  [8.5, 7.0, 9.2])
    cadastrar_estudante(estudantes, 'Bruno Lima', [5.0, 6.5, 4.8])
    cadastrar_estudante(estudantes, 'Carla Dias', [7.0, 7.0, 7.0])
    gerar_relatorio(estudantes)
```

---

## Exemplo de saída

```
=============================================
             RELATÓRIO DE NOTAS
=============================================
Ana Souza          | Média:  8.23 | Aprovado
Bruno Lima         | Média:  5.43 | Reprovado
Carla Dias         | Média:  7.00 | Aprovado
=============================================
```

Com a lista vazia, exibe `Nenhum estudante cadastrado.` entre as bordas.

---

## Validação por testes

O arquivo `test_notas.py` **importa** as funções de `sistema_notas.py` e as
verifica com `assert`. Como as funções de cálculo são **puras** (entrada → saída,
sem efeitos colaterais), a verificação é direta. A suíte cobre aprovação e
reprovação normais, os casos de borda (limite exato, lista vazia e média de corte
igual a zero) e o tratamento de erros (cadastro inválido lançando `ValueError`):

```python
from sistema_notas import (
    inicializar_sistema,
    cadastrar_estudante,
    calcular_media,
    verificar_aprovacao,
)


def executar_testes():
    """Executa a suíte de testes, validando cada função do sistema."""

    # Aprovação e reprovação normais
    assert verificar_aprovacao(calcular_media([8.0, 9.0, 10.0])) is True
    assert verificar_aprovacao(calcular_media([4.0, 5.0, 6.0])) is False

    # Limite exato (média igual à nota de corte padrão)
    assert verificar_aprovacao(7.0) is True

    # Caso extremo: lista de notas vazia (não pode quebrar)
    assert calcular_media([]) == 0.0

    # Acionamento do limitador: média de corte igual a zero
    assert verificar_aprovacao(0.0, media_minima=0.0) is True
    assert verificar_aprovacao(5.0, media_minima=0.0) is True

    # Cadastro válido
    turma = inicializar_sistema()
    cadastrar_estudante(turma, 'Ana Souza', [8.0, 9.0])
    assert len(turma) == 1

    # Cadastro inválido (deve lançar ValueError)
    try:
        cadastrar_estudante(inicializar_sistema(), 'Bruno', [11.0])
        assert False, 'nota inválida deveria lançar ValueError'
    except ValueError:
        pass

    print('Todos os testes passaram com sucesso!')


if __name__ == '__main__':
    executar_testes()
```

---

## Boas práticas adotadas

- **Modularização**: funções pequenas, cada uma com responsabilidade única.
- **Lógica separada da apresentação**: o cálculo é puro; só `gerar_relatorio`
  exibe, e o arredondamento ocorre apenas na exibição (`{media:5.2f}`).
- **Funções independentes do estado global**: a estrutura é passada como
  parâmetro, o que aumenta a testabilidade.
- **Programação defensiva**: tratamento explícito de casos de borda.
- **Nomenclatura uniforme**: `snake_case`, nomes com verbos e vocabulário
  consistente (`estudantes` / `estudante`).
- **Documentação**: docstrings no estilo Google em todas as funções.
- **Separação entre código e testes**: aplicação e suíte em arquivos distintos.

---

## Possíveis evoluções

- Menu interativo no terminal para cadastrar, listar e gerar relatórios.
- Persistência dos dados em arquivo (JSON ou CSV).
- Estatísticas da turma (média geral, maior e menor nota).
- Migração dos testes para `unittest` ou `pytest`.

---

## Autor

**Bárbara Crisóstomo Navarro Cruz**
Sistemas de Informação (Bacharelado) — Programação de Computadores

---

> Projeto acadêmico desenvolvido como experiência prática de programação, com
> ênfase em boas práticas, modularização e testes.
