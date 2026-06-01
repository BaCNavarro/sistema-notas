"""Sistema de Gerenciamento de Notas de Estudantes.

Aplicação de linha de comando que cadastra estudantes, calcula médias,
verifica a situação de aprovação e gera um relatório no terminal.
"""


def inicializar_sistema():
    """Inicializa o sistema de gerenciamento de notas.

    Returns:
        list: uma lista vazia que armazenará os registros dos estudantes.
    """
    return []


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


def gerar_relatorio(estudantes):
    """Exibe no terminal o relatório de notas de todos os estudantes.

    Para cada estudante, apresenta o nome, a média processada e a
    situação de aprovação, de forma nítida e organizada.

    Args:
        estudantes (list[dict]): lista de estudantes, em que cada item é
            um dicionário com as chaves 'nome' (str) e 'notas' (list[float]).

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


if __name__ == '__main__':
    # --- Demonstração do sistema ---
    estudantes = inicializar_sistema()
    cadastrar_estudante(estudantes, 'Ana Souza', [8.5, 7.0, 9.2])
    cadastrar_estudante(estudantes, 'Bruno Lima', [5.0, 6.5, 4.8])
    cadastrar_estudante(estudantes, 'Carla Dias', [7.0, 7.0, 7.0])
    gerar_relatorio(estudantes)
